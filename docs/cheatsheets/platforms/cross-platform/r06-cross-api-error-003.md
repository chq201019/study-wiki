---
title: "跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RTC 看门狗与深睡（STM32F4 ↔ RP2040 · R06-003）"
description: "STM32F4 ↔ RP2040 错误码速查表：RTC 看门狗与深睡；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：RTC 看门狗与深睡（STM32F4 ↔ RP2040 · R06-003）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-api-error-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R06-003-cross-api-error-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-003-cross-api-error-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-003-cross-api-error-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-003-cross-api-error-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RTC 看门狗与深睡（本页 R06-003-cross-api-error-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-cross-api-error-watchdog）
- 能力口径 B：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-003-cross-api-error-watchdog）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R06-003-cross-api-error-watchdog）
- 核验日期：2026-12-17（本页 R06-003-cross-api-error-watchdog）
- 本页编号：R06-003-cross-api-error-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ RP2040**：本页比较 STM32F4 与 RP2040 在「RTC 看门狗与深睡」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-003-cross-api-error-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-003-cross-api-error-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 分别来自两侧，不能混用外设实例名（本篇 R06-003-cross-api-error-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；RP2040：SWDIO/SWCLK（SWD 调试）；3V3/VSYS/VBUS/GND（电源）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-api-error-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RP2040：WATCHDOG->LOAD（重载值，24-bit 递减）；WATCHDOG->REASON（上次复位原因位）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-003-cross-api-error-watchdog）。
5. **API/命令与工具链对照**：STM32F4：HAL_WWDG_Init()；HAL_WWDG_Refresh()；命令 `cmake --build build --target firmware`；RP2040：watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）；watchdog_reboot()；命令 `picotool info -a build/blink.uf2`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-003-cross-api-error-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTC 看门狗与深睡」维度并列出 STM32F4 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-cross-api-error-watchdog 定位码；调试时优先查明 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-003-cross-api-error-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-003-cross-api-error-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-api-error-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设置）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未设置或调试器不暂停）；看门狗重载值/时钟分频算错导致超时偏离预期；看门狗复位后未读出/清除 REASON 导致误判启动原因；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 RP2040 的 `picotool load -x build/blink.uf2` 留证（本表 R06-003-cross-api-error-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：复位后读出 RCC->CSR 标志并清除，记录复位原因；STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；RP2040：喂狗应由存活的关键任务完成并用心跳/事件查明其他任务状态，而不是无条件中断喂狗；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必复验不冻结场景；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-api-error-watchdog）。
11. **从 STM32F4 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-003-cross-api-error-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-cross-api-error-watchdog；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-003-cross-api-error-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | STM32F4 与 RP2040 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（RTC 看门狗与深睡）。 |
| 时钟/时基错误 | STM32F4：调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | RP2040：看门狗重载值/时钟分频算错导致超时偏离预期 | STM32F4 与 RP2040 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（RTC 看门狗与深睡）。 |
| 栈/异常崩溃 | STM32F4：IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | RP2040：看门狗复位后未读取/清除 REASON 导致误判启动原因 | STM32F4 与 RP2040 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（RTC 看门狗与深睡）。 |
| 看门狗复位 | STM32F4：复位原因未清除导致启动逻辑反复进入错误分支 | RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | STM32F4 与 RP2040 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（RTC 看门狗与深睡）。 |
| 任务/调度错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | STM32F4 与 RP2040 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（RTC 看门狗与深睡）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（RTC 看门狗与深睡） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F4 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: RTC 看门狗与深睡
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-003
// 主题: RTC 看门狗与深睡
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ RP2040 的「RTC 看门狗与深睡」排查清单复核 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-003-cross-api-error-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-api-error-watchdog）。

## 易错点与边界条件

- 调试时看门狗仍复位（PAUSE_DBG0/1 未设置或调试器不暂停）（本表 R06-003-cross-api-error-watchdog 观察项）。
- 看门狗重载值/时钟分频算错导致超时偏离预期（本表 R06-003-cross-api-error-watchdog 观察项）。
- 看门狗复位后未读出/清除 REASON 导致误判启动原因（本篇 R06-003-cross-api-error-watchdog 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTC 看门狗与深睡」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-003-cross-api-error-watchdog）。
- 版本边界：R06-003-cross-api-error-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-api-error-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-api-error-watchdog 迁移前先核对「RTC 看门狗与深睡」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 与 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 的差异（R06-003-cross-api-error-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-api-error-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_WWDG_Init() 改写为 RP2040 的 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问），迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-api-error-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 WWDG 复位（刷新早于窗口或晚于 0x40 下溢） 与 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停），用 `cmake --build build --target firmware` 与 `picotool info -a build/blink.uf2` 留证并定位（R06-003-cross-api-error-watchdog）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-api-error-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F4 ↔ RP2040）：围绕「RTC 看门狗与深睡」在 WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `WATCHDOG->LOAD（重载值，24-bit 递减）` 的读回值（R06-003-cross-api-error-watchdog）。
- 任务 B：以 watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） 作交叉核对，对照 `WATCHDOG->REASON（上次复位原因位）` 与 `外部看门狗芯片（可选，接 RUN/复位脚）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-api-error-watchdog）。
- 任务 C：构造「看门狗复位（喂狗任务被高优先级任务饿死或阻塞）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-api-error-watchdog）。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本篇 R06-003-cross-api-error-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: RTC 看门狗与深睡 | 域: 看门狗与复位安全 | 焦点: WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留看门狗复位前的日志）；外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） / SWDIO/SWCLK（SWD 调试） 的复用、电平、调试口与时钟约束 | R06-003-P451 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 18 ms；超时示例 1768 ms | WATCHDOG->LOAD（重载值，24-bit 递减） / WATCHDOG->TICK（tick 生成与分频）；示例位域 0x2D，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R958 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1432 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T615 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E780 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | STM32F4 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-003-C951 |

- 本页核对顺序：调试串口/USB（保留看门狗复位前的日志） → WATCHDOG->LOAD（重载值，24-bit 递减） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-api-error-watchdog）。
- 本页唯一编号：R06-003-cross-api-error-watchdog-1780；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK（SWD 调试）（本页 R06-003-cross-api-error-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-003-cross-api-error-watchdog-S1-5520 |
| 快照 2（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-cross-api-error-watchdog-S2-0583 |
| 快照 3（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-003-cross-api-error-watchdog-S3-9019 |
| 快照 4（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-003-cross-api-error-watchdog-S4-5325 |
| 快照 5（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-003-cross-api-error-watchdog-S5-0445 |
| 快照 6（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_enable() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool reboot -u` | R06-003-cross-api-error-watchdog-S6-9688 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_update() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-003-cross-api-error-watchdog-S7-4923 |
| 快照 8（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-cross-api-error-watchdog-S8-0847 |
| 快照 9（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_reboot() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `ninja -C build` | R06-003-cross-api-error-watchdog-S9-4749 |
| 快照 10（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_get_reason() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-003-cross-api-error-watchdog-S10-0032 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1731ms PRESC=204 RELOAD=224 RST=0xBE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V721 |
| V2 | `WDT=IWDG-3 TIMEOUT=1764ms PRESC=148 RELOAD=1309 RST=0x44` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V370 |
| V3 | `WDT=IWDG-0 TIMEOUT=2224ms PRESC=233 RELOAD=420 RST=0x11` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V352 |
| V4 | `WDT=IWDG-0 TIMEOUT=2309ms PRESC=52 RELOAD=3847 RST=0x4F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V256 |
| V5 | `WDT=IWDG-1 TIMEOUT=1420ms PRESC=223 RELOAD=853 RST=0x13` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V717 |
| V6 | `WDT=IWDG-0 TIMEOUT=847ms PRESC=93 RELOAD=783 RST=0x47` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V978 |
| V7 | `WDT=IWDG-3 TIMEOUT=2853ms PRESC=199 RELOAD=1044 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V975 |
| V8 | `WDT=IWDG-1 TIMEOUT=1783ms PRESC=136 RELOAD=3291 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V414 |
| V9 | `WDT=IWDG-3 TIMEOUT=2044ms PRESC=167 RELOAD=1470 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V705 |
| V10 | `WDT=IWDG-0 TIMEOUT=2291ms PRESC=14 RELOAD=3458 RST=0xF8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V517 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-003-cross-api-error-watchdog）：适用 STM32F4 ↔ RP2040，主题「RTC 看门狗与深睡」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-api-error-004.md)
- [上一轮同类速查表 R05](./r05-cross-api-error-003.md)
