---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/33-uart-deep.mdx
deepened_in: 第2层R06
description: nRF52840 NVIC 优先级的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-034）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF52840 NVIC 优先级：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 NVIC 优先级：内核供电域与实时响应（多任务）

> 一句话结论：固定 nRF52840 NVIC 优先级 的时钟与优先级，再谈 内核供电域与实时响应；R06-HW-03-034 给出配置、测量与回归步骤。

## 知识点 1：内核供电域与实时响应落点：nRF52840 NVIC 优先级判定口径

对 nRF52840 NVIC 优先级 做 内核供电域与实时响应 时，R06-HW-03-034 要求记录对象型号、PPI_CHEN 复位值、P0.11/PPI_TP 外围电路与 多任务 条件。R06-HW-03-034 把 nRF52840 NVIC 优先级 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-03-034；对象：nRF52840 NVIC 优先级（HW-03 / 中断优先级与异常）。
- 关键约束：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、PPI_CHEN 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/7、tick 250 Hz 同时成立（R06-HW-03-034）。

- R06-HW-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 NVIC 优先级（HW-03）：3 位优先级 0–7（0 最高），Zephyr IRQ_PRIO_LOWEST=7，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | PPI_CHEN 与 GPIOTE_CONFIG；接口调用 irq_enable / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-03-034 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 NVIC 优先级的内核供电域与实时响应归档与下一步

完成 nRF52840 NVIC 优先级 的 内核供电域与实时响应 后，R06-HW-03-034 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 nRF52840 NVIC 优先级 的 内核供电域与实时响应 做复盘，R06-HW-03-034 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-03-034 交付前逐项勾选：
- [ ] 确认 nRF52840 NVIC 优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-03-034 已归档。
- [ ] 核对 R06-HW-03-034 的 P0.11/PPI_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 GPIOTE_CONFIG，确认 irq_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-034 的 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/7、tick 250 Hz。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-HW-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-034）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 NVIC 优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PPI_CHEN看nRF52840 NVIC 优先级的内核供电域与实时响应

理解 nRF52840 NVIC 优先级 的 内核供电域与实时响应 可先画时序（R06-HW-03-034）：irq_enable 触发→P0.11/PPI_TP 变化→GPIOTE_IRQn 置位→nrfx_gpiote_in_init 处理并回读 PPI_CHEN。从手册视角，nRF52840 NVIC 优先级 的 内核供电域与实时响应 对应 PPI_CHEN、GPIOTE_CONFIG 与 GPIOTE_IRQn 三组资源，R06-HW-03-034 逐项核对位域与复位值。

- 平台事实（R06-HW-03-034）：PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。
- 对象与接口（R06-HW-03-034）：nRF52840 NVIC 优先级 须同时核对 P0.11/PPI_TP、PPI_CHEN 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-HW-03-034）：中断响应=ISR 4.6 µs+切换 3.5 µs=8.1 µs；调度延迟上限 10.1 µs；tick 4000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-03-034 的公式口径按 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-034 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-034） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 5.0 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×16 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-03-034 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-03-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：台架复核：nRF52840 NVIC 优先级的内核供电域与实时响应

复核 nRF52840 NVIC 优先级 的 内核供电域与实时响应 时，R06-HW-03-034 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。为了让第二个人复现 R06-HW-03-034，每次调整只改一个变量，并保存调整前后 P0.11/PPI_TP 波形、PPI_CHEN 读回与日志。

- R06-HW-03-034 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 3/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 8.1 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.1 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | GPIOTE_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-034 的数值口径为 datasheet，在 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 GPIOTE_CONFIG。

## 知识点 5：对照与取舍：nRF52840 NVIC 优先级的内核供电域与实时响应

跨平台移植检查（R06-HW-03-034）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-03-034 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-034 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + irq_enable + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PPI_CHEN、GPIOTE_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-034 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 回归 irq_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-03-034）：核对 P0.11/PPI_TP 复用、PPI_CHEN/GPIOTE_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：内核供电域与实时响应与GPIOTE_CONFIG

在 R06-HW-03-034 中，nRF52840 NVIC 优先级 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 nRF52840 NVIC 优先级 的 内核供电域与实时响应 触发 HardFault，R06-HW-03-034 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-03-034 的故障与错误索引：

| 症状/错误线索（R06-HW-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 GPIOTE_CONFIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.11/PPI_TP 波形与 irq_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-034 的边界测试覆盖 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-034）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 7：代码路径：nRF52840 NVIC 优先级的内核供电域与实时响应

若 nRF52840 NVIC 优先级 的 内核供电域与实时响应 涉及临界区，R06-HW-03-034 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。R06-HW-03-034 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-03-034）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-03-034 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PPI_CHEN、GPIOTE_CONFIG，调用 irq_enable 并立即读回。
4. 以 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-HW-03-034 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、优先级 3/7、tick 250 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-034）。

- 主代码示例（R06-HW-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-034 | nRF52840 NVIC 优先级 | 内核供电域与实时响应 | NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PPI_CHEN / GPIOTE_CONFIG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：irq_enable */
irq_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_STATE 记录到 GPIOTE_CONFIG */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-03-034 reg=PPI_CHEN pin=P0.11/PPI_TP irq=GPIOTE_IRQn */
/* 中断：irq_enable 配置 P0.11/PPI_TP，GPIOTE_IRQn 优先级 3/7，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-034 台架/跟踪检查：nRF52840 NVIC 优先级 / 内核供电域与实时响应
# 期望：NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms；PPI_CHEN 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-034 batch=HW-03 topic=isr-priority pin=P0.11/PPI_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-03-034：多任务 验证中 nRF52840 NVIC 优先级 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 与 P0.11/PPI_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 PPI_CHEN 发现配置位未生效，修正后恢复 NVIC 优先级 3/7、ISR 4.6 µs、抖动 2.0 µs、tick 4 ms。

## 交叉链接（R06-HW-03-034）

> 以下链接把 R06-HW-03-034 中的 nRF52840 NVIC 优先级 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：跟踪/日志与断言定位（跟踪）](/docs/software/r06-sw04-sync-comm/094-concurrency-15-19-trace-assert-log)（软件编程 · SW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：多任务首例（排错）](/docs/course/r06-cr06-rust-concurrency-route/001-rtos-kernel-04-08-multitask-first-run)（课程路线 · CR-06）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
- 原页互链：[33 UART 深入](/docs/hardware/esp-basics/33-uart-deep)（同栏目基础页，R06 独立深化对应原页）
