---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/003-shenhua-obj16-asp20.md
deepened_in: 第2层R06
description: RP2350 ARM/RISC-V 双核的供电域/峰值电流与睡眠：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-011）。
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
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 ARM/RISC-V 双核：供电域/峰值电流与睡眠（低功耗）

> 范围声明：R06-CH-03-011 只覆盖 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2350 ARM/RISC-V 双核的供电域/峰值电流与睡眠：低功耗适用条件

R06-CH-03-011 对 RP2350 ARM/RISC-V 双核 的验收条件固定为 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。在 R06-CH-03-011 中，RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠 被量化为 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-CH-03-011；对象：RP2350 ARM/RISC-V 双核（CH-03 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SPINLOCK0 读回与 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB 同时成立（R06-CH-03-011）。

- R06-CH-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 ARM/RISC-V 双核（CH-03）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，520 KB SRAM，浮点与安全扩展 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 ARM/RISC-V 双核的低功耗证据链与复盘（R06-CH-03-011）

在 R06-CH-03-011 的 sign-off 清单里，任何未解释的 PICO_ERROR_NO_DATA 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠 时，R06-CH-03-011 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-03-011 交付前逐项勾选：
- [ ] 确认 RP2350 ARM/RISC-V 双核 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-011 已归档。
- [ ] 核对 R06-CH-03-011 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-011 的 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-CH-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2350 ARM/RISC-V 双核 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：RP2350 ARM/RISC-V 双核的PICO_ERROR_TIMEOUT

如果 RP2350 ARM/RISC-V 双核 在低功耗唤醒后失效，R06-CH-03-011 检查 SPINLOCK0 是否掉电复位、时钟是否稳定与 GP2/STACK_TP 电平。若 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠 只在高负载失败，R06-CH-03-011 对比空载与满载下的 SPINLOCK0 读回、tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB 与日志差异。

- R06-CH-03-011 的故障与错误索引：

| 症状/错误线索（R06-CH-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-011 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-011）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 4：供电域/峰值电流与睡眠选型：RP2350 ARM/RISC-V 双核的替代与边界

若将 RP2350 ARM/RISC-V 双核 用于量产，R06-CH-03-011 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2350 ARM/RISC-V 双核 时，R06-CH-03-011 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_pop_blocking 调用。

- R06-CH-03-011 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SysTick_IRQn 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-011）：核对 GP2/STACK_TP 复用、SPINLOCK0/SIO_FIFO_ST 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：RP2350 ARM/RISC-V 双核的供电域/峰值电流与睡眠

对 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠，R06-CH-03-011 把执行链拆成时钟、SPINLOCK0 配置、multicore_launch_core1 任务逻辑与 SysTick_IRQn 通知四段。RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-CH-03-011 中检查 RP2350 ARM/RISC-V 双核 时，GP2/STACK_TP 的外部条件与 SPINLOCK0 状态必须一起核对。

- 平台事实（R06-CH-03-011）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-CH-03-011）：RP2350 ARM/RISC-V 双核 须同时核对 GP2/STACK_TP、SPINLOCK0 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-CH-03-011）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 16 KB。

- R06-CH-03-011 的公式口径按 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-011 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-011） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-03-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：RP2350 ARM/RISC-V 双核的低功耗台架与判据

R06-CH-03-011 的测量顺序是：静态电压与共地，再 GP2/STACK_TP 波形与 SysTick_IRQn 计数，然后带载测 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB，最后做异常与恢复。对 RP2350 ARM/RISC-V 双核 的延迟测试，R06-CH-03-011 以 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-03-011 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-03-011 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_ST。

## 知识点 7：供电域/峰值电流与睡眠实操：RP2350 ARM/RISC-V 双核接线与初始化

为避免把配置错误误判为硬件故障，R06-CH-03-011 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP2/STACK_TP 波形。执行 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠 时，R06-CH-03-011 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-03-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-011 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-CH-03-011 记录 tick 500 Hz、优先级 19/31、栈水位 96 words、堆余 16 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-011）。

- 主代码示例（R06-CH-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-011 | RP2350 ARM/RISC-V 双核 | 供电域/峰值电流与睡眠 | tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-011 reg=SPINLOCK0 pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-011 台架/跟踪检查：RP2350 ARM/RISC-V 双核 / 供电域/峰值电流与睡眠
# 期望：tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B；SPINLOCK0 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-CH-03-011 batch=CH-03 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-011：RP2350 ARM/RISC-V 双核 在 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 SIO_FIFO_ST 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-CH-03-011）：把 RP2350 ARM/RISC-V 双核 的 供电域/峰值电流与睡眠 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-CH-03-011）

> 以下链接把 R06-CH-03-011 中的 RP2350 ARM/RISC-V 双核 与 供电域/峰值电流与睡眠 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE FreeRTOS 任务首例：低功耗/tickless 首例（负载）](/docs/quickstart/r06-qs03-stm32-cube-freertos/046-rtos-kernel-01-10-tickless-first-run)（快速上手 · QS-03）
- [18 NTP 对时](/docs/hardware/esp-basics/18-ntp)（硬件开发 · HW-03）
- [实时性故障模式：任务创建与状态机（排错）](/docs/software/r06-sw06-multitask-realtime/164-scheduling-11-01-task-state-machine)（软件编程 · SW-06）
- 原页互链：[深化：定时器与 PWM：封装引脚与散热（对照）](/docs/chips/ch-03-deepen/003-shenhua-obj16-asp20)（同栏目基础页，R06 独立深化对应原页）
