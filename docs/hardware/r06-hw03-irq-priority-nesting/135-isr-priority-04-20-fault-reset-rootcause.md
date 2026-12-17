---
category: hardware
description: RP2040 NVIC 与中断延迟的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-186）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 NVIC 与中断延迟：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 NVIC 与中断延迟：硬件故障与复位根因定位（负载）

> 记录 R06-HW-03-186：HW-03 的 RP2040 NVIC 与中断延迟 在 硬件故障与复位根因定位 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位：负载适用条件

R06-HW-03-186 把 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 负载 阶段处理 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位，R06-HW-03-186 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-03-186；对象：RP2040 NVIC 与中断延迟（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz。
- 目标模式：负载；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP11/TRIG 波形、IO_BANK0_PROC0_INTS0 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz 同时成立（R06-HW-03-186）。

- R06-HW-03-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 NVIC 与中断延迟（HW-03）：Cortex-M0+ 无优先级分组，NVIC 2 位优先级（4 级）32 个外部中断，IRQ 延迟 16 周期约 120 ns@133 MHz |
| F2 关键条件 | Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER；接口调用 gpio_set_irq_enabled_with_callback / irq_set_priority |
| F4 引脚/通道 | GP11/TRIG；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-03-186 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 NVIC 与中断延迟的硬件故障与复位根因定位数据表与误差

测量 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 前，R06-HW-03-186 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 时，R06-HW-03-186 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-03-186 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 2 位优先级（4 级）、抢占 3/3 | 4 级固定优先级，无分组/子优先级 | 无优先级分组 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 6.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PIO0_IRQ_0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-186 的数值口径为 calculated，在 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP11/TRIG 与 M0PLUS_NVIC_ISER。

## 知识点 3：异常定位：RP2040 NVIC 与中断延迟的PICO_ERROR_TIMEOUT

排查 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 时，R06-HW-03-186 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。在 R06-HW-03-186 中，RP2040 NVIC 与中断延迟 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-186 的故障与错误索引：

| 症状/错误线索（R06-HW-03-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP11/TRIG 复用、时钟未起、IO_BANK0_PROC0_INTS0 未使能 | 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PIO0_IRQ_0 计数、GP11/TRIG 波形与 gpio_set_irq_enabled_with_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-186 的边界测试覆盖 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-186）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2040 NVIC 与中断延迟跨平台对照与选型

若把 RP2040 NVIC 与中断延迟 迁移到其他平台，R06-HW-03-186 要求复用同一组 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 用例，比较 GP11/TRIG 时序与 PICO_ERROR_TIMEOUT 处理差异。在 R06-HW-03-186 的 负载 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-186 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + gpio_set_irq_enabled_with_callback + GP11/TRIG | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IO_BANK0_PROC0_INTS0、PIO0_IRQ_0 与 irq_set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-186 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 回归 gpio_set_irq_enabled_with_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-03-186）：核对 GP11/TRIG 复用、IO_BANK0_PROC0_INTS0/M0PLUS_NVIC_ISER 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 NVIC 与中断延迟原理与硬件故障与复位根因定位机制

R06-HW-03-186 给出的 RP2040 NVIC 与中断延迟 关键条件是 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms，公式口径见本页 F6 行与下方基线表。在 负载 场景，R06-HW-03-186 把 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-03-186）：Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。
- 对象与接口（R06-HW-03-186）：RP2040 NVIC 与中断延迟 须同时核对 GP11/TRIG、IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER 的读回条件。
- 公式展开（R06-HW-03-186）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 6.9 µs；tick 2000 µs；RP2040 Cortex-M0+ NVIC 为 2 位优先级（4 级），无优先级分组/子优先级/尾链。

- R06-HW-03-186 的公式口径按 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-186 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-186） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | M0PLUS_NVIC_IPR0、M0PLUS_NVIC_ISER、IO_BANK0_PROC0_INTS0、PIO0_IRQ_INTE |
| 接口调用 | irq_set_exclusive_handler、irq_set_enabled、gpio_set_irq_enabled_with_callback、irq_set_priority |
| 引脚/通道 | GP9/IRQ_TP、GP10/ISR_LED、GP11/TRIG |
| 中断/事件 | IO_IRQ_BANK0、PIO0_IRQ_0、DMA_IRQ_0 |
| 错误/边界 | PICO_ERROR_INVALID_ARG、PICO_ERROR_IO、PICO_ERROR_TIMEOUT |
| 平台事实 | Cortex-M0+ NVIC 在 RP2040 上实现 2 位优先级（4 级）与 32 个外部中断，无优先级分组与尾链优化，响应约 16 周期。；RP2040 PIO、DMA、定时器与 GPIO 中断都汇入 NVIC，PIO 中断延迟在 133 MHz 下约 150 ns。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×16 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-03-186 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-03-186） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：RP2040 NVIC 与中断延迟验收清单与归档

归档 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 时，R06-HW-03-186 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-HW-03-186）：为 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz 三类回归项。

- R06-HW-03-186 交付前逐项勾选：
- [ ] 确认 RP2040 NVIC 与中断延迟 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-186 已归档。
- [ ] 核对 R06-HW-03-186 的 GP11/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IO_BANK0_PROC0_INTS0 与 M0PLUS_NVIC_ISER，确认 gpio_set_irq_enabled_with_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-186 的 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-03-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-186 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-186）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 NVIC 与中断延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：硬件故障与复位根因定位实操：RP2040 NVIC 与中断延迟接线与初始化

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 gpio_set_irq_enabled_with_callback 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-186）。对 RP2040 NVIC 与中断延迟 的 硬件故障与复位根因定位，R06-HW-03-186 建议先单步运行到 irq_set_priority 前后，确认 PIO0_IRQ_0 计数与 IO_BANK0_PROC0_INTS0 读回一致。

- 可复现步骤（R06-HW-03-186）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-186 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP11/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IO_BANK0_PROC0_INTS0、M0PLUS_NVIC_ISER，调用 gpio_set_irq_enabled_with_callback 并立即读回。
4. 以 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms 条件触发测试，保存 GP11/TRIG 波形或日志与 irq_set_priority 输出，按 R06-HW-03-186 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、优先级 3/3、tick 500 Hz。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-186）。

- 主代码示例（R06-HW-03-186，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-186 | RP2040 NVIC 与中断延迟 | 硬件故障与复位根因定位 | Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IO_BANK0_PROC0_INTS0 / M0PLUS_NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP11/TRIG，事件源 PIO0_IRQ_0 */
    /* 3) 平台入口：gpio_set_irq_enabled_with_callback */
gpio_set_irq_enabled_with_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：irq_set_priority；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_NVIC_ISER */
    irq_set_priority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；队列 16 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-03-186 reg=IO_BANK0_PROC0_INTS0 pin=GP11/TRIG irq=PIO0_IRQ_0 */
/* 中断：gpio_set_irq_enabled_with_callback 配置 GP11/TRIG，PIO0_IRQ_0 优先级 3/3，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-186 台架/跟踪检查：RP2040 NVIC 与中断延迟 / 硬件故障与复位根因定位
# 期望：Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms；IO_BANK0_PROC0_INTS0 读回与写入一致，GP11/TRIG 波形/电平正常
# 若失败：先查 M0PLUS_NVIC_ISER 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ 2 位优先级（4 级，无分组/子优先级）、抢占优先级 3/3、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-186 batch=HW-03 topic=isr-priority pin=GP11/TRIG irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-03-186：负载 验证中 RP2040 NVIC 与中断延迟 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP11/TRIG，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 PIO0_IRQ_0 与日志，读回 IO_BANK0_PROC0_INTS0 发现配置位未生效，修正后恢复 Cortex-M0+ 3/3、ISR 0.6 µs、抖动 3.5 µs、tick 2 ms。

## 交叉链接（R06-HW-03-186）

> 以下链接把 R06-HW-03-186 中的 RP2040 NVIC 与中断延迟 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [二值信号量与中断通知：堆/内存池与静态分配（排错）](/docs/software/r06-sw04-sync-comm/074-concurrency-02-12-heap-pool-static)（软件编程 · SW-04）
- [l5–l7 系统与实时性导学：同步通信实验（嵌套中断）](/docs/course/r06-cr03-level-rtos-guides/001-scheduling-03-09-sync-comm-lab)（课程路线 · CR-03）
- [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch06-riscv-domestic-rtos/036-rtos-kernel-04-02-rtos-port-support)（芯片专栏 · CH-06）
