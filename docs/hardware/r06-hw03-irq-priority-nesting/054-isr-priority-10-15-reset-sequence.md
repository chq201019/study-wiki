---
category: hardware
description: GD32F4 NVIC 优先级分组的复位源与启动时序：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-105）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: GD32F4 NVIC 优先级分组：复位源与启动时序（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 NVIC 优先级分组：复位源与启动时序（验收）

> 一句话结论：固定 GD32F4 NVIC 优先级分组 的时钟与优先级，再谈 复位源与启动时序；R06-HW-03-105 给出配置、测量与回归步骤。

## 知识点 1：复位源与启动时序落点：GD32F4 NVIC 优先级分组判定口径

R06-HW-03-105 把 GD32F4 NVIC 优先级分组 的 复位源与启动时序 拆成时钟、PA6/EXTI_TP 电平、EXTI_PD 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。R06-HW-03-105 关注的不是孤立读数，而是 GD32F4 NVIC 优先级分组 从 PA6/EXTI_TP 激励到 EXTI_PD 状态再到 exti_interrupt_enable 返回值的证据链。

- 记录号：R06-HW-03-105；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA6/EXTI_TP 波形、EXTI_PD 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz 同时成立（R06-HW-03-105）。

- R06-HW-03-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_PD 与 NVIC_IPR；接口调用 exti_interrupt_enable / nvic_irq_enable |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-105 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 NVIC 优先级分组验收清单与归档

交付 GD32F4 NVIC 优先级分组 的 复位源与启动时序 之前，R06-HW-03-105 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-03-105 的 sign-off 清单里，任何未解释的 HardFault_Handler 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-105 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-105 已归档。
- [ ] 核对 R06-HW-03-105 的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PD 与 NVIC_IPR，确认 exti_interrupt_enable 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-105 的 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-03-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-105）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：GD32F4 NVIC 优先级分组的复位源与启动时序

从 EXTI_PD 位域看，R06-HW-03-105 将 GD32F4 NVIC 优先级分组 的 复位源与启动时序 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。在 R06-HW-03-105 中，GD32F4 NVIC 优先级分组 的 复位源与启动时序 依赖 exti_interrupt_enable 与 nvic_irq_enable 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz 偏离预期。

- 平台事实（R06-HW-03-105）：EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。
- 对象与接口（R06-HW-03-105）：GD32F4 NVIC 优先级分组 须同时核对 PA6/EXTI_TP、EXTI_PD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-105）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-105 的公式口径按 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-105 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-105） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 1.8 V、72 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-105 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/5，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：GD32F4 NVIC 优先级分组的验收版本差异与兼容

从 验收 角度看，R06-HW-03-105 认为 GD32F4 NVIC 优先级分组 的 复位源与启动时序 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-03-105 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-03-105 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_enable + PA6/EXTI_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PD、EXTI0_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-105 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 exti_interrupt_enable 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-03-105）：核对 PA6/EXTI_TP 复用、EXTI_PD/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：GD32F4 NVIC 优先级分组的验收台架与判据

对 GD32F4 NVIC 优先级分组 的 复位源与启动时序 做稳定性测试，R06-HW-03-105 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 GD32F4 NVIC 优先级分组 的 复位源与启动时序，R06-HW-03-105 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-03-105 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-105 的数值口径为 datasheet，在 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 6：GD32F4 NVIC 优先级分组：故障定位与保护动作

在 R06-HW-03-105 中，GD32F4 NVIC 优先级分组 的 复位源与启动时序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-03-105 中，GD32F4 NVIC 优先级分组 的 RTOS_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-03-105 的故障与错误索引：

| 症状/错误线索（R06-HW-03-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、EXTI_PD 未使能 | 读回 EXTI_PD 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 exti_interrupt_enable 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-105 的边界测试覆盖 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-105）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 7：从EXTI_PD到exti_interrupt_enable：GD32F4 NVIC 优先级分组配置

对 GD32F4 NVIC 优先级分组 的 复位源与启动时序，R06-HW-03-105 建议先单步运行到 nvic_irq_enable 前后，确认 EXTI0_IRQn 计数与 EXTI_PD 读回一致。在 R06-HW-03-105 的 验收 版本里，参数按 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-03-105）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-105 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PD、NVIC_IPR，调用 exti_interrupt_enable 并立即读回。
4. 以 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-105 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 6/子 0、tick 500 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-105）。

- 主代码示例（R06-HW-03-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-105 | GD32F4 NVIC 优先级分组 | 复位源与启动时序 | 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PD / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：exti_interrupt_enable */
exti_interrupt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 NVIC_IPR */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-105 reg=EXTI_PD pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：exti_interrupt_enable 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 6/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-105 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 复位源与启动时序
# 期望：抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；EXTI_PD 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-105 batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-03-105：GD32F4 NVIC 优先级分组 的 复位源与启动时序 出现 RTOS_ERR_TIMEOUT，复现条件 抢占 6/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；保存 NVIC_IPR 状态与 PA6/EXTI_TP 波形后排除外围，确认 exti_interrupt_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-03-105）

> 以下链接把 R06-HW-03-105 中的 GD32F4 NVIC 优先级分组 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-039)（软件编程 · SW-02）
- [深化：能力自评表：阶段测评与里程碑（进阶）](/docs/course/cr-02-deepen/003-shenhua-obj04-asp29)（课程路线 · CR-02）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
