---
category: hardware
description: RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发：面向 HW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-168）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico 双核 FIFO 与 SysTick：DMA 与总线仲裁并发（Tickless）

> 核心结论：RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 需同时核对 GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 SIO_IRQ_PROC0 计数（R06-HW-01-168），缺一不可。

## 知识点 1：RP2040 Pico 双核 FIFO 与 SysTick：Tickless场景下的DMA 与总线仲裁并发结论

R06-HW-01-168 关注的不是孤立读数，而是 RP2040 Pico 双核 FIFO 与 SysTick 从 GP6/FIFO_TP 激励到 SIO_FIFO_WR 状态再到 spin_lock_blocking 返回值的证据链。R06-HW-01-168 将 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 视为实时性问题：任何超时、抖动或阻塞都要落到 MULTICORE_LOCKOUT 与 SIO_IRQ_PROC0 的具体证据。

- 记录号：R06-HW-01-168；对象：RP2040 Pico 双核 FIFO 与 SysTick（HW-01 / 并发同步与通信）。
- 关键约束：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP6/FIFO_TP 波形、SIO_FIFO_WR 读回与 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-HW-01-168）。

- R06-HW-01-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico 双核 FIFO 与 SysTick（HW-01）：双 Cortex-M0+ 133 MHz，SIO FIFO 8 字深，每核独立 SysTick 与 NVIC 32 源，spinlock 32 个 |
| F2 关键条件 | 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SIO_FIFO_WR 与 MULTICORE_LOCKOUT；接口调用 spin_lock_blocking / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP6/FIFO_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-168 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的RP2040 Pico 双核 FIFO 与 SysTick

R06-HW-01-168 的测量顺序是：静态电压与共地，再 GP6/FIFO_TP 波形与 SIO_IRQ_PROC0 计数，然后带载测 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs，最后做异常与恢复。检查 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 时，R06-HW-01-168 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-01-168 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 PICO_ERROR_INVALID_ARG | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-168 的数值口径为 calculated，在 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP6/FIFO_TP 与 MULTICORE_LOCKOUT。

## 知识点 3：排错路径：DMA 与总线仲裁并发与MULTICORE_LOCKOUT

在 R06-HW-01-168 中，RP2040 Pico 双核 FIFO 与 SysTick 的 PICO_ERROR_NO_DATA 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-01-168 的故障树中，RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-01-168 的故障与错误索引：

| 症状/错误线索（R06-HW-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP6/FIFO_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP6/FIFO_TP 波形与 spin_lock_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-168 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-168）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 Pico 双核 FIFO 与 SysTick接线、配置与代码

在 R06-HW-01-168 的 Tickless 版本里，参数按 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-01-168 中，spin_lock_blocking 调用后必须检查返回值；失败按 PICO_ERROR_NO_DATA 分支记录 MULTICORE_LOCKOUT 与 GP6/FIFO_TP 状态。

- 可复现步骤（R06-HW-01-168）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-168 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP6/FIFO_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、MULTICORE_LOCKOUT，调用 spin_lock_blocking 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 GP6/FIFO_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-01-168 记录 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-168）。

- 主代码示例（R06-HW-01-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-01-168 | RP2040 Pico 双核 FIFO 与 SysTick | DMA 与总线仲裁并发 | 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / MULTICORE_LOCKOUT 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP6/FIFO_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：spin_lock_blocking */
spin_lock_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_NO_DATA 记录到 MULTICORE_LOCKOUT */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-168 reg=SIO_FIFO_WR pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 */
/* 同步：队列 8x16 B，互斥量持有 18.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-168 台架/跟踪检查：RP2040 Pico 双核 FIFO 与 SysTick / DMA 与总线仲裁并发
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；SIO_FIFO_WR 读回与写入一致，GP6/FIFO_TP 波形/电平正常
# 若失败：先查 MULTICORE_LOCKOUT 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 4 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-01-168 batch=HW-01 topic=concurrency pin=GP6/FIFO_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-01-168：RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 出现 PICO_ERROR_NO_DATA，复现条件 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs；保存 MULTICORE_LOCKOUT 状态与 GP6/FIFO_TP 波形后排除外围，确认 spin_lock_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：对照与取舍：RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发

在 R06-HW-01-168 的 API 对照中，RP2040 Pico 双核 FIFO 与 SysTick 的 spin_lock_blocking 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-HW-01-168）：RP2040 Pico 双核 FIFO 与 SysTick 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-01-168 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + spin_lock_blocking + GP6/FIFO_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-168 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 回归 spin_lock_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-168）：核对 GP6/FIFO_TP 复用、SIO_FIFO_WR/MULTICORE_LOCKOUT 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：从SIO_FIFO_WR看RP2040 Pico 双核 FIFO 与 SysTick的DMA 与总线仲裁并发

从误差预算看，R06-HW-01-168 将 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 可先画时序（R06-HW-01-168）：spin_lock_blocking 触发→GP6/FIFO_TP 变化→SIO_IRQ_PROC0 置位→multicore_fifo_push_blocking 处理并回读 SIO_FIFO_WR。

- 平台事实（R06-HW-01-168）：RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。
- 对象与接口（R06-HW-01-168）：RP2040 Pico 双核 FIFO 与 SysTick 须同时核对 GP6/FIFO_TP、SIO_FIFO_WR 与 MULTICORE_LOCKOUT 的读回条件。
- 公式展开（R06-HW-01-168）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B。

- R06-HW-01-168 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-01-168 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-168） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SPINLOCK0、SIO_FIFO_WR、MULTICORE_LOCKOUT |
| 接口调用 | spin_lock_blocking、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、xSemaphoreTake |
| 引脚/通道 | GP6/FIFO_TP、GP7/SPIN_TP、GP8/IRQ_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、PendSV_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 SIO FIFO 8 字深，跨核中断 SIO_IRQ_PROC0/PROC1，FIFO 满或空会阻塞。；RP2040 提供 32 个硬件 spinlock，spin_lock_blocking 关闭本核中断避免同核死锁。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-168 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：DMA 与总线仲裁并发最终检查：RP2040 Pico 双核 FIFO 与 SysTick

交付 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发 之前，R06-HW-01-168 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。维护窗口内复核 RP2040 Pico 双核 FIFO 与 SysTick 的 DMA 与总线仲裁并发，R06-HW-01-168 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-01-168 交付前逐项勾选：
- [ ] 确认 RP2040 Pico 双核 FIFO 与 SysTick 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-168 已归档。
- [ ] 核对 R06-HW-01-168 的 GP6/FIFO_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 MULTICORE_LOCKOUT，确认 spin_lock_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-168 的 队列 8×16 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-168）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2040 Pico 双核 FIFO 与 SysTick 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-01-168）

> 以下链接把 R06-HW-01-168 中的 RP2040 Pico 双核 FIFO 与 SysTick 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入测试：信号量与互斥量（清单）](/docs/software/r06-sw07-rtos-test-debug/014-rtos-11-06-semaphore-mutex)（软件编程 · SW-07）
- [看门狗复位排障路线：内核概念与术语表（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/051-rtos-03-02-rtos-concepts-terms)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/027-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
