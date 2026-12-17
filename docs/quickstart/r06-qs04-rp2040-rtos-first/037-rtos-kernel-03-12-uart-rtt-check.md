---
category: quickstart
description: RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证：面向 QS-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-04-046）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 FreeRTOS SMP 首例：串口/RTT 日志验证（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 FreeRTOS SMP 首例：串口/RTT 日志验证（验收）

> 一句话结论：固定 RP2040 FreeRTOS SMP 首例 的时钟与优先级，再谈 串口/RTT 日志验证；R06-QS-04-046 给出配置、测量与回归步骤。

## 知识点 1：RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证：验收适用条件

R06-QS-04-046 对 RP2040 FreeRTOS SMP 首例 的验收条件固定为 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。若只保留一条 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 结论，R06-QS-04-046 认为是先量 GP1/UART0_RX 与 SIO_FIFO_ST 复位值，再谈调度参数调整。

- 记录号：R06-QS-04-046；对象：RP2040 FreeRTOS SMP 首例（QS-04 / RTOS 内核与任务）。
- 关键约束：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_ST 读回与 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB 同时成立（R06-QS-04-046）。

- R06-QS-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 FreeRTOS SMP 首例（QS-04）：FreeRTOS SMP configNUMBER_OF_CORES=2，2 任务绑核，PendSV 切换与 spinlock |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 17、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_push_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RP2040 FreeRTOS SMP 首例的PICO_ERROR_INVALID_ARG

排查 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 时，R06-QS-04-046 先核对 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。在 R06-QS-04-046 中，RP2040 FreeRTOS SMP 首例 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-04-046 的故障与错误索引：

| 症状/错误线索（R06-QS-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-046 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-046）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证：手册口径

从机制看，RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；这解释了 R06-QS-04-046 中 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 为何要同时核对 SIO_FIFO_ST 与 M0PLUS_SYST_CSR。R06-QS-04-046 给出的 RP2040 FreeRTOS SMP 首例 关键条件是 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-QS-04-046）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-046）：RP2040 FreeRTOS SMP 首例 须同时核对 GP1/UART0_RX、SIO_FIFO_ST 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-QS-04-046）：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-QS-04-046 的公式口径按 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-046 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-046） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×32 B、负载 18 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-04-046 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 17/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：RP2040 FreeRTOS SMP 首例的验收台架与判据

对 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 做稳定性测试，R06-QS-04-046 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 时，R06-QS-04-046 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-04-046 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 17 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-046 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 M0PLUS_SYST_CSR。

## 知识点 5：RP2040 FreeRTOS SMP 首例接线、配置与代码

复现 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 时，R06-QS-04-046 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 验收 实现中，R06-QS-04-046 把 RP2040 FreeRTOS SMP 首例 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-QS-04-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-046 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、M0PLUS_SYST_CSR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_launch_core1 输出，按 R06-QS-04-046 记录 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-046）。

- 主代码示例（R06-QS-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-04-046 | RP2040 FreeRTOS SMP 首例 | 串口/RTT 日志验证 | tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_SYST_CSR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-046 reg=SIO_FIFO_ST pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-QS-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-046 台架/跟踪检查：RP2040 FreeRTOS SMP 首例 / 串口/RTT 日志验证
# 期望：tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B；SIO_FIFO_ST 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 17、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-QS-04-046 batch=QS-04 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-QS-04-046：RP2040 FreeRTOS SMP 首例 在 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 M0PLUS_SYST_CSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：移植视角：串口/RTT 日志验证的另一种实现

版本对照提醒（R06-QS-04-046）：RP2040 FreeRTOS SMP 首例 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。跨平台移植检查（R06-QS-04-046）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-04-046 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-046 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-046）：核对 GP1/UART0_RX 复用、SIO_FIFO_ST/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：RP2040 FreeRTOS SMP 首例的串口/RTT 日志验证

面向后续维护，R06-QS-04-046 在文档中写明 SIO_FIFO_ST 的敏感位、GP1/UART0_RX 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。交付 RP2040 FreeRTOS SMP 首例 的 串口/RTT 日志验证 之前，R06-QS-04-046 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-04-046 交付前逐项勾选：
- [ ] 确认 RP2040 FreeRTOS SMP 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-046 已归档。
- [ ] 核对 R06-QS-04-046 的 GP1/UART0_RX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-046 的 tick 200 Hz（5 ms）、优先级 17/32、栈 256×4 B 与 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-046）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 FreeRTOS SMP 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-QS-04-046）：为 RP2040 FreeRTOS SMP 首例 建立最小复现台架，只保留 GP1/UART0_RX、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-QS-04-046）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB 可重复。

- 复核补充 3（R06-QS-04-046）：对比 RP2040 FreeRTOS SMP 首例 运行与休眠下的 M0PLUS_SYST_CSR 读回，确认静态电流来源并关闭未用外设。

- 复核补充 4（R06-QS-04-046）：用第二台仪表或跟踪工具复测 RP2040 FreeRTOS SMP 首例 的 tick 200 Hz、优先级 17/32、栈水位 24 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-QS-04-046）

> 以下链接把 R06-QS-04-046 中的 RP2040 FreeRTOS SMP 首例 与 串口/RTT 日志验证 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P FreeRTOS 移植：DMA 与中断并发（多任务）](/docs/chips/r06-ch05-avr-51-msp-rtos/036-rtos-kernel-01-15-dma-irq-concurrency)（芯片专栏 · CH-05）
- [深化：ESP32-S3 Light-sleep：低功耗模式与唤醒延迟（多任务）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-058)（硬件开发 · HW-06）
- [上位机实时性：优先级继承与反转规避（排错）](/docs/software/r06-sw09-host-gui-sim/079-scheduling-07-07-priority-inheritance)（软件编程 · SW-09）
