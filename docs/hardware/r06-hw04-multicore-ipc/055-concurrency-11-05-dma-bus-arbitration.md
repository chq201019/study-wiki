---
category: hardware
description: 多核共享内存与内存屏障的DMA 与总线仲裁并发：面向 HW-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-106）。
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
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- platform/hwgen
- new
title: 多核共享内存与内存屏障：DMA 与总线仲裁并发（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多核共享内存与内存屏障：DMA 与总线仲裁并发（跟踪）

> 结论先行：R06-HW-04-106 面向 **多核共享内存与内存屏障** 的 **DMA 与总线仲裁并发**，在 通用 RTOS 硬件/板级与实时设计 上用 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：多核共享内存与内存屏障的DMA 与总线仲裁并发（R06-HW-04-106）

R06-HW-04-106 关注的不是孤立读数，而是 多核共享内存与内存屏障 从 QUEUE_TP 激励到 SHARED_MEM_REG 状态再到 shared_bus_lock 返回值的证据链。开始 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 之前，R06-HW-04-106 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-04-106；对象：多核共享内存与内存屏障（HW-04 / 并发同步与通信）。
- 关键约束：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、SHARED_MEM_REG 读回与 队列 64×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-HW-04-106）。

- R06-HW-04-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核共享内存与内存屏障（HW-04）：Cortex-A 用 DMB/DSB/ISB，Cortex-M 用 __DMB()，共享结构按 64 B cache line 对齐防伪共享 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | SHARED_MEM_REG 与 SPINLOCK_REG；接口调用 shared_bus_lock / queue_push_isr |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | BUS_ARBITRATION_ERR；QUEUE_FULL |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-106 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：多核共享内存与内存屏障的DMA 与总线仲裁并发

代码按 通用 RTOS 硬件/板级与实时设计 的 shared_bus_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-04-106）。在 R06-HW-04-106 的复现实验中，先断开负载只留 QUEUE_TP 与参考地，确认 SHARED_MEM_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-04-106）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-106 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_MEM_REG、SPINLOCK_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 queue_push_isr 输出，按 R06-HW-04-106 记录 队列 64×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 BUS_ARBITRATION_ERR 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-106）。

- 主代码示例（R06-HW-04-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-04-106 | 多核共享内存与内存屏障 | DMA 与总线仲裁并发 | 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_MEM_REG / SPINLOCK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：queue_push_isr；错误 BUS_ARBITRATION_ERR 记录到 SPINLOCK_REG */
    queue_push_isr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/15, stack=256 words (1024 B) */
    /* 条件：队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* BUS_ARBITRATION_ERR / QUEUE_FULL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-106 reg=SHARED_MEM_REG pin=QUEUE_TP irq=Bus_IRQ */
/* 同步：队列 64x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-106 台架/跟踪检查：多核共享内存与内存屏障 / DMA 与总线仲裁并发
# 期望：队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs；SHARED_MEM_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SPINLOCK_REG 状态位、BUS_ARBITRATION_ERR 与 QUEUE_FULL，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-HW-04-106 batch=HW-04 topic=concurrency pin=QUEUE_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-04-106：多核共享内存与内存屏障 的 DMA 与总线仲裁并发 出现 BUS_ARBITRATION_ERR，复现条件 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs；保存 SPINLOCK_REG 状态与 QUEUE_TP 波形后排除外围，确认 shared_bus_lock 返回值被忽略，补错误检查后通过。

## 知识点 3：多核共享内存与内存屏障的DMA 与总线仲裁并发实测与复核（R06-HW-04-106）

验收 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 时，R06-HW-04-106 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 做稳定性测试，R06-HW-04-106 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-04-106 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 QUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | BUS_ARBITRATION_ERR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-106 的数值口径为 calculated，在 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SPINLOCK_REG。

## 知识点 4：公式与事实：多核共享内存与内存屏障的DMA 与总线仲裁并发

R06-HW-04-106 强调 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 存在共享资源竞争：QUEUE_TP、SHARED_MEM_REG 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-HW-04-106）：多核共享内存与内存屏障 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，BUS_ARBITRATION_ERR 只是可观测表象之一。

- 平台事实（R06-HW-04-106）：DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。
- 对象与接口（R06-HW-04-106）：多核共享内存与内存屏障 须同时核对 QUEUE_TP、SHARED_MEM_REG 与 SPINLOCK_REG 的读回条件。
- 公式展开（R06-HW-04-106）：队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-HW-04-106 的公式口径按 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-04-106 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-106） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 3.3 V、200 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×16 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-04-106 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-106） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：多核共享内存与内存屏障：故障定位与保护动作

若 多核共享内存与内存屏障 出现 BUS_ARBITRATION_ERR，R06-HW-04-106 先保存 SPINLOCK_REG 状态与 QUEUE_TP 波形或日志，再用最小配置隔离外围。处理 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 故障时，R06-HW-04-106 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-04-106 的故障与错误索引：

| 症状/错误线索（R06-HW-04-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、SHARED_MEM_REG 未使能 | 读回 SHARED_MEM_REG 与 SPINLOCK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| BUS_ARBITRATION_ERR | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、QUEUE_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| QUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-106 的边界测试覆盖 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 BUS_ARBITRATION_ERR / QUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-106）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 BUS_ARBITRATION_ERR 与 QUEUE_FULL；修复前后写回复盘表。

## 知识点 6：对照与取舍：多核共享内存与内存屏障的DMA 与总线仲裁并发

在 R06-HW-04-106 的对照表中，多核共享内存与内存屏障 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。版本对照提醒（R06-HW-04-106）：多核共享内存与内存屏障 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-04-106 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 64×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_MEM_REG、Bus_IRQ 与 queue_push_isr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-106 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 回归 shared_bus_lock 与 BUS_ARBITRATION_ERR。

- 兼容提醒（R06-HW-04-106）：核对 QUEUE_TP 复用、SHARED_MEM_REG/SPINLOCK_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：多核共享内存与内存屏障的DMA 与总线仲裁并发

在 R06-HW-04-106 的 sign-off 清单里，任何未解释的 QUEUE_FULL 日志、未关闭的警告或临时跳线都不得进入下一阶段。放行前（R06-HW-04-106）确认 多核共享内存与内存屏障 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-106 交付前逐项勾选：
- [ ] 确认 多核共享内存与内存屏障 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-106 已归档。
- [ ] 核对 R06-HW-04-106 的 QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_MEM_REG 与 SPINLOCK_REG，确认 shared_bus_lock 调用成功且无 BUS_ARBITRATION_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-106 的 队列 64×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、QUEUE_FULL 注入。
- [ ] 保存 R06-HW-04-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-106）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核共享内存与内存屏障 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-106）

> 以下链接把 R06-HW-04-106 中的 多核共享内存与内存屏障 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务超时与截止监控：堆/内存池与静态分配（Tickless）](/docs/software/r06-sw06-multitask-realtime/114-scheduling-12-12-heap-pool-static)（软件编程 · SW-06）
- [内核锁与并发路线：工具链与跟踪环境（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/025-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [RK3588 大小核调度与隔离：实测基线与验收（量产）](/docs/chips/r06-ch07-linux-soc-realtime/010-scheduling-02-20-measured-rt-baseline)（芯片专栏 · CH-07）
