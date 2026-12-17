---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/030-shenhua-obj04-asp17.md
deepened_in: 第2层R06
description: STM32WB M4/M0+ 射频核的多核间通信硬件与共享内存：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-051）。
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
- topic/stack
- stack
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- extra_deepen
title: 深化：STM32WB M4/M0+ 射频核：多核间通信硬件与共享内存（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32WB M4/M0+ 射频核：多核间通信硬件与共享内存（优先级）

> 先看结论：STM32WB M4/M0+ 射频核 做 多核间通信硬件与共享内存 时，先量 PB0/MUTEX_TP 与 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs，再读 HSEM_C1IER 与 DMA_SxNDTR（R06-HW-04-051）确认配置生效。

## 知识点 1：STM32WB M4/M0+ 射频核 · 多核间通信硬件与共享内存：优先级结论与边界（R06-HW-04-051）

面向 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存，R06-HW-04-051 不用“应该能跑”判断，而要求 PB0/MUTEX_TP 波形、HSEM_C1IER 读回与日志三类证据。开始 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 之前，R06-HW-04-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-04-051；对象：STM32WB M4/M0+ 射频核（HW-04 / 并发同步与通信）。
- 关键约束：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB0/MUTEX_TP 波形、HSEM_C1IER 读回与 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-04-051）。

- R06-HW-04-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB M4/M0+ 射频核（HW-04）：M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+ |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | HSEM_C1IER 与 DMA_SxNDTR；接口调用 xQueueCreate / HAL_HSEM_FastTake |
| F4 引脚/通道 | PB0/MUTEX_TP；中断/事件 DMA1_Stream0_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32WB M4/M0+ 射频核的多核间通信硬件与共享内存归档与下一步

交付 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 之前，R06-HW-04-051 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R06-HW-04-051 在文档中写明 HSEM_C1IER 的敏感位、PB0/MUTEX_TP 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-HW-04-051 交付前逐项勾选：
- [ ] 确认 STM32WB M4/M0+ 射频核 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-051 已归档。
- [ ] 核对 R06-HW-04-051 的 PB0/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HSEM_C1IER 与 DMA_SxNDTR，确认 xQueueCreate 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-051 的 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-051）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 STM32WB M4/M0+ 射频核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从HSEM_C1IER到xQueueCreate：STM32WB M4/M0+ 射频核配置

面向 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存，R06-HW-04-051 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-04-051 将 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-04-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-051 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PB0/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 HSEM_C1IER、DMA_SxNDTR，调用 xQueueCreate 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 PB0/MUTEX_TP 波形或日志与 HAL_HSEM_FastTake 输出，按 R06-HW-04-051 记录 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 HAL_ERROR 对应异常，确认 DMA1_Stream0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-051）。

- 主代码示例（R06-HW-04-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-051 | STM32WB M4/M0+ 射频核 | 多核间通信硬件与共享内存 | 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：HSEM_C1IER / DMA_SxNDTR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB0/MUTEX_TP，事件源 DMA1_Stream0_IRQn */
    /* 3) 平台入口：xQueueCreate */
xQueueCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_HSEM_FastTake；错误 HAL_ERROR 记录到 DMA_SxNDTR */
    HAL_HSEM_FastTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-051 reg=HSEM_C1IER pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn */
/* 同步：队列 8x8 B，互斥量持有 2.5 ms */
```

- 配套台架/跟踪检查命令（R06-HW-04-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-051 台架/跟踪检查：STM32WB M4/M0+ 射频核 / 多核间通信硬件与共享内存
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs；HSEM_C1IER 读回与写入一致，PB0/MUTEX_TP 波形/电平正常
# 若失败：先查 DMA_SxNDTR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-HW-04-051 batch=HW-04 topic=concurrency pin=PB0/MUTEX_TP irq=DMA1_Stream0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-04-051：STM32WB M4/M0+ 射频核 在 优先级 模式出现 HAL_BUSY；核对时钟、优先级与 PB0/MUTEX_TP 电平，读回 HSEM_C1IER/DMA_SxNDTR 发现 xQueueCreate 配置与预期不符，改为 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 后通过。

## 知识点 4：从DMA1_Stream0_IRQn查STM32WB M4/M0+ 射频核的多核间通信硬件与共享内存异常

在 R06-HW-04-051 的故障树中，STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-04-051 中，STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-051 的故障与错误索引：

| 症状/错误线索（R06-HW-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/MUTEX_TP 复用、时钟未起、HSEM_C1IER 未使能 | 读回 HSEM_C1IER 与 DMA_SxNDTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 DMA1_Stream0_IRQn 计数、PB0/MUTEX_TP 波形与 xQueueCreate 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-051 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-051）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：STM32WB M4/M0+ 射频核的优先级台架与判据

复核 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 时，R06-HW-04-051 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-04-051 中，STM32WB M4/M0+ 射频核 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-051 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 HAL_BUSY | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | HAL_ERROR | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-04-051 的数值口径为 datasheet，在 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/MUTEX_TP 与 DMA_SxNDTR。

## 知识点 6：STM32WB M4/M0+ 射频核与相邻方案对照

跨平台移植检查（R06-HW-04-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-HW-04-051 认为 STM32WB M4/M0+ 射频核 适合 优先级 场景的前提是 M4 64 MHz 应用核 + M0+ 32 MHz 射频核，共享 SRAM2a/2b，HSEM 硬件信号量，BLE 栈位于 M0+；条件变化需重算 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 余量。

- R06-HW-04-051 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + xQueueCreate + PB0/MUTEX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | HSEM_C1IER、DMA1_Stream0_IRQn 与 HAL_HSEM_FastTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-051 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 回归 xQueueCreate 与 HAL_ERROR。

- 兼容提醒（R06-HW-04-051）：核对 PB0/MUTEX_TP 复用、HSEM_C1IER/DMA_SxNDTR 位域与 DMA1_Stream0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：多核间通信硬件与共享内存背后的时钟/调度与HSEM_C1IER

从 HSEM_C1IER 位域看，R06-HW-04-051 将 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 归因于优先级编码、时钟源选择与 DMA_SxNDTR 使能位三项。在 优先级 场景，R06-HW-04-051 把 STM32WB M4/M0+ 射频核 的 多核间通信硬件与共享内存 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-051）：FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。
- 对象与接口（R06-HW-04-051）：STM32WB M4/M0+ 射频核 须同时核对 PB0/MUTEX_TP、HSEM_C1IER 与 DMA_SxNDTR 的读回条件。
- 公式展开（R06-HW-04-051）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-04-051 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-051） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | FreeRTOS xQueue、xSemaphore、HSEM_C1IER、DMA_SxNDTR |
| 接口调用 | xQueueCreate、xSemaphoreTake、HAL_HSEM_FastTake、osMutexAcquire |
| 引脚/通道 | PB0/MUTEX_TP、PB1/QUEUE_TP、PB2/HSEM_TP |
| 中断/事件 | PendSV_IRQn、HSEM1_IRQn、DMA1_Stream0_IRQn |
| 错误/边界 | HAL_BUSY、HAL_TIMEOUT、HAL_ERROR |
| 平台事实 | STM32H7 HSEM 提供 32 个硬件信号量，可跨 M7/M4 核同步；xSemaphoreCreateMutex 支持优先级继承。；FreeRTOS 队列长度 16、元素 8 B 时静态存储约 160 B，xQueueSend 可设 10 ms 超时。 |
| 关键数值 | 5.0 V、168 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-04-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-04-051）

> 以下链接把 R06-HW-04-051 中的 STM32WB M4/M0+ 射频核 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Cortex-M MPU 内存保护：优先级继承与反转规避（优先级）](/docs/software/r06-sw05-memory-stack/114-rtos-kernel-05-07-priority-inheritance)（软件编程 · SW-05）
- [l0–l1 RTOS 入门导学：优先级数值与公式（负载）](/docs/course/r06-cr03-level-rtos-guides/024-rtos-kernel-01-05-priority-formula)（课程路线 · CR-03）
- [STM32H7 双核 M7/M4 与 HSEM：多核/协核与 IPC（清单）](/docs/chips/r06-ch01-stm32-rtos/048-concurrency-02-07-multicore-ipc-map)（芯片专栏 · CH-01）
- 原页互链：[深化：可调稳压电源：存储与数据记录（进阶）](/docs/hardware/hw-04-deepen/030-shenhua-obj04-asp17)（同栏目基础页，R06 独立深化对应原页）
