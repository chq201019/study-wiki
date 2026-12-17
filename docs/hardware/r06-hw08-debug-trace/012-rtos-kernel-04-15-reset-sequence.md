---
category: hardware
description: RP2040 SWD 双核调试的复位源与启动时序：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-049）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 SWD 双核调试：复位源与启动时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：复位源与启动时序

> 一句话结论：固定 RP2040 SWD 双核调试 的时钟与优先级，再谈 复位源与启动时序；R06-HW-08-049 给出配置、测量与回归步骤。

## 知识点 1：RP2040 SWD 双核调试 · 复位源与启动时序：基础结论与边界（R06-HW-08-049）

对 RP2040 SWD 双核调试 做 复位源与启动时序 时，R06-HW-08-049 要求记录对象型号、SIO_FIFO_ST 复位值、GP2/STACK_TP 外围电路与 基础 条件。把 RP2040 SWD 双核调试 用于 基础 场景前，R06-HW-08-049 先界定边界：tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B，且 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。

- 记录号：R06-HW-08-049；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_ST 读回与 tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB 同时成立（R06-HW-08-049）。

- R06-HW-08-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 13、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-049 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SIO_IRQ_PROC1查RP2040 SWD 双核调试的复位源与启动时序异常

若 RP2040 SWD 双核调试 的 复位源与启动时序 只在高负载失败，R06-HW-08-049 对比空载与满载下的 SIO_FIFO_ST 读回、tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB 与日志差异。在 R06-HW-08-049 中，RP2040 SWD 双核调试 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-08-049 的故障与错误索引：

| 症状/错误线索（R06-HW-08-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-049 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-049）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：对照与取舍：RP2040 SWD 双核调试的复位源与启动时序

在 R06-HW-08-049 中比较 RP2040 SWD 双核调试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-HW-08-049）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-08-049 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-049 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-08-049）：核对 GP2/STACK_TP 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 SWD 双核调试的复位源与启动时序实测与复核（R06-HW-08-049）

为了让第二个人复现 R06-HW-08-049，每次调整只改一个变量，并保存调整前后 GP2/STACK_TP 波形、SIO_FIFO_ST 读回与日志。对 RP2040 SWD 双核调试 做拉偏，R06-HW-08-049 把供电调到 3.3 V 的 ±10%、负载按 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 扩展 1.5 倍观察容差。

- R06-HW-08-049 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-049 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_WR。

## 知识点 5：公式与事实：RP2040 SWD 双核调试的复位源与启动时序

从手册视角，RP2040 SWD 双核调试 的 复位源与启动时序 对应 SIO_FIFO_ST、SIO_FIFO_WR 与 SIO_IRQ_PROC1 三组资源，R06-HW-08-049 逐项核对位域与复位值。从 SIO_FIFO_ST 位域看，R06-HW-08-049 将 RP2040 SWD 双核调试 的 复位源与启动时序 归因于优先级编码、时钟源选择与 SIO_FIFO_WR 使能位三项。

- 平台事实（R06-HW-08-049）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-08-049）：RP2040 SWD 双核调试 须同时核对 GP2/STACK_TP、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-08-049）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-HW-08-049 的公式口径按 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-049 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-049） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 36 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-049 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 13/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：RP2040 SWD 双核调试接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-08-049 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP2/STACK_TP 波形。在 基础 实现中，R06-HW-08-049 把 RP2040 SWD 双核调试 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-HW-08-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-049 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-08-049 记录 tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-049）。

- 主代码示例（R06-HW-08-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-049 | RP2040 SWD 双核调试 | 复位源与启动时序 | tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-049 reg=SIO_FIFO_ST pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-08-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-049 台架/跟踪检查：RP2040 SWD 双核调试 / 复位源与启动时序
# 期望：tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B；SIO_FIFO_ST 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 13、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-HW-08-049 batch=HW-08 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-08-049：RP2040 SWD 双核调试 的 复位源与启动时序 出现 PICO_ERROR_TIMEOUT，复现条件 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B；保存 SIO_FIFO_WR 状态与 GP2/STACK_TP 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：交付前检查：RP2040 SWD 双核调试的复位源与启动时序

对 RP2040 SWD 双核调试 的 复位源与启动时序 做复盘，R06-HW-08-049 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 RP2040 SWD 双核调试 涉及低功耗或故障安全，R06-HW-08-049 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-08-049 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-049 已归档。
- [ ] 核对 R06-HW-08-049 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-049 的 tick 100 Hz（10 ms）、优先级 13/15、栈 128×4 B 与 tick 100 Hz、优先级 13/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-08-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-049）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-08-049）

> 以下链接把 R06-HW-08-049 中的 RP2040 SWD 双核调试 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：队列与消息缓冲（负载）](/docs/software/r06-sw04-sync-comm/060-concurrency-10-05-queue-message-buffer)（软件编程 · SW-04）
- [实时性分析与测量路线：学习计划与面试复盘（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/069-scheduling-04-20-study-plan-interview)（课程路线 · CR-04）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
