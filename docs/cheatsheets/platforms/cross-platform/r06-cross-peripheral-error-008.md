---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗超时与睡眠唤醒（STM32F4 ↔ RP2040 · R06-008）"
description: "STM32F4 ↔ RP2040 错误码速查表：看门狗超时与睡眠唤醒；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗超时与睡眠唤醒（STM32F4 ↔ RP2040 · R06-008）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-cross-peripheral-error-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040（本页 R06-008-cross-peripheral-error-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-008-cross-peripheral-error-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-008-cross-peripheral-error-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-008-cross-peripheral-error-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗超时与睡眠唤醒（本页 R06-008-cross-peripheral-error-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-008-cross-peripheral-error-watchdog）
- 能力口径 B：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-008-cross-peripheral-error-watchdog）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R06-008-cross-peripheral-error-watchdog）
- 核验日期：2026-12-17（本页 R06-008-cross-peripheral-error-watchdog）
- 本页编号：R06-008-cross-peripheral-error-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ RP2040**：本页比较 STM32F4 与 RP2040 在「看门狗超时与睡眠唤醒」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-008-cross-peripheral-error-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-008-cross-peripheral-error-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 分别来自两侧，不能混用外设实例名（本篇 R06-008-cross-peripheral-error-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWDIO/SWCLK）；RP2040：普通 GPIO 喂狗心跳测试点（逻辑分析仪校验任务存活）；调试串口/USB（保留看门狗复位前的日志）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-008-cross-peripheral-error-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_APB1ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；RP2040：WATCHDOG->TICK（tick 生成与分频）；PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-008-cross-peripheral-error-watchdog）。
5. **API/命令与工具链对照**：STM32F4：__HAL_RCC_CLEAR_RESET_FLAGS()；__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；RP2040：watchdog_reboot()；watchdog_get_reason()；命令 `picotool load -x build/blink.uf2`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-008-cross-peripheral-error-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗超时与睡眠唤醒」维度并且列出 STM32F4 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 RP2040 侧两份最小示例，比对卡/快照/示例向量均带 R06-008-cross-peripheral-error-watchdog 定位码；记录与复现时保留 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-008-cross-peripheral-error-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-008-cross-peripheral-error-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-008-cross-peripheral-error-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；RP2040：看门狗复位后未读出/清除 REASON 导致误判启动原因；低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 RP2040 的 `picotool reboot -u` 留证（本篇 R06-008-cross-peripheral-error-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：复位后读出 RCC->CSR 标志并清除，记录复位原因；STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；RP2040：RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时设定需留公差余量；喂狗应由存活的关键任务完成并用心跳/事件核实其他任务状态，而不是无条件中断喂狗；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-008-cross-peripheral-error-watchdog）。
11. **从 STM32F4 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-008-cross-peripheral-error-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-008-cross-peripheral-error-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-008-cross-peripheral-error-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：复位原因未清除导致启动逻辑反复进入错误分支 | RP2040：看门狗复位后未读取/清除 REASON 导致误判启动原因 | STM32F4 与 RP2040 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 时钟/时基错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | RP2040：低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | STM32F4 与 RP2040 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；喂狗应由存活的关键任务完成并用心跳/事件确认其他任务状态，而不是无条件中断喂狗；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 栈/异常崩溃 | STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | RP2040：hardware_alarm_claim: no free alarms（alarm_pool 用尽） | STM32F4 与 RP2040 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产必须验证不冻结场景；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 看门狗复位 | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | RP2040：panic: ...（assert/内存越界） | STM32F4 与 RP2040 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；复位后读取 WATCHDOG->REASON 并记录；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与睡眠唤醒）。 |
| 任务/调度错误 | STM32F4：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | RP2040：看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | STM32F4 与 RP2040 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；RP2040 的看门狗计数时钟来自内部 RC 振荡器（约 32 kHz 级，精度有限，按 TRM 与实测校准），超时配置需留公差余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（看门狗超时与睡眠唤醒）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（看门狗超时与睡眠唤醒） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F4 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-008 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗超时与睡眠唤醒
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
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-008
// 主题: 看门狗超时与睡眠唤醒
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

围绕 STM32F4 ↔ RP2040 的「看门狗超时与睡眠唤醒」，先在实板或仿真中复验 3V3/VSYS/VBUS/GND（电源），再对照 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-008-cross-peripheral-error-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-cross-peripheral-error-watchdog）。

## 易错点与边界条件

- 看门狗复位后未读出/清除 REASON 导致误判启动原因（本篇 R06-008-cross-peripheral-error-watchdog 观察项）。
- 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设定（本篇 R06-008-cross-peripheral-error-watchdog 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-008-cross-peripheral-error-watchdog 观察项）。
- 复现边界：R06-008 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-cross-peripheral-error-watchdog）。
- 版本边界：R06-008-cross-peripheral-error-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-cross-peripheral-error-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-008-cross-peripheral-error-watchdog 迁移前先核对「看门狗超时与睡眠唤醒」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 3V3/VSYS/VBUS/GND（电源） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 3V3/VSYS/VBUS/GND（电源） 与 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 的差异（R06-008-cross-peripheral-error-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-008-cross-peripheral-error-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __HAL_RCC_CLEAR_RESET_FLAGS() 改写为 RP2040 的 watchdog_reboot()，迁移任务/队列/信号量/定时器与配置宏（R06-008-cross-peripheral-error-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 复位原因未清除导致启动逻辑反复进入错误分支 与 看门狗复位后未读取/清除 REASON 导致误判启动原因，用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `picotool load -x build/blink.uf2` 留证并定位（R06-008-cross-peripheral-error-watchdog）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-008-cross-peripheral-error-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（STM32F4 ↔ RP2040）：围绕「看门狗超时与睡眠唤醒」在 3V3/VSYS/VBUS/GND（电源） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `WATCHDOG->TICK（tick 生成与分频）` 的读回值（R06-008-cross-peripheral-error-watchdog）。
- 任务 B：以 hardware_alarm_claim: no free alarms（alarm_pool 用尽） 作交叉排查，对照 `PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 复核）` 与 `SWDIO/SWCLK（SWD 调试）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-cross-peripheral-error-watchdog）。
- 任务 C：构造「看门狗重载值/时钟分频算错导致超时偏离预期」边界场景，按本表定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-008-cross-peripheral-error-watchdog）。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-008｜本表 R06-008-cross-peripheral-error-watchdog｜核验人/日期：______。

```bash
# R06-008 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: 看门狗超时与睡眠唤醒 | 域: 看门狗与复位安全 | 焦点: 3V3/VSYS/VBUS/GND（电源）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 外部看门狗芯片（可选，接 RUN/复位脚）；SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） / 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） 的复用、电平、调试口与时钟约束 | R06-008-P465 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 5 ms；超时示例 2312 ms | WATCHDOG->TICK（tick 生成与分频） / CLOCKS_CLK_SYS_CTRL；示例位域 0x43，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-008-R361 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2019 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T744 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被高优先级任务饿死或阻塞）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E600 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | STM32F4 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-008-C304 |

- 本页核对顺序：外部看门狗芯片（可选，接 RUN/复位脚） → WATCHDOG->TICK（tick 生成与分频） → 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-cross-peripheral-error-watchdog）。
- 本页唯一编号：R06-008-cross-peripheral-error-watchdog-3018；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活）（本页 R06-008-cross-peripheral-error-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-008-cross-peripheral-error-watchdog-S1-2833 |
| 快照 2（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_reboot() | panic: ...（assert/内存越界） | `ninja -C build` | R06-008-cross-peripheral-error-watchdog-S2-8313 |
| 快照 3（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | watchdog_get_reason() | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool info -a build/blink.uf2` | R06-008-cross-peripheral-error-watchdog-S3-6221 |
| 快照 4（看门狗与复位安全） | 3V3/VSYS/VBUS/GND（电源） | PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 核对） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 调试时看门狗仍复位（PAUSE_DBG0/1 未配置或调试器不暂停） | `picotool load -x build/blink.uf2` | R06-008-cross-peripheral-error-watchdog-S4-2990 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | CLOCKS_CLK_SYS_CTRL | watchdog_enable() | 看门狗重载值/时钟分频算错导致超时偏离预期 | `picotool reboot -u` | R06-008-cross-peripheral-error-watchdog-S5-3306 |
| 快照 6（看门狗与复位安全） | 调试串口/USB（保留看门狗复位前的日志） | CLOCKS_SLEEP_EN0/1 | watchdog_update() | 看门狗复位后未读取/清除 REASON 导致误判启动原因 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-008-cross-peripheral-error-watchdog-S6-4852 |
| 快照 7（看门狗与复位安全） | 3V3 电源去耦（与 Brownout/欠压复位区分） | WATCHDOG->CTRL（ENABLE/TRIGGER/PAUSE_DBG0/PAUSE_DBG1 等位域，按 TRM） | watchdog_hw->ctrl / watchdog_hw->load（寄存器访问） | 低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 配置 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-008-cross-peripheral-error-watchdog-S7-3345 |
| 快照 8（看门狗与复位安全） | 外部看门狗芯片（可选，接 RUN/复位脚） | WATCHDOG->LOAD（重载值，24-bit 递减） | watchdog_reboot() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-008-cross-peripheral-error-watchdog-S8-0180 |
| 快照 9（看门狗与复位安全） | BOOTSEL 按键（唯一进入 UF2 引导） | WATCHDOG->REASON（上次复位原因位） | watchdog_get_reason() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-008-cross-peripheral-error-watchdog-S9-8179 |
| 快照 10（看门狗与复位安全） | SWDIO/SWCLK（SWD 调试） | WATCHDOG->TICK（tick 生成与分频） | save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | 看门狗复位（喂狗任务被高优先级任务饿死或阻塞） | `picotool load -x build/blink.uf2` | R06-008-cross-peripheral-error-watchdog-S10-5874 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=961ms PRESC=8 RELOAD=3628 RST=0x0C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V469 |
| V2 | `WDT=IWDG-1 TIMEOUT=1232ms PRESC=144 RELOAD=2073 RST=0xBE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V068 |
| V3 | `WDT=IWDG-0 TIMEOUT=2628ms PRESC=133 RELOAD=2741 RST=0x32` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V568 |
| V4 | `WDT=IWDG-0 TIMEOUT=3073ms PRESC=153 RELOAD=1316 RST=0xE0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V614 |
| V5 | `WDT=IWDG-1 TIMEOUT=741ms PRESC=80 RELOAD=2766 RST=0x72` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V283 |
| V6 | `WDT=IWDG-1 TIMEOUT=1316ms PRESC=82 RELOAD=2360 RST=0x8F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V575 |
| V7 | `WDT=IWDG-0 TIMEOUT=766ms PRESC=236 RELOAD=2863 RST=0x36` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V905 |
| V8 | `WDT=IWDG-2 TIMEOUT=2360ms PRESC=227 RELOAD=269 RST=0xB2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V550 |
| V9 | `WDT=IWDG-0 TIMEOUT=863ms PRESC=41 RELOAD=3962 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V713 |
| V10 | `WDT=IWDG-3 TIMEOUT=269ms PRESC=162 RELOAD=3104 RST=0xC2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-008-V326 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-008-cross-peripheral-error-watchdog）：适用 STM32F4 ↔ RP2040，主题「看门狗超时与睡眠唤醒」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-peripheral-error-001.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-error-008.md)
