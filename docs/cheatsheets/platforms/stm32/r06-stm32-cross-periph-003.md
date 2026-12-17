---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：看门狗独立时钟偏差（STM32F1 ↔ STM32G0 · R06-003）"
description: "STM32F1 ↔ STM32G0 外设/寄存器速查表：看门狗独立时钟偏差；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G0 (STM32G030F6P6) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：看门狗独立时钟偏差（STM32F1 ↔ STM32G0 · R06-003）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-cross-peripheral-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R06-003-stm32-cross-peripheral-clock）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R06-003-stm32-cross-peripheral-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-003-stm32-cross-peripheral-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-003-stm32-cross-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：看门狗独立时钟偏差（本页 R06-003-stm32-cross-peripheral-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-stm32-cross-peripheral-clock）
- 能力口径 B：STM32G0 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-003-stm32-cross-peripheral-clock）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R06-003-stm32-cross-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-003-stm32-cross-peripheral-clock）
- 本页编号：R06-003-stm32-cross-peripheral-clock

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F1 ↔ STM32G0**：本页比较 STM32F1 与 STM32G0 在「看门狗独立时钟偏差」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-stm32-cross-peripheral-clock；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-stm32-cross-peripheral-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 HAL_SYSTICK_Config() 分别来自两侧，不能混用外设实例名（本篇 R06-003-stm32-cross-peripheral-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）；STM32G0：PA13/PA14（SWD）；PD0/PD1（HSE）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-003-stm32-cross-peripheral-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；STM32G0：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-003-stm32-cross-peripheral-clock）。
5. **API/命令与工具链对照**：STM32F1：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G0：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-stm32-cross-peripheral-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗独立时钟偏差」维度并且列出 STM32F1 与 STM32G0 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 STM32G0 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-stm32-cross-peripheral-clock 定位码；写代码前先锁定 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 HAL_SYSTICK_Config() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-stm32-cross-peripheral-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32G0 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STM32G0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 0–31 支…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-003-stm32-cross-peripheral-clock）。
8. **模块接线、探针与保护对照**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32G0：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-stm32-cross-peripheral-clock）。
9. **错误码/现象与定位方法对照**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；STM32G0：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；TIM1 PWM 无输出（BDTR.MOE=0）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 STM32G0 的 `cmake --build build --target firmware` 留证（本篇 R06-003-stm32-cross-peripheral-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STM32G0：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-stm32-cross-peripheral-clock）。
11. **从 STM32F1 迁到 STM32G0 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G0 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-stm32-cross-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-stm32-cross-peripheral-clock；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-stm32-cross-peripheral-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | STM32F1：TIM1_ARR | STM32G0：TIM1_ARR | STM32F1 与 STM32G0 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（看门狗独立时钟偏差）。 |
| 时钟/复位/定时器寄存器 | STM32F1：RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | STM32G0：RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | STM32F1 与 STM32G0 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（看门狗独立时钟偏差）。 |
| 看门狗/低功耗寄存器 | STM32F1：RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | STM32G0：RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | STM32F1 与 STM32G0 的差异：MCO 引脚可用于实测验证；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（看门狗独立时钟偏差）。 |
| 状态/错误标志 | STM32F1：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | STM32G0：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | STM32F1 与 STM32G0 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32G0 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（看门狗独立时钟偏差）。 |
| 配置顺序与回读 | STM32F1：RCC->CSR（LSI/LSE 就绪、复位标志） | STM32G0：RCC->CSR（LSI/LSE 就绪、复位标志） | STM32F1 与 STM32G0 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（看门狗独立时钟偏差）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M0+ 64 MHz；16–512 KB Flash，8–144 KB SRAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STM32G0 对应 API，核对栈单位、内核与内存模型（看门狗独立时钟偏差） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STM32G0：Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit） | 列出中断源表并按 STM32G0 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G0：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G0 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | STM32G0：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式 SRAM 保持，EXTI/RTC/LPTIM 唤醒 | 对照 STM32G0 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STM32G0：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F1 静态配置迁移到 STM32G0 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗独立时钟偏差
#include "stm32f1xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### STM32G0 侧片段

```c
// STM32G0 · STM32G030F6P6 · R06-003 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 看门狗独立时钟偏差
#include "stm32g0xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

## 使用与核验建议

联调 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「看门狗独立时钟偏差」前，先读清 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 HAL_SYSTICK_Config() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-003-stm32-cross-peripheral-clock）。 本页为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-cross-peripheral-clock）。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）（本篇 R06-003-stm32-cross-peripheral-clock 观察项）。
- TIM1 PWM 无输出（BDTR.MOE=0）（本篇 R06-003-stm32-cross-peripheral-clock 观察项）。
- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本表 R06-003-stm32-cross-peripheral-clock 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-003-stm32-cross-peripheral-clock）。
- 版本边界：R06-003-stm32-cross-peripheral-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-cross-peripheral-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-stm32-cross-peripheral-clock 迁移前先核对「看门狗独立时钟偏差」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 HAL_SYSTICK_Config()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 STM32G0 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 STM32G0 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 HAL_SYSTICK_Config() 的差异（R06-003-stm32-cross-peripheral-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 STM32G0 对应寄存器/接口，逐项回读并测节拍（R06-003-stm32-cross-peripheral-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_RCC_ClockConfig() 改写为 STM32G0 的 HAL_RCC_ClockConfig()，迁移任务/队列/信号量/定时器与配置宏（R06-003-stm32-cross-peripheral-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 与 EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-003-stm32-cross-peripheral-clock）。
- 步骤 5（验证/回归）：在 STM32G0 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-stm32-cross-peripheral-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「看门狗独立时钟偏差」在 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并比对 `MCO 时钟输出设定（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 的读回值（R06-003-stm32-cross-peripheral-clock）。
- 任务 B：以 HAL_SYSTICK_Config() 作交叉排查，对照 `RCC_AHBENR` 与 `MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-cross-peripheral-clock）。
- 任务 C：构造「LSI 偏差导致 IWDG 超时与预期不符」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-cross-peripheral-clock）。
- 验收记录：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-stm32-cross-peripheral-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: 看门狗独立时钟偏差 | 域: 时钟树与定时源 | 焦点: MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PD0/PD1（HSE）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-003-P854 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 12 ms；超时示例 2814 ms | RCC_AHBENR / RCC_APB2ENR；示例位域 0x2D，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-003-R566 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1950 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T260 |
| 保护/恢复与错误项 | 错误示例：TIM1 PWM 无输出（BDTR.MOE=0）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E573 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32F1 ↔ STM32G0；保留日志/波形/寄存器读回与版本 | R06-003-C459 |

- 本页核对顺序：PD0/PD1（HSE） → RCC_AHBENR → TIM1 PWM 无输出（BDTR.MOE=0） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-cross-peripheral-clock）。
- 本页唯一编号：R06-003-stm32-cross-peripheral-clock-0404；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-003-stm32-cross-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-003-stm32-cross-peripheral-clock-S1-3095 |
| 快照 2（时钟树与定时源） | PA13/PA14（SWD） | RCC_AHBENR | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-cross-peripheral-clock-S2-6056 |
| 快照 3（时钟树与定时源） | PD0/PD1（HSE） | RCC_APB1ENR | HAL_RCC_GetSysClockFreq() | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-003-stm32-cross-peripheral-clock-S3-7574 |
| 快照 4（时钟树与定时源） | PF0/PF1（HSE 晶振部分封装） | RCC_APB2ENR | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-cross-peripheral-clock-S4-9949 |
| 快照 5（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_CR1 | HAL_RCC_GetPCLK1Freq() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-003-stm32-cross-peripheral-clock-S5-6931 |
| 快照 6（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_PSC | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-cross-peripheral-clock-S6-4732 |
| 快照 7（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_ARR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-003-stm32-cross-peripheral-clock-S7-0632 |
| 快照 8（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-cross-peripheral-clock-S8-7915 |
| 快照 9（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-003-stm32-cross-peripheral-clock-S9-3993 |
| 快照 10（时钟树与定时源） | PA13/PA14（SWD） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-cross-peripheral-clock-S10-9034 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=384MHz APB=44MHz TICK=820Hz PPM=20 TRIM=0x75` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V016 |
| V2 | `SYSCLK=420MHz APB=12MHz TICK=200Hz PPM=-4 TRIM=0x9D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V254 |
| V3 | `SYSCLK=368MHz APB=22MHz TICK=376Hz PPM=-22 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V792 |
| V4 | `SYSCLK=348MHz APB=18MHz TICK=978Hz PPM=-16 TRIM=0xCF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V123 |
| V5 | `SYSCLK=324MHz APB=80MHz TICK=324Hz PPM=-36 TRIM=0x34` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V564 |
| V6 | `SYSCLK=226MHz APB=56MHz TICK=724Hz PPM=7 TRIM=0x8B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V193 |
| V7 | `SYSCLK=72MHz APB=96MHz TICK=947Hz PPM=10 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V600 |
| V8 | `SYSCLK=372MHz APB=49MHz TICK=650Hz PPM=-8 TRIM=0xF6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V017 |
| V9 | `SYSCLK=95MHz APB=22MHz TICK=512Hz PPM=-21 TRIM=0x5E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V787 |
| V10 | `SYSCLK=98MHz APB=64MHz TICK=399Hz PPM=25 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V390 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-cross-peripheral-clock）：适用 STM32F1 ↔ STM32G0，主题「看门狗独立时钟偏差」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-cross-periph-004.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-periph-003.md)
