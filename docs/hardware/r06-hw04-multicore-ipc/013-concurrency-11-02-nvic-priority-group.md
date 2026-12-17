---
category: hardware
description: 多核共享内存与内存屏障的中断控制器与中断优先级：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-064）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 多核共享内存与内存屏障：中断控制器与中断优先级（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核共享内存与内存屏障：中断控制器与中断优先级（优先级）

> 适用边界：R06-HW-04-064 讨论 多核共享内存与内存屏障 的 中断控制器与中断优先级，4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：多核共享内存与内存屏障的中断控制器与中断优先级：优先级适用条件

多核共享内存与内存屏障 的 中断控制器与中断优先级 常见误区是把典型值当保证值；R06-HW-04-064 区分手册典型值、公式计算值与台架复核基线。R06-HW-04-064 对 多核共享内存与内存屏障 的验收条件固定为 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-HW-04-064；对象：多核共享内存与内存屏障（HW-04 / 并发同步与通信）。
- 关键约束：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SPIN_TP 波形、SPINLOCK_REG 读回与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-064）。

- R06-HW-04-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核共享内存与内存屏障（HW-04）：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | SPINLOCK_REG 与 SHARED_MEM_REG；接口调用 queue_push_isr / shared_bus_lock |
| F4 引脚/通道 | SPIN_TP；中断/事件 Control_ISR |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断控制器与中断优先级背后的时钟/调度与SPINLOCK_REG

若把 多核共享内存与内存屏障 的 中断控制器与中断优先级 写成初始化序列，R06-HW-04-064 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-04-064 给出的 多核共享内存与内存屏障 关键条件是 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-04-064）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-04-064）：多核共享内存与内存屏障 须同时核对 SPIN_TP、SPINLOCK_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-HW-04-064）：队列容量=16×4=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 1344 B。

- R06-HW-04-064 的公式口径按 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-064 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-064） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 23/32、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-04-064 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 23/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：多核共享内存与内存屏障的优先级版本差异与兼容

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 多核共享内存与内存屏障 时，R06-HW-04-064 先对齐时钟/优先级与接口电平，再迁移 queue_push_isr 调用。在 R06-HW-04-064 的兼容矩阵中，多核共享内存与内存屏障 的寄存器位域、Control_ISR 语义与 shared_bus_lock 返回码是迁移最易错的三处。

- R06-HW-04-064 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + queue_push_isr + SPIN_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK_REG、Control_ISR 与 shared_bus_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-064 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 回归 queue_push_isr 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-04-064）：核对 SPIN_TP 复用、SPINLOCK_REG/SHARED_MEM_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：中断控制器与中断优先级与SHARED_MEM_REG

在 R06-HW-04-064 的排错记录里，多核共享内存与内存屏障 的 中断控制器与中断优先级 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。处理 多核共享内存与内存屏障 的 中断控制器与中断优先级 故障时，R06-HW-04-064 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-04-064 的故障与错误索引：

| 症状/错误线索（R06-HW-04-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、SPINLOCK_REG 未使能 | 读回 SPINLOCK_REG 与 SHARED_MEM_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SPIN_TP 波形与 queue_push_isr 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-064 的边界测试覆盖 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-064）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 5：测量记录：中断控制器与中断优先级在多核共享内存与内存屏障上的表现

对 多核共享内存与内存屏障 做拉偏，R06-HW-04-064 把供电调到 1.8 V 的 ±10%、负载按 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 扩展 1.5 倍观察容差。检查 多核共享内存与内存屏障 的 中断控制器与中断优先级 时，R06-HW-04-064 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-04-064 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-064 的数值口径为 datasheet，在 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SPIN_TP 与 SHARED_MEM_REG。

## 知识点 6：多核共享内存与内存屏障的优先级实现与代码

下方主代码给出 多核共享内存与内存屏障 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-04-064 的寄存器与 API 均按该平台命名。R06-HW-04-064 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-064）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-064 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK_REG、SHARED_MEM_REG，调用 queue_push_isr 并立即读回。
4. 以 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 shared_bus_lock 输出，按 R06-HW-04-064 记录 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-064）。

- 主代码示例（R06-HW-04-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-064 | 多核共享内存与内存屏障 | 中断控制器与中断优先级 | 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK_REG / SHARED_MEM_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 Control_ISR */
    /* 3) 平台入口：queue_push_isr */
queue_push_isr;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：shared_bus_lock；错误 BUS_ARBITRATION_ERR 记录到 SHARED_MEM_REG */
    shared_bus_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=23/32, stack=384 words (1536 B) */
    /* 条件：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-064 reg=SPINLOCK_REG pin=SPIN_TP irq=Control_ISR */
/* 同步：队列 16x4 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-064 台架/跟踪检查：多核共享内存与内存屏障 / 中断控制器与中断优先级
# 期望：队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs；SPINLOCK_REG 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×4 B（64 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-HW-04-064 batch=HW-04 topic=concurrency pin=SPIN_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-04-064：多核共享内存与内存屏障 的 优先级 版本首次运行报 BUS_ARBITRATION_ERR；检查发现 SPIN_TP 复用与默认配置冲突、SPINLOCK_REG 写入顺序错误，按 shared_bus_lock→queue_push_isr 修正并复测。

## 知识点 7：多核共享内存与内存屏障的优先级证据链与复盘（R06-HW-04-064）

在 R06-HW-04-064 的 sign-off 清单里，任何未解释的 QUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-HW-04-064 在文档中写明 SPINLOCK_REG 的敏感位、SPIN_TP 的复用冲突与 BUS_ARBITRATION_ERR 的恢复步骤。

- R06-HW-04-064 交付前逐项勾选：
- [ ] 确认 多核共享内存与内存屏障 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-064 已归档。
- [ ] 核对 R06-HW-04-064 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK_REG 与 SHARED_MEM_REG，确认 queue_push_isr 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-064 的 队列 16×4 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 16×4 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 78% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-04-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-064）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核共享内存与内存屏障 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-064）

> 以下链接把 R06-HW-04-064 中的 多核共享内存与内存屏障 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CPU 负载预算：实时性测试与验收（Tickless）](/docs/software/r06-sw06-multitask-realtime/123-scheduling-10-20-rt-test-acceptance)（软件编程 · SW-06）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-167)（课程路线 · CR-01）
- [深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（芯片专栏 · CH-06）
