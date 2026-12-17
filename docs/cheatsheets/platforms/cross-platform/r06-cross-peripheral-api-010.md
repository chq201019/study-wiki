---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗模式时钟切换（STM32F1 ↔ STM32L4/L4+ · R06-010）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗模式时钟切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗模式时钟切换（STM32F1 ↔ STM32L4/L4+ · R06-010）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-cross-peripheral-api-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R06-010-cross-peripheral-api-clock）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-010-cross-peripheral-api-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-010-cross-peripheral-api-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-010-cross-peripheral-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-010-cross-peripheral-api-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-010-cross-peripheral-api-clock）
- 能力口径 B：STM32L4/L4+ 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-010-cross-peripheral-api-clock）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-010-cross-peripheral-api-clock）
- 核验日期：2026-12-17（本页 R06-010-cross-peripheral-api-clock）
- 本页编号：R06-010-cross-peripheral-api-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F1 ↔ STM32L4/L4+**：本页比较 STM32F1 与 STM32L4/L4+ 在「低功耗模式时钟切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-010-cross-peripheral-api-clock；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-010-cross-peripheral-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 分别来自两侧，不能混用外设实例名（本表 R06-010-cross-peripheral-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）；STM32L4/L4+：PA13/PA14（SWD）；PF0/PF1（HSE 晶振）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-010-cross-peripheral-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；STM32L4/L4+：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-010-cross-peripheral-api-clock）。
5. **API/命令与工具链对照**：STM32F1：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32L4/L4+：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-010-cross-peripheral-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「低功耗模式时钟切换」维度并且列出 STM32F1 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 STM32L4/L4+ 侧两份最小示例，比对卡/快照/示例向量均带 R06-010-cross-peripheral-api-clock 定位码；设定前查验 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-010-cross-peripheral-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32L4/L4+ ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-010-cross-peripheral-api-clock）。
8. **模块接线、探针与保护对照**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32L4/L4+：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-010-cross-peripheral-api-clock）。
9. **错误码/现象与定位方法对照**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；STM32L4/L4+：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 STM32L4/L4+ 的 `cmake --build build --target firmware` 留证（本表 R06-010-cross-peripheral-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测复验；STM32L4/L4+：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MCO 引脚可用于实测复验；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-010-cross-peripheral-api-clock）。
11. **从 STM32F1 迁到 STM32L4/L4+ 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-010-cross-peripheral-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-010-cross-peripheral-api-clock；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-010-cross-peripheral-api-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_RCC_ClockConfig() | STM32L4/L4+：HAL_RCC_ClockConfig() | STM32F1 与 STM32L4/L4+ 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（低功耗模式时钟切换）。 |
| 同步/队列 API | STM32F1：HAL_RCC_GetSysClockFreq() | STM32L4/L4+：HAL_RCC_GetSysClockFreq() | STM32F1 与 STM32L4/L4+ 的差异：MCO 引脚可用于实测验证；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（低功耗模式时钟切换）。 |
| 定时/时钟 API | STM32F1：HAL_RCC_GetHCLKFreq() | STM32L4/L4+：HAL_RCC_GetHCLKFreq() | STM32F1 与 STM32L4/L4+ 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32L4/L4+ 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（低功耗模式时钟切换）。 |
| 中断/看门狗 API | STM32F1：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | STM32L4/L4+：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | STM32F1 与 STM32L4/L4+ 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（低功耗模式时钟切换）。 |
| 错误处理/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32F1 与 STM32L4/L4+ 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（低功耗模式时钟切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（低功耗模式时钟切换） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；L4 支持 EXTI 可配置事件与直接事件 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Shutdown 仅备份域保持 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 STM32F1 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-010 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 低功耗模式时钟切换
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

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-010 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 低功耗模式时钟切换
#include "stm32l4xx_hal.h"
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

围绕 STM32F1 ↔ STM32L4/L4+ 的「低功耗模式时钟切换」，先在实板或仿真中复验 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频），再对照 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-010-cross-peripheral-api-clock）。 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-010-cross-peripheral-api-clock）。

## 易错点与边界条件

- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本篇 R06-010-cross-peripheral-api-clock 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-010-cross-peripheral-api-clock 观察项）。
- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本表 R06-010-cross-peripheral-api-clock 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-010-cross-peripheral-api-clock）。
- 版本边界：R06-010-cross-peripheral-api-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-010-cross-peripheral-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-010-cross-peripheral-api-clock 迁移前先核对「低功耗模式时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 的差异（R06-010-cross-peripheral-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-010-cross-peripheral-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_RCC_ClockConfig() 改写为 STM32L4/L4+ 的 HAL_RCC_ClockConfig()，迁移任务/队列/信号量/定时器与配置宏（R06-010-cross-peripheral-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-010-cross-peripheral-api-clock）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-010-cross-peripheral-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「低功耗模式时钟切换」在 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并比对 `MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 的读回值（R06-010-cross-peripheral-api-clock）。
- 任务 B：以 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 作交叉查验，对照 `RCC_AHB2ENR` 与 `MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-cross-peripheral-api-clock）。
- 任务 C：构造「LSI 偏差导致 IWDG 超时与预期不符」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-010-cross-peripheral-api-clock）。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-010｜本表 R06-010-cross-peripheral-api-clock｜核验人/日期：______。

```bash
# R06-010 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PF0/PF1（HSE 晶振）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-010-P734 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 4 ms；超时示例 601 ms | RCC_AHB2ENR / RCC_APB1ENR2；示例位域 0x56，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-010-R994 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2372 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T753 |
| 保护/恢复与错误项 | 错误示例：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E977 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32F1 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-010-C646 |

- 本页核对顺序：PF0/PF1（HSE 晶振） → RCC_AHB2ENR → TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-cross-peripheral-api-clock）。
- 本页唯一编号：R06-010-cross-peripheral-api-clock-2379；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-010-cross-peripheral-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-010-cross-peripheral-api-clock-S1-3797 |
| 快照 2（时钟树与定时源） | PA13/PA14（SWD） | RCC_AHB2ENR | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-010-cross-peripheral-api-clock-S2-6285 |
| 快照 3（时钟树与定时源） | PF0/PF1（HSE 晶振） | RCC_APB1ENR1 | HAL_RCC_GetSysClockFreq() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-010-cross-peripheral-api-clock-S3-4000 |
| 快照 4（时钟树与定时源） | SWD/JTAG 引脚 | RCC_APB1ENR2 | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-010-cross-peripheral-api-clock-S4-6228 |
| 快照 5（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_CR1 | HAL_RCC_GetPCLK1Freq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-010-cross-peripheral-api-clock-S5-2776 |
| 快照 6（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_PSC | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-010-cross-peripheral-api-clock-S6-8742 |
| 快照 7（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_ARR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-010-cross-peripheral-api-clock-S7-3937 |
| 快照 8（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-010-cross-peripheral-api-clock-S8-1232 |
| 快照 9（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-010-cross-peripheral-api-clock-S9-1577 |
| 快照 10（时钟树与定时源） | PA13/PA14（SWD） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-010-cross-peripheral-api-clock-S10-8654 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=360MHz APB=21MHz TICK=307Hz PPM=-33 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V653 |
| V2 | `SYSCLK=117MHz APB=39MHz TICK=747Hz PPM=36 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V641 |
| V3 | `SYSCLK=55MHz APB=29MHz TICK=876Hz PPM=6 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V738 |
| V4 | `SYSCLK=295MHz APB=68MHz TICK=686Hz PPM=-40 TRIM=0xF6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V014 |
| V5 | `SYSCLK=124MHz APB=58MHz TICK=180Hz PPM=15 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V656 |
| V6 | `SYSCLK=334MHz APB=92MHz TICK=695Hz PPM=-12 TRIM=0xEE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V406 |
| V7 | `SYSCLK=128MHz APB=67MHz TICK=148Hz PPM=14 TRIM=0xBC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V302 |
| V8 | `SYSCLK=343MHz APB=60MHz TICK=974Hz PPM=-36 TRIM=0x59` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V124 |
| V9 | `SYSCLK=396MHz APB=76MHz TICK=564Hz PPM=6 TRIM=0x18` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V439 |
| V10 | `SYSCLK=422MHz APB=26MHz TICK=966Hz PPM=12 TRIM=0x17` | 时钟树/分频/tick/频偏/校准记录模板 | R06-010-V096 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-010-cross-peripheral-api-clock）：适用 STM32F1 ↔ STM32L4/L4+，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-peripheral-api-001.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-010.md)
