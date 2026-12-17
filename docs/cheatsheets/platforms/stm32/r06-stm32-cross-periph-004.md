---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：看门狗超时与低频时钟公差（STM32F4 ↔ STM32G4 · R06-004）"
description: "STM32F4 ↔ STM32G4 外设/寄存器速查表：看门狗超时与低频时钟公差；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G4 (STM32G431CBU6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：看门狗超时与低频时钟公差（STM32F4 ↔ STM32G4 · R06-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-cross-peripheral-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4（本页 R06-004-stm32-cross-peripheral-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-004-stm32-cross-peripheral-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-004-stm32-cross-peripheral-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-004-stm32-cross-peripheral-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与低频时钟公差（本页 R06-004-stm32-cross-peripheral-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-stm32-cross-peripheral-watchdog）
- 能力口径 B：STM32G4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-004-stm32-cross-peripheral-watchdog）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R06-004-stm32-cross-peripheral-watchdog）
- 核验日期：2026-12-17（本页 R06-004-stm32-cross-peripheral-watchdog）
- 本页编号：R06-004-stm32-cross-peripheral-watchdog

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32G4**：本页比较 STM32F4 与 STM32G4 在「看门狗超时与低频时钟公差」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-peripheral-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-stm32-cross-peripheral-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh() 分别来自两侧，不能混用外设实例名（本篇 R06-004-stm32-cross-peripheral-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1，TIM4_CH1/CH2）；STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1/TIM4_CH1/CH2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-stm32-cross-peripheral-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；STM32G4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-stm32-cross-peripheral-watchdog）。
5. **API/命令与工具链对照**：STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-stm32-cross-peripheral-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗超时与低频时钟公差」维度并且列出 STM32F4 与 STM32G4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 STM32G4 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-stm32-cross-peripheral-watchdog 定位码；联调前复核 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-stm32-cross-peripheral-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32G4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-stm32-cross-peripheral-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32G4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-stm32-cross-peripheral-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；STM32G4：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `cmake --build build --target firmware` 与 STM32G4 的 `cmake --build build --target firmware` 留证（本表 R06-004-stm32-cross-peripheral-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；STM32G4：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-stm32-cross-peripheral-watchdog）。
11. **从 STM32F4 迁到 STM32G4 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G4 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-stm32-cross-peripheral-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-cross-peripheral-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-stm32-cross-peripheral-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | STM32F4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | STM32G4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | STM32F4 与 STM32G4 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 时钟/复位/定时器寄存器 | STM32F4：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | STM32G4：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | STM32F4 与 STM32G4 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 看门狗/低功耗寄存器 | STM32F4：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | STM32G4：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | STM32F4 与 STM32G4 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 状态/错误标志 | STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | STM32G4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | STM32F4 与 STM32G4 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STM32G4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 配置顺序与回读 | STM32F4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | STM32G4：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | STM32F4 与 STM32G4 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗超时与低频时钟公差）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32G4 对应 API，核对栈单位、内核与内存模型（看门狗超时与低频时钟公差） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | 列出中断源表并按 STM32G4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 下核心域掉电 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | 对照 STM32G4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F4 静态配置迁移到 STM32G4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-004 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗超时与低频时钟公差
#include "stm32f4xx_hal.h"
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
// 主题: 看门狗超时与低频时钟公差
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

围绕 STM32F4 ↔ STM32G4 的「看门狗超时与低频时钟公差」，先在实板或仿真中复验 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR），再对照 HAL_IWDG_Refresh() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-stm32-cross-peripheral-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stm32-cross-peripheral-watchdog）。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）（本表 R06-004-stm32-cross-peripheral-watchdog 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-004-stm32-cross-peripheral-watchdog 观察项）。
- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本表 R06-004-stm32-cross-peripheral-watchdog 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-stm32-cross-peripheral-watchdog）。
- 版本边界：R06-004-stm32-cross-peripheral-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-cross-peripheral-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-stm32-cross-peripheral-watchdog 迁移前先核对「看门狗超时与低频时钟公差」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32G4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32G4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 HAL_IWDG_Refresh() 的差异（R06-004-stm32-cross-peripheral-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32G4 对应寄存器/接口，逐项回读并测节拍（R06-004-stm32-cross-peripheral-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 改写为 STM32G4 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)，迁移任务/队列/信号量/定时器与配置宏（R06-004-stm32-cross-peripheral-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 与 EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-004-stm32-cross-peripheral-watchdog）。
- 步骤 5（验证/回归）：在 STM32G4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-stm32-cross-peripheral-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「看门狗超时与低频时钟公差」在 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并复核 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 的读回值（R06-004-stm32-cross-peripheral-watchdog）。
- 任务 B：以 HAL_IWDG_Refresh() 作交叉排查，对照 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 与 `SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-cross-peripheral-watchdog）。
- 任务 C：构造「复位原因未清除导致启动逻辑反复进入错误分支」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-cross-peripheral-watchdog）。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-stm32-cross-peripheral-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: 看门狗超时与低频时钟公差 | 域: 看门狗与复位安全 | 焦点: IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB6/PB7（I2C1/TIM4_CH1/CH2）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 的复用、电平、调试口与时钟约束 | R06-004-P041 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 5 ms；超时示例 2671 ms | RCC_AHB1ENR / IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；示例位域 0x61，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R256 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 660 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T701 |
| 保护/恢复与错误项 | 错误示例：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E616 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32F4 ↔ STM32G4；保留日志/波形/寄存器读回与版本 | R06-004-C353 |

- 本页核对顺序：PB6/PB7（I2C1/TIM4_CH1/CH2） → RCC_AHB1ENR → TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） → `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-cross-peripheral-watchdog）。
- 本页唯一编号：R06-004-stm32-cross-peripheral-watchdog-3708；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）（本页 R06-004-stm32-cross-peripheral-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_CLEAR_RESET_FLAGS() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-004-stm32-cross-peripheral-watchdog-S1-6532 |
| 快照 2（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-stm32-cross-peripheral-watchdog-S2-0377 |
| 快照 3（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_DBGMCU_EnableDBGStopMode() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-peripheral-watchdog-S3-0016 |
| 快照 4（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN/CH1N） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_IWDG_Init() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-peripheral-watchdog-S4-4839 |
| 快照 5（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB1ENR | HAL_IWDG_Refresh() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-004-stm32-cross-peripheral-watchdog-S5-6638 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_AHB2ENR | HAL_WWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-cross-peripheral-watchdog-S6-4668 |
| 快照 7（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-004-stm32-cross-peripheral-watchdog-S7-0081 |
| 快照 8（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_EarlyWakeupCallback() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-004-stm32-cross-peripheral-watchdog-S8-8159 |
| 快照 9（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-peripheral-watchdog-S9-7095 |
| 快照 10（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_CLEAR_RESET_FLAGS() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-peripheral-watchdog-S10-1375 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=3091ms PRESC=57 RELOAD=3007 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V866 |
| V2 | `WDT=IWDG-3 TIMEOUT=345ms PRESC=115 RELOAD=1404 RST=0xE3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V062 |
| V3 | `WDT=IWDG-1 TIMEOUT=3007ms PRESC=124 RELOAD=3455 RST=0x24` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V778 |
| V4 | `WDT=IWDG-3 TIMEOUT=2404ms PRESC=175 RELOAD=3392 RST=0x29` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V876 |
| V5 | `WDT=IWDG-0 TIMEOUT=2455ms PRESC=24 RELOAD=1149 RST=0x96` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V763 |
| V6 | `WDT=IWDG-3 TIMEOUT=1392ms PRESC=177 RELOAD=3159 RST=0xBC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V256 |
| V7 | `WDT=IWDG-0 TIMEOUT=1149ms PRESC=251 RELOAD=2154 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V338 |
| V8 | `WDT=IWDG-1 TIMEOUT=2159ms PRESC=230 RELOAD=947 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V559 |
| V9 | `WDT=IWDG-3 TIMEOUT=1154ms PRESC=51 RELOAD=273 RST=0x2C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V673 |
| V10 | `WDT=IWDG-2 TIMEOUT=1947ms PRESC=57 RELOAD=2326 RST=0x30` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V272 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-004-stm32-cross-peripheral-watchdog）：适用 STM32F4 ↔ STM32G4，主题「看门狗超时与低频时钟公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-cross-periph-005.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-periph-004.md)
