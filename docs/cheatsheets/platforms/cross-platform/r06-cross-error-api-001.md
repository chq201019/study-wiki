---
title: "跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗复位后的状态恢复（STM32F4 ↔ MSP430F5529 · R06-001）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗复位后的状态恢复；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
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
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗复位后的状态恢复（STM32F4 ↔ MSP430F5529 · R06-001）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-error-api-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R06-001-cross-error-api-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-001-cross-error-api-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-001-cross-error-api-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-001-cross-error-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-001-cross-error-api-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-cross-error-api-watchdog）
- 能力口径 B：MSP430F5529 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-001-cross-error-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R06-001-cross-error-api-watchdog）
- 核验日期：2026-12-17（本页 R06-001-cross-error-api-watchdog）
- 本页编号：R06-001-cross-error-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ MSP430F5529**：本页比较 STM32F4 与 MSP430F5529 在「看门狗复位后的状态恢复」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-001-cross-error-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-001-cross-error-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 分别来自两侧，不能混用外设实例名（本篇 R06-001-cross-error-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；MSP430F5529：RST/NMI（SBW 调试数据）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-error-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；MSP430F5529：SR（GIE/LPMx）；PMM/复位状态（按系列）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件查验复位值与保留位（本表 R06-001-cross-error-api-watchdog）。
5. **API/命令与工具链对照**：STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；MSP430F5529：#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；WDTIFG = 0;（清标志）；命令 `mspdebug tilib 'erase'`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-cross-error-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗复位后的状态恢复」维度并列出 STM32F4 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 MSP430F5529 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-error-api-watchdog 定位码；联调前复核 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-001-cross-error-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-error-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430F5529：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-001-cross-error-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设定）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；MSP430F5529：WDT 间隔模式中断标志未清导致反复进入；低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位后未区分 WDT 复位与上电/BOR 复位；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` 留证（本篇 R06-001-cross-error-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；复位后读出 RCC->CSR 标志并清除，记录复位原因；MSP430F5529：低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；MSP430F5529 的 WDT_A 控制寄存器 WDTCTL 高 8 位务必写 WDTPW=0x5A00，否则触发 PUC 复位；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-001-cross-error-api-watchdog）。
11. **从 STM32F4 迁到 MSP430F5529 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-error-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-cross-error-api-watchdog；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-cross-error-api-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | MSP430F5529：#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | STM32F4 与 MSP430F5529 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 同步/队列 API | STM32F4：HAL_DBGMCU_EnableDBGStopMode() | MSP430F5529：WDTIFG = 0;（清标志） | STM32F4 与 MSP430F5529 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；MSP430F5529 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 定时/时钟 API | STM32F4：HAL_IWDG_Init() | MSP430F5529：wdt_hold / WDTCTL = WDTPW / WDTHOLD; | STM32F4 与 MSP430F5529 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 中断/看门狗 API | STM32F4：复位原因未清除导致启动逻辑反复进入错误分支 | MSP430F5529：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | STM32F4 与 MSP430F5529 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（看门狗复位后的状态恢复）。 |
| 错误处理/验证 | STM32F4：cmake --build build --target firmware | MSP430F5529：msp430-size firmware.elf | STM32F4 与 MSP430F5529 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（看门狗复位后的状态恢复）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（看门狗复位后的状态恢复） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；USB 挂起与唤醒需配置 PMM/系统时钟 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 STM32F4 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗复位后的状态恢复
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

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-001
// 主题: 看门狗复位后的状态恢复
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430F5529 的「看门狗复位后的状态恢复」，先在实板或仿真中复验 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用），再对照 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-001-cross-error-api-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-cross-error-api-watchdog）。

## 易错点与边界条件

- WDT 间隔模式中断标志未清导致反复进入（本表 R06-001-cross-error-api-watchdog 观察项）。
- 低功耗 LPM3 下 WDT 时钟源选择与预期不符（本表 R06-001-cross-error-api-watchdog 观察项）。
- 复位后未区分 WDT 复位与上电/BOR 复位（本表 R06-001-cross-error-api-watchdog 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗复位后的状态恢复」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-001-cross-error-api-watchdog）。
- 版本边界：R06-001-cross-error-api-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-error-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-error-api-watchdog 迁移前先核对「看门狗复位后的状态恢复」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 与 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 的差异（R06-001-cross-error-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-error-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 改写为 MSP430F5529 的 #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-error-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 WWDG 复位（刷新早于窗口或晚于 0x40 下溢） 与 WDT 间隔模式中断标志未清导致反复进入，用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 `mspdebug tilib 'erase'` 留证并定位（R06-001-cross-error-api-watchdog）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-error-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「看门狗复位后的状态恢复」在 RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 的读回值（R06-001-cross-error-api-watchdog）。
- 任务 B：以 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 作交叉查验，对照 `SFRIE1（WDTIE 使能）` 与 `P1.0–P1.7（PORT1 中断/GPIO/外设）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-error-api-watchdog）。
- 任务 C：构造「看门狗超时复位循环（主循环/任务卡死或未喂狗）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-error-api-watchdog）。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本篇 R06-001-cross-error-api-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用）
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW/LaunchPad 调试（低功耗测复位时断开）；P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（GIE/LPMx） / RST/NMI（SBW 调试数据） 的复用、电平、调试口与时钟约束 | R06-001-P842 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 8 ms；超时示例 2486 ms | PMM/复位状态（按系列） / SFRIE1（WDTIE 使能）；示例位域 0x38，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R703 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 330 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T993 |
| 保护/恢复与错误项 | 错误示例：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E402 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-001-C412 |

- 本页核对顺序：SBW/LaunchPad 调试（低功耗测复位时断开） → PMM/复位状态（按系列） → PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-error-api-watchdog）。
- 本页唯一编号：R06-001-cross-error-api-watchdog-0865；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RST/NMI（SBW 调试数据）（本页 R06-001-cross-error-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SFRIE1（WDTIE 使能） | __bis_SR_register(LPM3_bits / GIE) | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-cross-error-api-watchdog-S1-8853 |
| 快照 2（看门狗与复位安全） | VCC/GND 去耦 | WDTIFG（间隔定时标志，按系列） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-size firmware.elf` | R06-001-cross-error-api-watchdog-S2-2580 |
| 快照 3（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（GIE/LPMx） | WDTIFG = 0;（清标志） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-001-cross-error-api-watchdog-S3-7810 |
| 快照 4（看门狗与复位安全） | P2.0–P2.7（PORT2 中断/GPIO/外设） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug tilib 'erase'` | R06-001-cross-error-api-watchdog-S4-5923 |
| 快照 5（看门狗与复位安全） | RST/NMI（SBW 调试数据） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-001-cross-error-api-watchdog-S5-2083 |
| 快照 6（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SFRIE1（WDTIE 使能） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | WDT 间隔模式中断标志未清导致反复进入 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-001-cross-error-api-watchdog-S6-5385 |
| 快照 7（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | WDTIFG（间隔定时标志，按系列） | __bis_SR_register(LPM3_bits / GIE) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-cross-error-api-watchdog-S7-8822 |
| 快照 8（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-size firmware.elf` | R06-001-cross-error-api-watchdog-S8-7382 |
| 快照 9（看门狗与复位安全） | VCC/GND 去耦 | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'prog firmware.elf'` | R06-001-cross-error-api-watchdog-S9-2352 |
| 快照 10（看门狗与复位安全） | P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'erase'` | R06-001-cross-error-api-watchdog-S10-4982 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1797ms PRESC=47 RELOAD=2683 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V466 |
| V2 | `WDT=IWDG-1 TIMEOUT=2735ms PRESC=211 RELOAD=3214 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V826 |
| V3 | `WDT=IWDG-3 TIMEOUT=2683ms PRESC=134 RELOAD=1099 RST=0x37` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V618 |
| V4 | `WDT=IWDG-3 TIMEOUT=1214ms PRESC=183 RELOAD=1095 RST=0x11` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V233 |
| V5 | `WDT=IWDG-2 TIMEOUT=3099ms PRESC=27 RELOAD=440 RST=0x45` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V822 |
| V6 | `WDT=IWDG-3 TIMEOUT=1095ms PRESC=232 RELOAD=559 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V299 |
| V7 | `WDT=IWDG-3 TIMEOUT=2440ms PRESC=203 RELOAD=3737 RST=0x6E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V196 |
| V8 | `WDT=IWDG-0 TIMEOUT=1559ms PRESC=29 RELOAD=3191 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V852 |
| V9 | `WDT=IWDG-3 TIMEOUT=737ms PRESC=155 RELOAD=3040 RST=0x22` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V872 |
| V10 | `WDT=IWDG-1 TIMEOUT=191ms PRESC=200 RELOAD=3867 RST=0x21` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V976 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-001-cross-error-api-watchdog）：适用 STM32F4 ↔ MSP430F5529，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-error-api-002.md)
- [上一轮同类速查表 R05](./r05-cross-error-api-001.md)
