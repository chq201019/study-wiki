---
title: "跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：看门狗超时与低频时钟公差（STM32F1 ↔ RP2040 · R06-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：看门狗超时与低频时钟公差；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台工具链命令｜STM32F1 ↔ RP2040 API 对照速查表：看门狗超时与低频时钟公差（STM32F1 ↔ RP2040 · R06-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-toolchain-api-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R06-009-cross-toolchain-api-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-009-cross-toolchain-api-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-009-cross-toolchain-api-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-009-cross-toolchain-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与低频时钟公差（本页 R06-009-cross-toolchain-api-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-009-cross-toolchain-api-watchdog）
- 能力口径 B：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-009-cross-toolchain-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R06-009-cross-toolchain-api-watchdog）
- 核验日期：2026-12-17（本页 R06-009-cross-toolchain-api-watchdog）
- 本页编号：R06-009-cross-toolchain-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F1 ↔ RP2040**：本页比较 STM32F1 与 RP2040 在「看门狗超时与低频时钟公差」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-toolchain-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-toolchain-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 watchdog_reboot() 分别来自两侧，不能混用外设实例名（本表 R06-009-cross-toolchain-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）；独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；RP2040：3V3 电源去耦（与 Brownout/欠压复位区分）；外部看门狗芯片（可选，接 RUN/复位脚）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-009-cross-toolchain-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：RCC_APB2ENR；RCC_APB1ENR；RP2040：CLOCKS_CLK_SYS_CTRL；CLOCKS_SLEEP_EN0/1；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-009-cross-toolchain-api-watchdog）。
5. **API/命令与工具链对照**：STM32F1：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；命令 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；RP2040：watchdog_get_reason()；save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口）；命令 `picotool reboot -u`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-009-cross-toolchain-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗超时与低频时钟公差」维度并列出 STM32F1 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，查验卡/快照/示例向量均带 R06-009-cross-toolchain-api-watchdog 定位码；写代码前先锁定 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） 与 watchdog_reboot() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-009-cross-toolchain-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-009-cross-toolchain-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-009-cross-toolchain-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F1：IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 与 RP2040 的 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 留证（本篇 R06-009-cross-toolchain-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；RP2040：复位后获取 WATCHDOG->REASON 并记录；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设置需留公差余量；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-009-cross-toolchain-api-watchdog）。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-009-cross-toolchain-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-009-cross-toolchain-api-watchdog；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-009-cross-toolchain-api-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_WWDG_EarlyWakeupCallback() | RP2040：watchdog_get_reason() | STM32F1 与 RP2040 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 同步/队列 API | STM32F1：__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | RP2040：save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | STM32F1 与 RP2040 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 定时/时钟 API | STM32F1：__HAL_RCC_CLEAR_RESET_FLAGS() | RP2040：watchdog_enable() | STM32F1 与 RP2040 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 中断/看门狗 API | STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | RP2040：调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | STM32F1 与 RP2040 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与低频时钟公差）。 |
| 错误处理/验证 | STM32F1：cmake --build build --target firmware | RP2040：picotool info -a build/blink.uf2 | STM32F1 与 RP2040 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与低频时钟公差）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（看门狗超时与低频时钟公差） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F1 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-009 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗超时与低频时钟公差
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-009
// 主题: 看门狗超时与低频时钟公差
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

围绕 STM32F1 ↔ RP2040 的「看门狗超时与低频时钟公差」，先在实板或仿真中复验 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核），再对照 watchdog_reboot() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-cross-toolchain-api-watchdog）。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-cross-toolchain-api-watchdog）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-009-cross-toolchain-api-watchdog 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-009-cross-toolchain-api-watchdog 观察项）。
- 看门狗复位（喂狗任务被高优先级任务饿死或阻塞）（本篇 R06-009-cross-toolchain-api-watchdog 观察项）。
- 设定边界：PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核） 与 watchdog_reboot() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-009-cross-toolchain-api-watchdog）。
- 版本边界：R06-009-cross-toolchain-api-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-cross-toolchain-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-toolchain-api-watchdog 迁移前先核对「看门狗超时与低频时钟公差」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） 与 watchdog_reboot()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） 与 watchdog_reboot() 的差异（R06-009-cross-toolchain-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-toolchain-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_WWDG_EarlyWakeupCallback() 改写为 RP2040 的 watchdog_get_reason()，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-toolchain-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽），用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 `picotool reboot -u` 留证并定位（R06-009-cross-toolchain-api-watchdog）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-toolchain-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「看门狗超时与低频时钟公差」在 PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 比对） 上搭建最小复验，记录 `ninja -C build` 的输出，并比对 `CLOCKS_CLK_SYS_CTRL` 的读回值（R06-009-cross-toolchain-api-watchdog）。
- 任务 B：以 watchdog_reboot() 作交叉查验，对照 `CLOCKS_SLEEP_EN0/1` 与 `普通 GPIO 喂狗心跳测试点（逻辑分析仪核实任务存活）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-toolchain-api-watchdog）。
- 任务 C：构造「低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-toolchain-api-watchdog）。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-009｜本篇 R06-009-cross-toolchain-api-watchdog｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 看门狗超时与低频时钟公差 | 域: 看门狗与复位安全 | 焦点: PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对）
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK（SWD 调试）；普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL / 3V3 电源去耦（与 Brownout/欠压复位区分） 的复用、电平、调试口与时钟约束 | R06-009-P447 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 11 ms；超时示例 2492 ms | CLOCKS_CLK_SYS_CTRL / WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM）；示例位域 0x2D，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-009-R904 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1689 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T159 |
| 保护/恢复与错误项 | 错误示例：看门狗重载值/时钟分频算错导致超时偏离预期；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E437 |
| 复核命令与证据 | `ninja -C build` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-009-C901 |

- 本页核对顺序：SWDIO/SWCLK（SWD 调试） → CLOCKS_CLK_SYS_CTRL → 看门狗重载值/时钟分频算错导致超时偏离预期 → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-toolchain-api-watchdog）。
- 本页唯一编号：R06-009-cross-toolchain-api-watchdog-6643；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（与 Brownout/欠压复位区分）（本页 R06-009-cross-toolchain-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_reboot() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `ninja -C build` | R06-009-cross-toolchain-api-watchdog-S1-1537 |
| 快照 2（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | watchdog_get_reason() | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool info -a build/blink.uf2` | R06-009-cross-toolchain-api-watchdog-S2-0477 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool load -x build/blink.uf2` | R06-009-cross-toolchain-api-watchdog-S3-6415 |
| 快照 4（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_enable() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `picotool reboot -u` | R06-009-cross-toolchain-api-watchdog-S4-1357 |
| 快照 5（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_update() | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-009-cross-toolchain-api-watchdog-S5-4777 |
| 快照 6（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-009-cross-toolchain-api-watchdog-S6-5142 |
| 快照 7（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_reboot() | panic: ...（assert/内存越界） | `ninja -C build` | R06-009-cross-toolchain-api-watchdog-S7-2712 |
| 快照 8（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_get_reason() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool info -a build/blink.uf2` | R06-009-cross-toolchain-api-watchdog-S8-9819 |
| 快照 9（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool load -x build/blink.uf2` | R06-009-cross-toolchain-api-watchdog-S9-3541 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_enable() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool reboot -u` | R06-009-cross-toolchain-api-watchdog-S10-0623 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2420ms PRESC=79 RELOAD=1309 RST=0x8E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V507 |
| V2 | `WDT=IWDG-0 TIMEOUT=1735ms PRESC=109 RELOAD=3327 RST=0xA8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V491 |
| V3 | `WDT=IWDG-3 TIMEOUT=1309ms PRESC=235 RELOAD=2351 RST=0x0B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V461 |
| V4 | `WDT=IWDG-1 TIMEOUT=1327ms PRESC=167 RELOAD=3294 RST=0x8A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V123 |
| V5 | `WDT=IWDG-3 TIMEOUT=2351ms PRESC=162 RELOAD=3073 RST=0x55` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V255 |
| V6 | `WDT=IWDG-3 TIMEOUT=294ms PRESC=65 RELOAD=647 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V587 |
| V7 | `WDT=IWDG-2 TIMEOUT=1073ms PRESC=35 RELOAD=743 RST=0x43` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V612 |
| V8 | `WDT=IWDG-1 TIMEOUT=647ms PRESC=223 RELOAD=1535 RST=0xFC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V304 |
| V9 | `WDT=IWDG-3 TIMEOUT=2743ms PRESC=223 RELOAD=3613 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V258 |
| V10 | `WDT=IWDG-3 TIMEOUT=535ms PRESC=225 RELOAD=2376 RST=0xC8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-009-V704 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-009-cross-toolchain-api-watchdog）：适用 STM32F1 ↔ RP2040，主题「看门狗超时与低频时钟公差」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-toolchain-api-001.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-api-009.md)
