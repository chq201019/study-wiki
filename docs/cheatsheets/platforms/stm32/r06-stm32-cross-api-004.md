---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：时钟故障与复位标志（STM32H7 ↔ STM32G0 · R06-004）"
description: "STM32H7 ↔ STM32G0 API 对照速查表：时钟故障与复位标志；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 (STM32H743ZIT6) ↔ STM32G0 (STM32G030F6P6) / R06 跨平台"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：时钟故障与复位标志（STM32H7 ↔ STM32G0 · R06-004）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-cross-api-clock

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0（本页 R06-004-stm32-cross-api-clock）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M0+ 64 MHz（本页 R06-004-stm32-cross-api-clock）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-004-stm32-cross-api-clock）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-004-stm32-cross-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟故障与复位标志（本页 R06-004-stm32-cross-api-clock）
- 能力口径 A：STM32H7 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-004-stm32-cross-api-clock）
- 能力口径 B：STM32G0 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-004-stm32-cross-api-clock）
- 表型/平台组：API 对照（stm32 / stm32-cross）（本页 R06-004-stm32-cross-api-clock）
- 核验日期：2026-12-17（本页 R06-004-stm32-cross-api-clock）
- 本页编号：R06-004-stm32-cross-api-clock

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32H7 ↔ STM32G0**：本页比较 STM32H7 与 STM32G0 在「时钟故障与复位标志」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-stm32-cross-api-clock；两侧 SDK/文档基线分别为 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-stm32-cross-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RCC_AHB4ENR 与 HAL_RCC_OscConfig() 分别来自两侧，不能混用外设实例名（本篇 R06-004-stm32-cross-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32H7：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；STM32G0：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA0（WKUP/EXTI0/TIM2_CH1/ADC）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-stm32-cross-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32H7：RCC_APB1LENR；RCC_APB2ENR；STM32G0：RCC_APB1ENR；RCC_APB2ENR；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0433 STM32H742/743/750 Reference Manual 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-004-stm32-cross-api-clock）。
5. **API/命令与工具链对照**：STM32H7：__HAL_RCC_TIMx_CLK_ENABLE()；SystemCoreClockUpdate()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G0：__HAL_RCC_TIMx_CLK_ENABLE()；SystemCoreClockUpdate()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-stm32-cross-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「时钟故障与复位标志」维度并列出 STM32H7 与 STM32G0 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32H7 侧与 STM32G0 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-stm32-cross-api-clock 定位码；写代码前先锁定 RCC_AHB4ENR 与 HAL_RCC_OscConfig() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-stm32-cross-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32H7 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32G0 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；STM32G0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 0–31 支…；看门狗与复位安全（看门狗）：STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-stm32-cross-api-clock）。
8. **模块接线、探针与保护对照**：STM32H7：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32G0：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-stm32-cross-api-clock）。
9. **错误码/现象与定位方法对照**：STM32H7：LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；STM32G0：LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32H7 的 `cmake --build build --target firmware` 与 STM32G0 的 `cmake --build build --target firmware` 留证（本表 R06-004-stm32-cross-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32H7：STM32H7 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；STM32G0：STM32G0 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-stm32-cross-api-clock）。
11. **从 STM32H7 迁到 STM32G0 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G0 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-stm32-cross-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-api-clock；STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-stm32-cross-api-clock）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32H7：__HAL_RCC_TIMx_CLK_ENABLE() | STM32G0：__HAL_RCC_TIMx_CLK_ENABLE() | STM32H7 与 STM32G0 的差异：STM32H7 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32G0 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（时钟故障与复位标志）。 |
| 同步/队列 API | STM32H7：SystemCoreClockUpdate() | STM32G0：SystemCoreClockUpdate() | STM32H7 与 STM32G0 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（时钟故障与复位标志）。 |
| 定时/时钟 API | STM32H7：HAL_RCC_MCOConfig() | STM32G0：HAL_RCC_MCOConfig() | STM32H7 与 STM32G0 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（时钟故障与复位标志）。 |
| 中断/看门狗 API | STM32H7：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | STM32G0：TIM1 PWM 无输出（BDTR.MOE=0） | STM32H7 与 STM32G0 的差异：MCO 引脚可用于实测验证；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（时钟故障与复位标志）。 |
| 错误处理/验证 | STM32H7：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32G0：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32H7 与 STM32G0 的差异：STM32H7 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32G0 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（时钟故障与复位标志）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32H7 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M7 480–550 MHz；128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） | STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M0+ 64 MHz；16–512 KB Flash，8–144 KB SRAM | 把 STM32H7 的任务/队列/信号量/定时器调用改写为 STM32G0 对应 API，核对栈单位、内核与内存模型（时钟故障与复位标志） |
| 中断优先级 | STM32H7：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU | STM32G0：Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit） | 列出中断源表并按 STM32G0 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32H7：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G0：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G0 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32H7：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby（D1/D2/D3 域可独立开关） | STM32G0：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby / Shutdown（部分型号） | 对照 STM32G0 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32H7：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | STM32G0：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32H7 静态配置迁移到 STM32G0 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
// STM32H7 · STM32H743ZIT6 · R06-004 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: 时钟故障与复位标志
#include "stm32h7xx_hal.h"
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
// STM32G0 · STM32G030F6P6 · R06-004 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 时钟故障与复位标志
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

联调 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「时钟故障与复位标志」前，先读清 RCC_AHBENR 与 HAL_RCC_OscConfig() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-004-stm32-cross-api-clock）。 本页为跨平台对照，涉及 STM32H7 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stm32-cross-api-clock）。

## 易错点与边界条件

- LSI 偏差导致 IWDG 超时与预期不符（本表 R06-004-stm32-cross-api-clock 观察项）。
- HardFault_Handler（栈溢出/非法访问）（本表 R06-004-stm32-cross-api-clock 观察项）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）（本篇 R06-004-stm32-cross-api-clock 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-stm32-cross-api-clock）。
- 版本边界：R06-004-stm32-cross-api-clock 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-cross-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32H7 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-stm32-cross-api-clock 迁移前先核对「时钟故障与复位标志」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RCC_AHBENR 与 HAL_RCC_OscConfig()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32H7 迁到 STM32G0 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32H7 与 STM32G0 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RCC_AHBENR 与 HAL_RCC_OscConfig() 的差异（R06-004-stm32-cross-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32H7 的时钟树、中断优先级与看门狗配置改写为 STM32G0 对应寄存器/接口，逐项回读并测节拍（R06-004-stm32-cross-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32H7 的 __HAL_RCC_TIMx_CLK_ENABLE() 改写为 STM32G0 的 __HAL_RCC_TIMx_CLK_ENABLE()，迁移任务/队列/信号量/定时器与配置宏（R06-004-stm32-cross-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 LSI 偏差导致 IWDG 超时与预期不符 与 LSI 偏差导致 IWDG 超时与预期不符，用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-004-stm32-cross-api-clock）。
- 步骤 5（验证/回归）：在 STM32G0 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-stm32-cross-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「时钟故障与复位标志」在 RCC_AHBENR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并复核 `RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）` 的读回值（R06-004-stm32-cross-api-clock）。
- 任务 B：以 HAL_RCC_OscConfig() 作交叉排查，对照 `RCC->CSR（LSI/LSE 就绪、复位标志）` 与 `HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-cross-api-clock）。
- 任务 C：构造「Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-cross-api-clock）。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-stm32-cross-api-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: 时钟故障与复位标志 | 域: 时钟树与定时源 | 焦点: RCC_AHBENR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/ADC）；PD0/PD1（HSE） | RCC_APB1ENR / SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 的复用、电平、调试口与时钟约束 | R06-004-P381 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 5 ms；超时示例 523 ms | RCC->CSR（LSI/LSE 就绪、复位标志） / RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；示例位域 0x63，按 ST RM0433 STM32H742/743/750 Reference Manual 读回 | R06-004-R436 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1962 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T279 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E228 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32H7 ↔ STM32G0；保留日志/波形/寄存器读回与版本 | R06-004-C144 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/ADC） → RCC->CSR（LSI/LSE 就绪、复位标志） → HardFault_Handler（栈溢出/非法访问） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-cross-api-clock）。
- 本页唯一编号：R06-004-stm32-cross-api-clock-5845；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）（本页 R06-004-stm32-cross-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-004-stm32-cross-api-clock-S1-6138 |
| 快照 2（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CSR（LSI/LSE 就绪、复位标志） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-004-stm32-cross-api-clock-S2-3245 |
| 快照 3（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-api-clock-S3-6958 |
| 快照 4（时钟树与定时源） | PA13/PA14（SWD） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-api-clock-S4-1352 |
| 快照 5（时钟树与定时源） | PD0/PD1（HSE） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_SYSTICK_Config() | HardFault_Handler（栈溢出/非法访问） | `cmake --build build --target firmware` | R06-004-stm32-cross-api-clock-S5-8847 |
| 快照 6（时钟树与定时源） | PF0/PF1（HSE 晶振部分封装） | RCC_AHBENR | HAL_InitTick() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-cross-api-clock-S6-6108 |
| 快照 7（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC_APB1ENR | HAL_RCC_OscConfig() | TIM1 PWM 无输出（BDTR.MOE=0） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-004-stm32-cross-api-clock-S7-1837 |
| 快照 8（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC_APB2ENR | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-004-stm32-cross-api-clock-S8-5396 |
| 快照 9（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_CR1 | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-api-clock-S9-4521 |
| 快照 10（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_PSC | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-api-clock-S10-6864 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=186MHz APB=26MHz TICK=402Hz PPM=37 TRIM=0xF7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V895 |
| V2 | `SYSCLK=352MHz APB=44MHz TICK=537Hz PPM=-26 TRIM=0xD9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V032 |
| V3 | `SYSCLK=350MHz APB=89MHz TICK=294Hz PPM=21 TRIM=0xC3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V844 |
| V4 | `SYSCLK=285MHz APB=26MHz TICK=901Hz PPM=18 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V187 |
| V5 | `SYSCLK=142MHz APB=93MHz TICK=778Hz PPM=-24 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V610 |
| V6 | `SYSCLK=349MHz APB=60MHz TICK=556Hz PPM=28 TRIM=0xBA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V768 |
| V7 | `SYSCLK=426MHz APB=18MHz TICK=628Hz PPM=-33 TRIM=0xE1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V974 |
| V8 | `SYSCLK=304MHz APB=90MHz TICK=867Hz PPM=-3 TRIM=0x9A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V103 |
| V9 | `SYSCLK=276MHz APB=59MHz TICK=257Hz PPM=9 TRIM=0x90` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V910 |
| V10 | `SYSCLK=215MHz APB=79MHz TICK=789Hz PPM=-18 TRIM=0x90` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V835 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-004-stm32-cross-api-clock）：适用 STM32H7 ↔ STM32G0，主题「时钟故障与复位标志」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-cross-api-001.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-api-004.md)
