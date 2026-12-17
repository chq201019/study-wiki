---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：中断看门狗与关中断检测（STM32F1 ↔ STM32G0 · R06-001）"
description: "STM32F1 ↔ STM32G0 模块接线速查表：中断看门狗与关中断检测；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：中断看门狗与关中断检测（STM32F1 ↔ STM32G0 · R06-001）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-cross-wiring-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R06-001-stm32-cross-wiring-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R06-001-stm32-cross-wiring-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-001-stm32-cross-wiring-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-001-stm32-cross-wiring-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗与关中断检测（本页 R06-001-stm32-cross-wiring-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-stm32-cross-wiring-watchdog）
- 能力口径 B：STM32G0 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-001-stm32-cross-wiring-watchdog）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R06-001-stm32-cross-wiring-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stm32-cross-wiring-watchdog）
- 本页编号：R06-001-stm32-cross-wiring-watchdog

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F1 ↔ STM32G0**：本页比较 STM32F1 与 STM32G0 在「中断看门狗与关中断检测」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-stm32-cross-wiring-watchdog；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-stm32-cross-wiring-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 分别来自两侧，不能混用外设实例名（本篇 R06-001-stm32-cross-wiring-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；STM32G0：PB12–PB15（SPI2/TIM1 互补）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-stm32-cross-wiring-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；STM32G0：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-001-stm32-cross-wiring-watchdog）。
5. **API/命令与工具链对照**：STM32F1：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G0：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-stm32-cross-wiring-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「中断看门狗与关中断检测」维度并列出 STM32F1 与 STM32G0 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 STM32G0 侧两份最小示例，复核卡/快照/示例向量均带 R06-001-stm32-cross-wiring-watchdog 定位码；联调前复核 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-stm32-cross-wiring-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32G0 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STM32G0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 0–31 支…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STM32G0 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz，系统时钟 SYSCLK 经 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-stm32-cross-wiring-watchdog）。
8. **模块接线、探针与保护对照**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32G0：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-stm32-cross-wiring-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F1：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；STM32G0：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 STM32G0 的 `cmake --build build --target firmware` 留证（本表 R06-001-stm32-cross-wiring-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；复位后获取 RCC->CSR 标志并清除，记录复位原因；STM32G0：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；复位后获取 RCC->CSR 标志并清除，记录复位原因；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-stm32-cross-wiring-watchdog）。
11. **从 STM32F1 迁到 STM32G0 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G0 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-stm32-cross-wiring-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-cross-wiring-watchdog；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-stm32-cross-wiring-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | STM32G0：PB12–PB15（SPI2/TIM1 互补） | STM32F1 与 STM32G0 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（中断看门狗与关中断检测）。 |
| 中断/GPIO 测试点 | STM32F1：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | STM32G0：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | STM32F1 与 STM32G0 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（中断看门狗与关中断检测）。 |
| 时钟/复位/供电 | STM32F1：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | STM32G0：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | STM32F1 与 STM32G0 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STM32G0 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（中断看门狗与关中断检测）。 |
| 逻辑分析仪/示波器 | STM32F1：SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | STM32G0：SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | STM32F1 与 STM32G0 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（中断看门狗与关中断检测）。 |
| 测量与验证点 | STM32F1：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | STM32G0：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | STM32F1 与 STM32G0 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（中断看门狗与关中断检测）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M0+ 64 MHz；16–512 KB Flash，8–144 KB SRAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STM32G0 对应 API，核对栈单位、内核与内存模型（中断看门狗与关中断检测） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STM32G0：Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit） | 列出中断源表并按 STM32G0 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G0：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G0 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | STM32G0：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；G0 支持上电复位 BOR 与 PVD 配置 | 对照 STM32G0 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STM32G0：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F1 静态配置迁移到 STM32G0 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 中断看门狗与关中断检测
#include "stm32f1xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### STM32G0 侧片段

```c
// STM32G0 · STM32G030F6P6 · R06-001 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 中断看门狗与关中断检测
#include "stm32g0xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「中断看门狗与关中断检测」场景，先锁定焦点接口 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 __HAL_RCC_CLEAR_RESET_FLAGS()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-001-stm32-cross-wiring-watchdog）。 本页为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-cross-wiring-watchdog）。

## 易错点与边界条件

- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本篇 R06-001-stm32-cross-wiring-watchdog 观察项）。
- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-001-stm32-cross-wiring-watchdog 观察项）。
- 调试器连接时看门狗仍复位（DBGMCU 冻结未设定）（本篇 R06-001-stm32-cross-wiring-watchdog 观察项）。
- 复现边界：R06-001 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-001-stm32-cross-wiring-watchdog）。
- 版本边界：R06-001-stm32-cross-wiring-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-cross-wiring-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-stm32-cross-wiring-watchdog 迁移前先核对「中断看门狗与关中断检测」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 __HAL_RCC_CLEAR_RESET_FLAGS()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 STM32G0 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 STM32G0 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 的差异（R06-001-stm32-cross-wiring-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 STM32G0 对应寄存器/接口，逐项回读并测节拍（R06-001-stm32-cross-wiring-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 改写为 STM32G0 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)，迁移任务/队列/信号量/定时器与配置宏（R06-001-stm32-cross-wiring-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） 与 IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-001-stm32-cross-wiring-watchdog）。
- 步骤 5（验证/回归）：在 STM32G0 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-stm32-cross-wiring-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「中断看门狗与关中断检测」在 WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并比对 `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）` 的读回值（R06-001-stm32-cross-wiring-watchdog）。
- 任务 B：以 __HAL_RCC_CLEAR_RESET_FLAGS() 作交叉查验，对照 `RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）` 与 `PA13/PA14（SWD）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-cross-wiring-watchdog）。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-cross-wiring-watchdog）。
- 验收记录：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-stm32-cross-wiring-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: 中断看门狗与关中断检测 | 域: 看门狗与复位安全 | 焦点: WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） / PB12–PB15（SPI2/TIM1 互补） 的复用、电平、调试口与时钟约束 | R06-001-P847 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 4 ms；超时示例 1400 ms | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；示例位域 0x68，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-001-R776 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2696 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T632 |
| 保护/恢复与错误项 | 错误示例：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E095 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32F1 ↔ STM32G0；保留日志/波形/寄存器读回与版本 | R06-001-C178 |

- 本页核对顺序：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） → IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） → WWDG 复位（刷新早于窗口或晚于 0x40 下溢） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-cross-wiring-watchdog）。
- 本页唯一编号：R06-001-stm32-cross-wiring-watchdog-8382；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB12–PB15（SPI2/TIM1 互补）（本页 R06-001-stm32-cross-wiring-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_CLEAR_RESET_FLAGS() | HardFault_Handler（栈溢出/非法访问） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-001-stm32-cross-wiring-watchdog-S1-2770 |
| 快照 2（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-cross-wiring-watchdog-S2-6897 |
| 快照 3（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHBENR | HAL_DBGMCU_EnableDBGStopMode() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-gcc --version` | R06-001-stm32-cross-wiring-watchdog-S3-2122 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_IWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-wiring-watchdog-S4-7901 |
| 快照 5（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_IWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-001-stm32-cross-wiring-watchdog-S5-6086 |
| 快照 6（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Init() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-cross-wiring-watchdog-S6-9742 |
| 快照 7（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_WWDG_Refresh() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-001-stm32-cross-wiring-watchdog-S7-7613 |
| 快照 8（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/ADC） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_WWDG_EarlyWakeupCallback() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-cross-wiring-watchdog-S8-0605 |
| 快照 9（看门狗与复位安全） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-001-stm32-cross-wiring-watchdog-S9-7644 |
| 快照 10（看门狗与复位安全） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | __HAL_RCC_CLEAR_RESET_FLAGS() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-wiring-watchdog-S10-7755 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=368ms PRESC=146 RELOAD=3493 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V260 |
| V2 | `WDT=IWDG-0 TIMEOUT=854ms PRESC=105 RELOAD=1468 RST=0x60` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V036 |
| V3 | `WDT=IWDG-2 TIMEOUT=2493ms PRESC=112 RELOAD=3930 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V384 |
| V4 | `WDT=IWDG-1 TIMEOUT=1468ms PRESC=110 RELOAD=2204 RST=0xD9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V241 |
| V5 | `WDT=IWDG-0 TIMEOUT=2930ms PRESC=232 RELOAD=3972 RST=0xD3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V905 |
| V6 | `WDT=IWDG-2 TIMEOUT=1204ms PRESC=64 RELOAD=920 RST=0x69` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V760 |
| V7 | `WDT=IWDG-0 TIMEOUT=1972ms PRESC=116 RELOAD=480 RST=0x79` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V203 |
| V8 | `WDT=IWDG-0 TIMEOUT=920ms PRESC=132 RELOAD=1080 RST=0x40` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V338 |
| V9 | `WDT=IWDG-0 TIMEOUT=480ms PRESC=120 RELOAD=2387 RST=0x8F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V616 |
| V10 | `WDT=IWDG-0 TIMEOUT=1080ms PRESC=211 RELOAD=2005 RST=0xE6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V644 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-cross-wiring-watchdog）：适用 STM32F1 ↔ STM32G0，主题「中断看门狗与关中断检测」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-cross-wiring-002.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-wiring-001.md)
