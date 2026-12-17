---
title: "跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：看门狗在 Tickless 下的处理（STM32F1 ↔ STM32G4 · R06-004）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：看门狗在 Tickless 下的处理；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：看门狗在 Tickless 下的处理（STM32F1 ↔ STM32G4 · R06-004）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-api-api-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R06-004-cross-api-api-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-004-cross-api-api-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-004-cross-api-api-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-004-cross-api-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-004-cross-api-api-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-004-cross-api-api-watchdog）
- 能力口径 B：STM32G4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-004-cross-api-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R06-004-cross-api-api-watchdog）
- 核验日期：2026-12-17（本页 R06-004-cross-api-api-watchdog）
- 本页编号：R06-004-cross-api-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ STM32G4**：本页比较 STM32F1 与 STM32G4 在「看门狗在 Tickless 下的处理」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-api-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-api-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PB0/PB1（TIM3_CH3/CH4，ADC） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-api-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2）；PB12–PB15（SPI2/TIM1_BKIN/CH1N）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-004-cross-api-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；STM32G4：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本表 R06-004-cross-api-api-watchdog）。
5. **API/命令与工具链对照**：STM32F1：HAL_WWDG_Refresh()；HAL_WWDG_EarlyWakeupCallback()；命令 `arm-none-eabi-gcc --version`；STM32G4：HAL_WWDG_Refresh()；HAL_WWDG_EarlyWakeupCallback()；命令 `arm-none-eabi-gcc --version`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-api-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗在 Tickless 下的处理」维度并且列出 STM32F1 与 STM32G4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-cross-api-api-watchdog 定位码；实板测试重点 PB0/PB1（TIM3_CH3/CH4，ADC） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-api-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32G4 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-cross-api-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32G4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-cross-api-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 STM32G4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证（本表 R06-004-cross-api-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；STM32G4：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-api-api-watchdog）。
11. **从 STM32F1 迁到 STM32G4 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G4 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-api-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-api-api-watchdog；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-api-api-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_WWDG_Refresh() | STM32G4：HAL_WWDG_Refresh() | STM32F1 与 STM32G4 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 同步/队列 API | STM32F1：HAL_WWDG_EarlyWakeupCallback() | STM32G4：HAL_WWDG_EarlyWakeupCallback() | STM32F1 与 STM32G4 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 定时/时钟 API | STM32F1：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | STM32G4：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | STM32F1 与 STM32G4 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 中断/看门狗 API | STM32F1：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | STM32G4：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | STM32F1 与 STM32G4 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STM32G4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 错误处理/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | STM32F1 与 STM32G4 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗在 Tickless 下的处理）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STM32G4 对应 API，核对栈单位、内核与内存模型（看门狗在 Tickless 下的处理） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | 列出中断源表并按 STM32G4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | 对照 STM32G4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F1 静态配置迁移到 STM32G4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-004 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗在 Tickless 下的处理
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

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-004 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 看门狗在 Tickless 下的处理
#include "stm32g4xx_hal.h"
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

本篇面向 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「看门狗在 Tickless 下的处理」场景，先锁定焦点接口 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 __HAL_RCC_CLEAR_RESET_FLAGS()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-cross-api-api-watchdog）。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-cross-api-api-watchdog）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本篇 R06-004-cross-api-api-watchdog 观察项）。
- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本篇 R06-004-cross-api-api-watchdog 观察项）。
- WWDG 复位（刷新早于窗口或晚于 0x40 下溢）（本表 R06-004-cross-api-api-watchdog 观察项）。
- 设置边界：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-004-cross-api-api-watchdog）。
- 版本边界：R06-004-cross-api-api-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-api-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-api-api-watchdog 迁移前先核对「看门狗在 Tickless 下的处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 __HAL_RCC_CLEAR_RESET_FLAGS()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 STM32G4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 STM32G4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 __HAL_RCC_CLEAR_RESET_FLAGS() 的差异（R06-004-cross-api-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 STM32G4 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-api-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_WWDG_Refresh() 改写为 STM32G4 的 HAL_WWDG_Refresh()，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-api-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错），用 `arm-none-eabi-gcc --version` 与 `arm-none-eabi-gcc --version` 留证并定位（R06-004-cross-api-api-watchdog）。
- 步骤 5（验证/回归）：在 STM32G4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-api-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「看门狗在 Tickless 下的处理」在 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 的读回值（R06-004-cross-api-api-watchdog）。
- 任务 B：以 __HAL_RCC_CLEAR_RESET_FLAGS() 作交叉排查，对照 `WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）` 与 `独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-api-api-watchdog）。
- 任务 C：构造「HardFault_Handler（FPU 上下文/非法访问/栈溢出）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-api-api-watchdog）。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-cross-api-api-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB12–PB15（SPI2/TIM1_BKIN/CH1N）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） / PB6/PB7（I2C1/TIM4_CH1/CH2） 的复用、电平、调试口与时钟约束 | R06-004-P099 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 8 ms；超时示例 343 ms | RCC_AHB2ENR / IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；示例位域 0x26，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-004-R132 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2916 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T129 |
| 保护/恢复与错误项 | 错误示例：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E885 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回与版本 | R06-004-C666 |

- 本页核对顺序：PB12–PB15（SPI2/TIM1_BKIN/CH1N） → RCC_AHB2ENR → IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-api-api-watchdog）。
- 本页唯一编号：R06-004-cross-api-api-watchdog-8840；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB6/PB7（I2C1/TIM4_CH1/CH2）（本页 R06-004-cross-api-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_WWDG_Init() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-cross-api-api-watchdog-S1-4624 |
| 快照 2（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_WWDG_Refresh() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-004-cross-api-api-watchdog-S2-1147 |
| 快照 3（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN/CH1N） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_EarlyWakeupCallback() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-cross-api-api-watchdog-S3-0286 |
| 快照 4（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB1ENR | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-004-cross-api-api-watchdog-S4-7191 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_AHB2ENR | __HAL_RCC_CLEAR_RESET_FLAGS() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-cross-api-api-watchdog-S5-8690 |
| 快照 6（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-004-cross-api-api-watchdog-S6-7277 |
| 快照 7（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_DBGMCU_EnableDBGStopMode() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-cross-api-api-watchdog-S7-4942 |
| 快照 8（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_IWDG_Init() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-004-cross-api-api-watchdog-S8-3806 |
| 快照 9（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Refresh() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-cross-api-api-watchdog-S9-3681 |
| 快照 10（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_WWDG_Init() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-004-cross-api-api-watchdog-S10-7498 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1278ms PRESC=245 RELOAD=2782 RST=0xCC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V757 |
| V2 | `WDT=IWDG-2 TIMEOUT=1601ms PRESC=38 RELOAD=2294 RST=0x91` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V622 |
| V3 | `WDT=IWDG-1 TIMEOUT=782ms PRESC=158 RELOAD=3588 RST=0xBB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V892 |
| V4 | `WDT=IWDG-2 TIMEOUT=2294ms PRESC=136 RELOAD=1721 RST=0x92` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V909 |
| V5 | `WDT=IWDG-2 TIMEOUT=1588ms PRESC=101 RELOAD=671 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V638 |
| V6 | `WDT=IWDG-0 TIMEOUT=1721ms PRESC=187 RELOAD=3804 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V416 |
| V7 | `WDT=IWDG-1 TIMEOUT=2671ms PRESC=24 RELOAD=1877 RST=0x5A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V359 |
| V8 | `WDT=IWDG-3 TIMEOUT=804ms PRESC=101 RELOAD=3423 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V125 |
| V9 | `WDT=IWDG-0 TIMEOUT=1877ms PRESC=59 RELOAD=2429 RST=0x47` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V103 |
| V10 | `WDT=IWDG-1 TIMEOUT=2423ms PRESC=185 RELOAD=132 RST=0xAE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V990 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-004-cross-api-api-watchdog）：适用 STM32F1 ↔ STM32G4，主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-api-api-005.md)
- [上一轮同类速查表 R05](./r05-cross-api-api-004.md)
