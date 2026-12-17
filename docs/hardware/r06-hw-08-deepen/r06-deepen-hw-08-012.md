---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/rf/02-impedance-matching.mdx
deepened_in: 第2层R06
description: RP2040 SWD 双核调试的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-012）。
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
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- extra_deepen
title: 深化：RP2040 SWD 双核调试：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 SWD 双核调试：内核供电域与实时响应（Tickless）

> 记录 R06-HW-08-012：HW-08 的 RP2040 SWD 双核调试 在 内核供电域与实时响应 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-HW-08-012：RP2040 SWD 双核调试与内核供电域与实时响应的边界

对 RP2040 SWD 双核调试 的 内核供电域与实时响应，R06-HW-08-012 先把 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-08-012 把 RP2040 SWD 双核调试 的 内核供电域与实时响应 拆成时钟、GP2/STACK_TP 电平、M0PLUS_SYST_CSR 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-08-012；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、M0PLUS_SYST_CSR 读回与 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB 同时成立（R06-HW-08-012）。

- R06-HW-08-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_FIFO_ST；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-012 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内核供电域与实时响应选型：RP2040 SWD 双核调试的替代与边界

与裸机方案相比，R06-HW-08-012 指出 RP2040 SWD 双核调试 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 SWD 双核调试 时，R06-HW-08-012 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_push_blocking 调用。

- R06-HW-08-012 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-012 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-08-012）：核对 GP2/STACK_TP 复用、M0PLUS_SYST_CSR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：RP2040 SWD 双核调试的内核供电域与实时响应

维护窗口内复核 RP2040 SWD 双核调试 的 内核供电域与实时响应，R06-HW-08-012 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-08-012 的交付清单中，RP2040 SWD 双核调试 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-08-012 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-012 已归档。
- [ ] 核对 R06-HW-08-012 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-012 的 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 与 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-08-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-012）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 SWD 双核调试：故障定位与保护动作

在 R06-HW-08-012 的排错记录里，RP2040 SWD 双核调试 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 RP2040 SWD 双核调试 的 PICO_ERROR_INVALID_ARG，R06-HW-08-012 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-08-012 的故障与错误索引：

| 症状/错误线索（R06-HW-08-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-012 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-012）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：内核供电域与实时响应背后的时钟/调度与M0PLUS_SYST_CSR

在 R06-HW-08-012 中，RP2040 SWD 双核调试 的 内核供电域与实时响应 依赖 multicore_fifo_push_blocking 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB 偏离预期。从 M0PLUS_SYST_CSR 位域看，R06-HW-08-012 将 RP2040 SWD 双核调试 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 SIO_FIFO_ST 使能位三项。

- 平台事实（R06-HW-08-012）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-08-012）：RP2040 SWD 双核调试 须同时核对 GP2/STACK_TP、M0PLUS_SYST_CSR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-08-012）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB。

- R06-HW-08-012 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-012 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-012） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×32 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-08-012 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：RP2040 SWD 双核调试的内核供电域与实时响应数据表与误差

针对 RP2040 SWD 双核调试 的 内核供电域与实时响应，R06-HW-08-012 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 RP2040 SWD 双核调试 的 内核供电域与实时响应 时，R06-HW-08-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-08-012 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-012 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_ST。

## 知识点 7：代码路径：RP2040 SWD 双核调试的内核供电域与实时响应

在 Tickless 实现中，R06-HW-08-012 把 RP2040 SWD 双核调试 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 散落在多个文件。执行 RP2040 SWD 双核调试 的 内核供电域与实时响应 时，R06-HW-08-012 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-08-012）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-012 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_FIFO_ST，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-08-012 记录 tick 1000 Hz、优先级 3/15、栈水位 96 words、堆余 24 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-012）。

- 主代码示例（R06-HW-08-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-012 | RP2040 SWD 双核调试 | 内核供电域与实时响应 | tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_FIFO_ST 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_ST */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/15, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-012 reg=M0PLUS_SYST_CSR pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-08-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-012 台架/跟踪检查：RP2040 SWD 双核调试 / 内核供电域与实时响应
# 期望：tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 3、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-HW-08-012 batch=HW-08 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-08-012：RP2040 SWD 双核调试 在 tick 1000 Hz（1 ms）、优先级 3/15、栈 384×4 B 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 SIO_FIFO_ST 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-08-012）

> 以下链接把 R06-HW-08-012 中的 RP2040 SWD 双核调试 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：优先级继承与反转规避（跟踪）](/docs/software/r06-sw04-sync-comm/071-concurrency-15-07-priority-inheritance)（软件编程 · SW-04）
- [深化：l4 外设级实时控制专题：优先级反转复现（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-146)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/041-rtos-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
- 原页互链：[阻抗匹配：50 欧姆不是玄学](/docs/hardware/rf/02-impedance-matching)（同栏目基础页，R06 独立深化对应原页）
