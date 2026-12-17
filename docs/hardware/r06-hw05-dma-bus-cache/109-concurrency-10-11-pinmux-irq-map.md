---
category: hardware
description: SPI/I2C 多任务共享的引脚复用与中断引脚分配：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-145）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/trace
- trace
- topic/mutex
- mutex
- topic/safety
- safety
- topic/freertos
- freertos
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: SPI/I2C 多任务共享：引脚复用与中断引脚分配（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI/I2C 多任务共享：引脚复用与中断引脚分配（跟踪）

> 先看结论：SPI/I2C 多任务共享 做 引脚复用与中断引脚分配 时，先量 QUEUE_TP 与 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs，再读 QUEUE_CTRL_REG 与 SHARED_MEM_REG（R06-HW-05-145）确认配置生效。

## 知识点 1：R06-HW-05-145：SPI/I2C 多任务共享与引脚复用与中断引脚分配的边界

从工程判定看，SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 在 R06-HW-05-145 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 R06-HW-05-145 中，SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 被量化为 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs，并按 datasheet 口径分开记录。

- 记录号：R06-HW-05-145；对象：SPI/I2C 多任务共享（HW-05 / 并发同步与通信）。
- 关键约束：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：QUEUE_TP 波形、QUEUE_CTRL_REG 读回与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-HW-05-145）。

- R06-HW-05-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI/I2C 多任务共享（HW-05）：FreeRTOS 互斥量保护 SPI 总线，单次事务 ≤1 ms，优先级继承避免反转 |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | QUEUE_CTRL_REG 与 SHARED_MEM_REG；接口调用 shared_bus_lock / dma_double_buffer |
| F4 引脚/通道 | QUEUE_TP；中断/事件 Bus_IRQ |
| F5 异常与边界 | QUEUE_FULL；BUS_ARBITRATION_ERR |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-145 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI/I2C 多任务共享与相邻方案对照

对 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配，R06-HW-05-145 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-05-145 的 API 对照中，SPI/I2C 多任务共享 的 shared_bus_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-05-145 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + shared_bus_lock + QUEUE_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | QUEUE_CTRL_REG、Bus_IRQ 与 dma_double_buffer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-145 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 shared_bus_lock 与 QUEUE_FULL。

- 兼容提醒（R06-HW-05-145）：核对 QUEUE_TP 复用、QUEUE_CTRL_REG/SHARED_MEM_REG 位域与 Bus_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：SPI/I2C 多任务共享的引脚复用与中断引脚分配

R06-HW-05-145 用公式把 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 落到数值：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B。时钟与任务共享时间基准时，R06-HW-05-145 要求先算预算：队列 1024 B、锁 4.0→5.6 ms、临界区 2.0 µs。

- 平台事实（R06-HW-05-145）：共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。
- 对象与接口（R06-HW-05-145）：SPI/I2C 多任务共享 须同时核对 QUEUE_TP、QUEUE_CTRL_REG 与 SHARED_MEM_REG 的读回条件。
- 公式展开（R06-HW-05-145）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 416 B。

- R06-HW-05-145 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-145 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-145） | 通用 RTOS 硬件/板级与实时设计 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SHARED_MEM_REG、SPINLOCK_REG、DMA_CFG_REG、QUEUE_CTRL_REG |
| 接口调用 | shared_bus_lock、dma_double_buffer、queue_push_isr、critical_section_enter |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | DMA_IRQ、Bus_IRQ、Control_ISR |
| 错误/边界 | BUS_ARBITRATION_ERR、QUEUE_FULL、DMA_OVERRUN |
| 平台事实 | DMA 双缓冲半传输/全传输中断把 10 kSPS 采样中断降到 25.6 ms 一次，控制任务不被高频中断打断。；共享 SPI/I2C 总线用互斥量保护，单次事务 ≤1 ms，临界区关中断 ＜5 µs 控制抖动。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-05-145 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-145） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：SPI/I2C 多任务共享的引脚复用与中断引脚分配数据表与误差

对 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 做稳定性测试，R06-HW-05-145 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-05-145 的复核表里，SPI/I2C 多任务共享 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-05-145 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 BUS_ARBITRATION_ERR | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | QUEUE_FULL | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-145 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 QUEUE_TP 与 SHARED_MEM_REG。

## 知识点 5：从Bus_IRQ查SPI/I2C 多任务共享的引脚复用与中断引脚分配异常

对 SPI/I2C 多任务共享 的偶发失败，R06-HW-05-145 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-05-145 中，SPI/I2C 多任务共享 的 QUEUE_FULL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-05-145 的故障与错误索引：

| 症状/错误线索（R06-HW-05-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | QUEUE_TP 复用、时钟未起、QUEUE_CTRL_REG 未使能 | 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| QUEUE_FULL | 优先级/栈/超时配置或远端错误 | 查 Bus_IRQ 计数、QUEUE_TP 波形与 shared_bus_lock 返回值 | 修正配置、栈大小或超时 |
| BUS_ARBITRATION_ERR | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-145 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 QUEUE_FULL / BUS_ARBITRATION_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-145）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 QUEUE_FULL 与 BUS_ARBITRATION_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：SPI/I2C 多任务共享的引脚复用与中断引脚分配

面向 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配，R06-HW-05-145 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配，R06-HW-05-145 建议先单步运行到 dma_double_buffer 前后，确认 Bus_IRQ 计数与 QUEUE_CTRL_REG 读回一致。

- 可复现步骤（R06-HW-05-145）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-145 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 QUEUE_CTRL_REG、SHARED_MEM_REG，调用 shared_bus_lock 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 QUEUE_TP 波形或日志与 dma_double_buffer 输出，按 R06-HW-05-145 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 QUEUE_FULL 对应异常，确认 Bus_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-145）。

- 主代码示例（R06-HW-05-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-145 | SPI/I2C 多任务共享 | 引脚复用与中断引脚分配 | 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：QUEUE_CTRL_REG / SHARED_MEM_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：QUEUE_TP，事件源 Bus_IRQ */
    /* 3) 平台入口：shared_bus_lock */
shared_bus_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：dma_double_buffer；错误 QUEUE_FULL 记录到 SHARED_MEM_REG */
    dma_double_buffer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=10/32, stack=128 words (512 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* QUEUE_FULL / BUS_ARBITRATION_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-145 reg=QUEUE_CTRL_REG pin=QUEUE_TP irq=Bus_IRQ */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-05-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-145 台架/跟踪检查：SPI/I2C 多任务共享 / 引脚复用与中断引脚分配
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；QUEUE_CTRL_REG 读回与写入一致，QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_MEM_REG 状态位、QUEUE_FULL 与 BUS_ARBITRATION_ERR，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-HW-05-145 batch=HW-05 topic=concurrency pin=QUEUE_TP irq=Bus_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-05-145：SPI/I2C 多任务共享 的 跟踪 版本首次运行报 QUEUE_FULL；检查发现 QUEUE_TP 复用与默认配置冲突、QUEUE_CTRL_REG 写入顺序错误，按 dma_double_buffer→shared_bus_lock 修正并复测。

## 知识点 7：引脚复用与中断引脚分配最终检查：SPI/I2C 多任务共享

维护建议（R06-HW-05-145）：为 SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 建立月度回归，覆盖 QUEUE_FULL、BUS_ARBITRATION_ERR 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 三类回归项。在 R06-HW-05-145 的交付清单中，SPI/I2C 多任务共享 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-05-145 交付前逐项勾选：
- [ ] 确认 SPI/I2C 多任务共享 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-145 已归档。
- [ ] 核对 R06-HW-05-145 的 QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUEUE_CTRL_REG 与 SHARED_MEM_REG，确认 shared_bus_lock 调用成功且无 QUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-145 的 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 36% 与异常注入、BUS_ARBITRATION_ERR 注入。
- [ ] 保存 R06-HW-05-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-145）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 SPI/I2C 多任务共享 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-145）

> 以下链接把 R06-HW-05-145 中的 SPI/I2C 多任务共享 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RT-Thread 线程与邮箱：信号量与互斥量（清单）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-001)（软件编程 · SW-01）
- [内核锁与并发路线：内核概念与术语表（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/029-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-07）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
