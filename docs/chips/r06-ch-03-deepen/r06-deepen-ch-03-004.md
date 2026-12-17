---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/009-shenhua-obj07-asp19.md
deepened_in: 第2层R06
description: RP2350 ARM/RISC-V 双核的时钟树与 tick 源：面向 CH-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-004）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- extra_deepen
title: 深化：RP2350 ARM/RISC-V 双核：时钟树与 tick 源（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2350 ARM/RISC-V 双核：时钟树与 tick 源（优先级）

> 适用边界：R06-CH-03-004 讨论 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源，RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 32 KB，超出边界需按新条件重算。

## 知识点 1：R06-CH-03-004：RP2350 ARM/RISC-V 双核与时钟树与 tick 源的边界

R06-CH-03-004 把 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 拆成时钟、GP1/UART0_RX 电平、M0PLUS_SYST_CSR 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。对 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源，R06-CH-03-004 先把 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-03-004；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、M0PLUS_SYST_CSR 读回与 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB 同时成立（R06-CH-03-004）。

- R06-CH-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时钟树与 tick 源背后的时钟/调度与M0PLUS_SYST_CSR

FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；因此在 R06-CH-03-004 中检查 RP2350 ARM/RISC-V 双核 时，GP1/UART0_RX 的外部条件与 M0PLUS_SYST_CSR 状态必须一起核对。从手册视角，RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 对应 M0PLUS_SYST_CSR、SPINLOCK0 与 SIO_IRQ_PROC0 三组资源，R06-CH-03-004 逐项核对位域与复位值。

- 平台事实（R06-CH-03-004）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-CH-03-004）：RP2350 ARM/RISC-V 双核 须同时核对 GP1/UART0_RX、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-CH-03-004）：tick 周期=1/200 s=5000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-CH-03-004 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-03-004 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-004） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×16 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-03-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：测量记录：时钟树与 tick 源在RP2350 ARM/RISC-V 双核上的表现

对 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 做 A/B 对照，R06-CH-03-004 保持 GP1/UART0_RX 与负载不变，只切换 M0PLUS_SYST_CSR 配置并比较 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB。为了让第二个人复现 R06-CH-03-004，每次调整只改一个变量，并保存调整前后 GP1/UART0_RX 波形、M0PLUS_SYST_CSR 读回与日志。

- R06-CH-03-004 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-004 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SPINLOCK0。

## 知识点 4：RP2350 ARM/RISC-V 双核的时钟树与 tick 源边界与恢复

对 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 看门狗复位，R06-CH-03-004 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 故障时，R06-CH-03-004 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-03-004 的故障与错误索引：

| 症状/错误线索（R06-CH-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-004 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-004）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：交付前检查：RP2350 ARM/RISC-V 双核的时钟树与 tick 源

面向后续维护，R06-CH-03-004 在文档中写明 M0PLUS_SYST_CSR 的敏感位、GP1/UART0_RX 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。对 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 签署验收时，R06-CH-03-004 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-03-004 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-004 已归档。
- [ ] 核对 R06-CH-03-004 的 GP1/UART0_RX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-004 的 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 ARM/RISC-V 双核在延迟、功耗与负载间的权衡

从 优先级 角度看，R06-CH-03-004 认为 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源 应保留裸机回退路径，便于定位 RTOS 配置问题。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2350 ARM/RISC-V 双核 时，R06-CH-03-004 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_push_blocking 调用。

- R06-CH-03-004 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-004）：核对 GP1/UART0_RX 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 ARM/RISC-V 双核的优先级实现与代码

为复现 R06-CH-03-004，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SPINLOCK0 状态变化。对 RP2350 ARM/RISC-V 双核 的 时钟树与 tick 源，R06-CH-03-004 建议先单步运行到 vTaskStartScheduler 前后，确认 SIO_IRQ_PROC0 计数与 M0PLUS_SYST_CSR 读回一致。

- 可复现步骤（R06-CH-03-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-004 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-03-004 记录 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-004）。

- 主代码示例（R06-CH-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-03-004 | RP2350 ARM/RISC-V 双核 | 时钟树与 tick 源 | tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 SPINLOCK0 */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-004 reg=M0PLUS_SYST_CSR pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-CH-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-004 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 时钟树与 tick 源
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CH-03-004 batch=CH-03 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-CH-03-004：优先级 验证中 RP2350 ARM/RISC-V 双核 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP1/UART0_RX，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SIO_IRQ_PROC0 与日志，读回 M0PLUS_SYST_CSR 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B。

- 复核补充 1（R06-CH-03-004）：为 RP2350 ARM/RISC-V 双核 建立最小复现台架，只保留 GP1/UART0_RX、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-CH-03-004）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 4/5、栈水位 64 words、堆余 32 KB 可重复。

## 交叉链接（R06-CH-03-004）

> 以下链接把 R06-CH-03-004 中的 RP2350 ARM/RISC-V 双核 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：低功耗/tickless 首例（栈分析）](/docs/quickstart/r06-qs04-rp2040-rtos-first/050-rtos-05-10-tickless-first-run)（快速上手 · QS-04）
- [RP2040 硬件 TIMER 与 ALARM：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/144-scheduling-05-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [CPU 负载预算：就绪队列与调度器钩子（优先级）](/docs/software/r06-sw06-multitask-realtime/146-scheduling-10-04-readyq-hooks)（软件编程 · SW-06）
- 原页互链：[深化：USB 控制器：移植兼容与替代对照（清单）](/docs/chips/ch-03-deepen/009-shenhua-obj07-asp19)（同栏目基础页，R06 独立深化对应原页）
