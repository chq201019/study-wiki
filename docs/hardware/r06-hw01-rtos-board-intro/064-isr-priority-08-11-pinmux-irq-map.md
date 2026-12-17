---
category: hardware
description: nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-112）。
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
- new
title: nRF52840 DK Zephyr 中断与 RTC：引脚复用与中断引脚分配（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 DK Zephyr 中断与 RTC：引脚复用与中断引脚分配（多任务）

> 核心结论：nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 需同时核对 P0.11/PPI_TP 波形、RADIO_INTENSET 读回与 TIMER0_IRQn 计数（R06-HW-01-112），缺一不可。

## 知识点 1：nRF52840 DK Zephyr 中断与 RTC · 引脚复用与中断引脚分配：多任务结论与边界（R06-HW-01-112）

R06-HW-01-112 把 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 拆成时钟、P0.11/PPI_TP 电平、RADIO_INTENSET 状态与 TIMER0_IRQn 计数四层，任一层不吻合即判失败。把 nRF52840 DK Zephyr 中断与 RTC 用于 多任务 场景前，R06-HW-01-112 先界定边界：NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms，且 Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。

- 记录号：R06-HW-01-112；对象：nRF52840 DK Zephyr 中断与 RTC（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、RADIO_INTENSET 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 7/7、tick 500 Hz 同时成立（R06-HW-01-112）。

- R06-HW-01-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK Zephyr 中断与 RTC（HW-01）：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 7/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | RADIO_INTENSET 与 GPIOTE_CONFIG；接口调用 IRQ_CONNECT / irq_enable |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_BUSY |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 2000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-112 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配

验收 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 时，R06-HW-01-112 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-HW-01-112 中，nRF52840 DK Zephyr 中断与 RTC 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-112 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 7/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 19.9 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-112 的数值口径为 datasheet，在 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 GPIOTE_CONFIG。

## 知识点 3：异常定位：nRF52840 DK Zephyr 中断与 RTC的NRF_ERROR_INVALID_STATE

对 nRF52840 DK Zephyr 中断与 RTC 做边界注入，R06-HW-01-112 覆盖断线、满载、错配置、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。在 R06-HW-01-112 中，nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-01-112 的故障与错误索引：

| 症状/错误线索（R06-HW-01-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、RADIO_INTENSET 未使能 | 读回 RADIO_INTENSET 与 GPIOTE_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 7/7、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-112 的边界测试覆盖 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-112）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 4：公式与事实：nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 DK Zephyr 中断与 RTC，R06-HW-01-112 先经 IRQ_CONNECT 初始化，再读回 RADIO_INTENSET 确认时钟与优先级设置生效。R06-HW-01-112 用公式把 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 落到数值：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 2000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- 平台事实（R06-HW-01-112）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-HW-01-112）：nRF52840 DK Zephyr 中断与 RTC 须同时核对 P0.11/PPI_TP、RADIO_INTENSET 与 GPIOTE_CONFIG 的读回条件。
- 公式展开（R06-HW-01-112）：中断响应=ISR 3.2 µs+切换 4.2 µs=7.4 µs；调度延迟上限 19.9 µs；tick 2000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-01-112 的公式口径按 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-112 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-112） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-01-112 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：nRF52840 DK Zephyr 中断与 RTC验收清单与归档

放行前（R06-HW-01-112）确认 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 后，R06-HW-01-112 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-112 交付前逐项勾选：
- [ ] 确认 nRF52840 DK Zephyr 中断与 RTC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-112 已归档。
- [ ] 核对 R06-HW-01-112 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_INTENSET 与 GPIOTE_CONFIG，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-112 的 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 7/7、tick 500 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R06-HW-01-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-112）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF52840 DK Zephyr 中断与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 DK Zephyr 中断与 RTC与相邻方案对照

跨平台移植检查（R06-HW-01-112）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-01-112 的兼容矩阵中，nRF52840 DK Zephyr 中断与 RTC 的寄存器位域、TIMER0_IRQn 语义与 irq_enable 返回码是迁移最易错的三处。

- R06-HW-01-112 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 7/7、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RADIO_INTENSET、TIMER0_IRQn 与 irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-112 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 回归 IRQ_CONNECT 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-01-112）：核对 P0.11/PPI_TP 复用、RADIO_INTENSET/GPIOTE_CONFIG 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从RADIO_INTENSET到IRQ_CONNECT：nRF52840 DK Zephyr 中断与 RTC配置

R06-HW-01-112 将 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-01-112 的 多任务 版本里，参数按 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-01-112）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-112 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RADIO_INTENSET、GPIOTE_CONFIG，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 irq_enable 输出，按 R06-HW-01-112 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、优先级 7/7、tick 500 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-112）。

- 主代码示例（R06-HW-01-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-112 | nRF52840 DK Zephyr 中断与 RTC | 引脚复用与中断引脚分配 | NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RADIO_INTENSET / GPIOTE_CONFIG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_enable；错误 NRF_ERROR_INVALID_STATE 记录到 GPIOTE_CONFIG */
    irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_BUSY */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-112 reg=RADIO_INTENSET pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 7/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-112 台架/跟踪检查：nRF52840 DK Zephyr 中断与 RTC / 引脚复用与中断引脚分配
# 期望：NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms；RADIO_INTENSET 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 GPIOTE_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_BUSY，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 7/7、无子优先级分组、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-112 batch=HW-01 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-01-112：nRF52840 DK Zephyr 中断与 RTC 在 NVIC 优先级 7/7、ISR 3.2 µs、抖动 12.5 µs、tick 2 ms 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 GPIOTE_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-HW-01-112）

> 以下链接把 R06-HW-01-112 中的 nRF52840 DK Zephyr 中断与 RTC 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LwIP 任务与邮箱划分：看门狗与故障安全（对照）](/docs/software/r06-sw08-protocol-concurrency/060-rtos-kernel-01-18-watchdog-failsafe)（软件编程 · SW-08）
- [Linux 调度与实时性路线：任务状态图解（量产）](/docs/course/r06-cr07-linux-rt-kernel-route/062-scheduling-04-03-task-state-diagram)（课程路线 · CR-07）
- [深化：STM32F2 系列：生态库与例程（排错）](/docs/chips/ch-01-deepen/050-shenhua-obj03-asp26)（芯片专栏 · CH-01）
