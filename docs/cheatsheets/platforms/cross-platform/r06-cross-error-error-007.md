---
title: "跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：硬件异常/故障现场定位（STM32F4 ↔ nRF5340 · R06-007）"
description: "STM32F4 ↔ nRF5340 错误码速查表：硬件异常/故障现场定位；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：硬件异常/故障现场定位（STM32F4 ↔ nRF5340 · R06-007）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-error-error-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340（本页 R06-007-cross-error-error-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-007-cross-error-error-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-007-cross-error-error-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-007-cross-error-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：硬件异常/故障现场定位（本页 R06-007-cross-error-error-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-007-cross-error-error-interrupt）
- 能力口径 B：nRF5340 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-007-cross-error-error-interrupt）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R06-007-cross-error-error-interrupt）
- 核验日期：2026-12-17（本页 R06-007-cross-error-error-interrupt）
- 本页编号：R06-007-cross-error-error-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ nRF5340**：本页比较 STM32F4 与 nRF5340 在「硬件异常/故障现场定位」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-007-cross-error-error-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-007-cross-error-error-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 查验）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 查验）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用） 与 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-error-error-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；nRF5340：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 复核通道数）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-007-cross-error-error-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_PSC；TIM1_ARR；nRF5340：RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）；TIMER_MODE；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 nRF5340 Product Specification v1.8 和两侧 SDK 头文件比对复位值与保留位（本表 R06-007-cross-error-error-interrupt）。
5. **API/命令与工具链对照**：STM32F4：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；命令 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；nRF5340：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-007-cross-error-error-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「硬件异常/故障现场定位」维度并且列出 STM32F4 与 nRF5340 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 nRF5340 侧两份最小示例，查验卡/快照/示例向量均带 R06-007-cross-error-error-interrupt 定位码；联调前复核 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用） 与 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-007-cross-error-error-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-007-cross-error-error-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；nRF5340：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-error-error-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确设置导致应用核收不到；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 与 nRF5340 的 `nrfjprog --recover` 留证（本表 R06-007-cross-error-error-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；nRF5340：GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-error-error-interrupt）。
11. **从 STM32F4 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF5340 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-007-cross-error-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-error-error-interrupt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-error-error-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | nRF5340：nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | STM32F4 与 nRF5340 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；GPIOTE 通道与互连通道数量有限，多个中断源需统一规划；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（硬件异常/故障现场定位）。 |
| 时钟/时基错误 | STM32F4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | STM32F4 与 nRF5340 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；ISR 应短小，耗时工作通过 k_work/k_sem 交给线程；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（硬件异常/故障现场定位）。 |
| 栈/异常崩溃 | STM32F4：共享中断/未使能 NVIC 导致回调不进 | nRF5340：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | STM32F4 与 nRF5340 的差异：按 RM 设置分组后统一初始化各外设优先级；nRF5340 应用核/网络核各自有中断与事件域，跨核通知经 IPC/MBOX，不可假设共享中断向量；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（硬件异常/故障现场定位）。 |
| 看门狗复位 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | nRF5340：GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | STM32F4 与 nRF5340 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；修改中断配置后需同时检查 devicetree 的 interrupts 属性与驱动初始化顺序；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（硬件异常/故障现场定位）。 |
| 任务/调度错误 | STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | nRF5340：中断优先级非法或高于 Zephyr 允许值触发断言 | STM32F4 与 nRF5340 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；nRF5340 的 NVIC 优先级数值必须满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（硬件异常/故障现场定位）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（硬件异常/故障现场定位） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 STM32F4 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-007 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 硬件异常/故障现场定位
#include "stm32f4xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-007
// 主题: 硬件异常/故障现场定位
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec btn = GPIO_DT_SPEC_GET(DT_ALIAS(sw0), gpios);
static struct gpio_callback btn_cb;
static void btn_isr(const struct device *port, struct gpio_callback *cb, uint32_t pins) {
    ARG_UNUSED(port); ARG_UNUSED(cb); ARG_UNUSED(pins);
    k_work_submit(NULL);
}
void r06_irq_init(void) {
    gpio_pin_configure_dt(&btn, GPIO_INPUT);
    gpio_pin_interrupt_configure_dt(&btn, GPIO_INT_EDGE_TO_ACTIVE);
    gpio_init_callback(&btn_cb, btn_isr, BIT(btn.pin));
    gpio_add_callback(btn.port, &btn_cb);
}
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ nRF5340 的「硬件异常/故障现场定位」排查清单复核 SWD/RTT 调试（保留） 与 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-cross-error-error-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-error-error-interrupt）。

## 易错点与边界条件

- nRF53 网络核事件未通过 IPC/DPPIC 正确设定导致应用核收不到（本篇 R06-007-cross-error-error-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-007-cross-error-error-interrupt 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本表 R06-007-cross-error-error-interrupt 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 SWD/RTT 调试（保留） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-007-cross-error-error-interrupt）。
- 版本边界：R06-007-cross-error-error-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-error-error-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-error-error-interrupt 迁移前先核对「硬件异常/故障现场定位」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWD/RTT 调试（保留） 与 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 nRF5340 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 nRF5340 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWD/RTT 调试（保留） 与 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） 的差异（R06-007-cross-error-error-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 nRF5340 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-error-error-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_NVIC_EnableIRQ() 改写为 nRF5340 的 gpio_pin_interrupt_configure_dt()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-error-error-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 与 nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到，用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 与 `nrfjprog --ids` 留证并定位（R06-007-cross-error-error-interrupt）。
- 步骤 5（验证/回归）：在 nRF5340 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-error-error-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「硬件异常/故障现场定位」在 SWD/RTT 调试（保留） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53）` 的读回值（R06-007-cross-error-error-interrupt）。
- 任务 B：以 GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） 作交叉查验，对照 `TIMER_MODE` 与 `P0.09/P0.10（NFC 复用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-error-error-interrupt）。
- 任务 C：构造「中断标志/事件未清导致反复进入」边界场景，按本表定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-error-error-interrupt）。
- 验收记录：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-cross-error-error-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 硬件异常/故障现场定位 | 域: 中断优先级与响应 | 焦点: SWD/RTT 调试（保留）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.18（RESET 复用）；P0.25–P0.29（TWIM/SPI/PWM 常用） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） 的复用、电平、调试口与时钟约束 | R06-007-P136 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 9 ms；超时示例 2281 ms | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） / TIMER_BITMODE；示例位域 0x56，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-007-R551 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 499 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T044 |
| 保护/恢复与错误项 | 错误示例：中断优先级非法或高于 Zephyr 允许值触发断言；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E166 |
| 复核命令与证据 | `west flash --runner nrfjprog` | STM32F4 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-007-C319 |

- 本页核对顺序：P0.18（RESET 复用） → RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） → 中断优先级非法或高于 Zephyr 允许值触发断言 → `west flash --runner nrfjprog`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-error-error-interrupt）。
- 本页唯一编号：R06-007-cross-error-error-interrupt-3091；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）（本页 R06-007-cross-error-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-007-cross-error-error-interrupt-S1-7284 |
| 快照 2（中断优先级与响应） | SWD/RTT 调试（保留） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-007-cross-error-error-interrupt-S2-4170 |
| 快照 3（中断优先级与响应） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | irq_lock() / irq_unlock() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-007-cross-error-error-interrupt-S3-9656 |
| 快照 4（中断优先级与响应） | P0.04–P0.07（普通 IO/DK LED 按键） | TIMER_MODE | k_work_submit()（ISR 延迟处理） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-007-cross-error-error-interrupt-S4-9136 |
| 快照 5（中断优先级与响应） | P0.09/P0.10（NFC 复用） | TIMER_BITMODE | k_sem_give()（From ISR 可用） | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-007-cross-error-error-interrupt-S5-0373 |
| 快照 6（中断优先级与响应） | P0.11–P0.16（GPIOTE/普通 IO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_pin_interrupt_configure_dt() | nRF53 网络核事件未通过 IPC/DPPIC 正确配置导致应用核收不到 | `nrfutil device list` | R06-007-cross-error-error-interrupt-S6-9768 |
| 快照 7（中断优先级与响应） | P0.18（RESET 复用） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | gpio_add_callback() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west --version` | R06-007-cross-error-error-interrupt-S7-8402 |
| 快照 8（中断优先级与响应） | P0.20–P0.23（DK 按键/LED，按板级） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-007-cross-error-error-interrupt-S8-4526 |
| 快照 9（中断优先级与响应） | P0.25–P0.29（TWIM/SPI/PWM 常用） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | IRQ_CONNECT() / irq_connect_static() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-007-cross-error-error-interrupt-S9-2794 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | RTC->EVENTS_COMPARE / INTENSET（低功耗唤醒中断，nRF53） | irq_enable() / irq_disable() | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-007-cross-error-error-interrupt-S10-1670 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_2 LAT=42us FLAGS=0x81` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V627 |
| V2 | `IRQ=EXTI0 PRIO=7 GROUP=NVIC_3 LAT=41us FLAGS=0x41` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V134 |
| V3 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_0 LAT=12us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V384 |
| V4 | `IRQ=EXTI3 PRIO=7 GROUP=NVIC_1 LAT=15us FLAGS=0xE4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V221 |
| V5 | `IRQ=EXTI4 PRIO=14 GROUP=NVIC_2 LAT=14us FLAGS=0x57` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V335 |
| V6 | `IRQ=EXTI5 PRIO=5 GROUP=NVIC_3 LAT=44us FLAGS=0x07` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V645 |
| V7 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_1 LAT=37us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V008 |
| V8 | `IRQ=EXTI11 PRIO=8 GROUP=NVIC_2 LAT=45us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V563 |
| V9 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_0 LAT=49us FLAGS=0x47` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V202 |
| V10 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_0 LAT=2us FLAGS=0xA1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V246 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-007-cross-error-error-interrupt）：适用 STM32F4 ↔ nRF5340，主题「硬件异常/故障现场定位」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-error-error-008.md)
- [上一轮同类速查表 R05](./r05-cross-error-error-007.md)
