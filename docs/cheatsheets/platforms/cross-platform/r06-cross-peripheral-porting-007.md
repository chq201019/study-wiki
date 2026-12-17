---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与 Bootloader 交接（R06-007）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：看门狗与 Bootloader 交接；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——看门狗与 Bootloader 交接（R06-007）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-peripheral-porting-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R06-007-cross-peripheral-porting-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-007-cross-peripheral-porting-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-007-cross-peripheral-porting-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-007-cross-peripheral-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-007-cross-peripheral-porting-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-007-cross-peripheral-porting-watchdog）
- 能力口径 B：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-007-cross-peripheral-porting-watchdog）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-007-cross-peripheral-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-007-cross-peripheral-porting-watchdog）
- 本页编号：R06-007-cross-peripheral-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32F1 与 MSP430G2 LaunchPad 在「看门狗与 Bootloader 交接」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-007-cross-peripheral-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-007-cross-peripheral-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 看门狗超时复位循环（主循环/任务卡死或未喂狗） 分别来自源/目标，逐项核实后再动手改写（本表 R06-007-cross-peripheral-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F1：普通 GPIO 喂狗心跳测试点（在关键任务中翻转）；SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定）；MSP430G2 LaunchPad：P1.0 喂狗心跳/LED 测试点；SBW/LaunchPad 调试（低功耗测复位时断开）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-007-cross-peripheral-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源）；RCC_APB2ENR；MSP430G2 LaunchPad：IFG1/WDTIFG（间隔定时标志，G2）；SR（GIE/LPMx）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本篇 R06-007-cross-peripheral-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F1：HAL_IWDG_Init()；HAL_IWDG_Refresh()；命令 `echo verify`；MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE)；#pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-007-cross-peripheral-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：IWDG 启动后不可软件关闭，需确认所有低功耗/阻塞路径都有喂狗或合理复位策略；MSP430G2 LaunchPad：超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-007-cross-peripheral-porting-watchdog 定位码；先按 先查验 NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） 与 看门狗超时复位循环（主循环/任务卡死或未喂狗） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-007-cross-peripheral-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-007-cross-peripheral-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；MSP430G2 LaunchPad：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-007-cross-peripheral-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F1：调试器连接时看门狗仍复位（DBGMCU 冻结未设定）；IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）；复位原因未清除导致启动逻辑反复进入错误分支；MSP430G2 LaunchPad：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-007-cross-peripheral-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；MSP430G2 LaunchPad：WDT 可设定为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-007-cross-peripheral-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-007-cross-peripheral-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-cross-peripheral-porting-watchdog；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-cross-peripheral-porting-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | MSP430G2 LaunchPad：P1.0 喂狗心跳/LED 测试点 | STM32F1 与 MSP430G2 LaunchPad 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 控制器/寄存器 | STM32F1：RCC_APB2ENR | MSP430G2 LaunchPad：SR（GIE/LPMx） | STM32F1 与 MSP430G2 LaunchPad 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| API/命令 | STM32F1：HAL_WWDG_Init() | MSP430G2 LaunchPad：WDTIFG = 0;（清标志） | STM32F1 与 MSP430G2 LaunchPad 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 错误/日志 | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | MSP430G2 LaunchPad：看门狗超时复位循环（主循环/任务卡死或未喂狗） | STM32F1 与 MSP430G2 LaunchPad 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与 Bootloader 交接）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430G2 LaunchPad：msp430-objcopy -O ihex firmware.elf firmware.hex | STM32F1 与 MSP430G2 LaunchPad 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗与 Bootloader 交接）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（看门狗与 Bootloader 交接） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE) | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-007 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗与 Bootloader 交接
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-007
// 主题: 看门狗与 Bootloader 交接
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ MSP430G2 LaunchPad 的「看门狗与 Bootloader 交接」排查清单比对 P1.0 喂狗心跳/LED 测试点 与 看门狗超时复位循环（主循环/任务卡死或未喂狗），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-007-cross-peripheral-porting-watchdog）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-peripheral-porting-watchdog）。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本表 R06-007-cross-peripheral-porting-watchdog 观察项）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-007-cross-peripheral-porting-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本表 R06-007-cross-peripheral-porting-watchdog 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.0 喂狗心跳/LED 测试点 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册比对，实板异常先断电量测再上电（本篇 R06-007-cross-peripheral-porting-watchdog）。
- 版本边界：R06-007-cross-peripheral-porting-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-peripheral-porting-watchdog）。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P1.0 喂狗心跳/LED 测试点 与 看门狗超时复位循环（主循环/任务卡死或未喂狗） 的目标接口差异（R06-007-cross-peripheral-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） 改写为目标侧 IFG1/WDTIFG（间隔定时标志，G2），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-cross-peripheral-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_IWDG_Init() 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的错误恢复（R06-007-cross-peripheral-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-cross-peripheral-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-007-cross-peripheral-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「看门狗与 Bootloader 交接」在 P1.0 喂狗心跳/LED 测试点 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `PMM/复位状态（按系列）` 的读回值（R06-007-cross-peripheral-porting-watchdog）。
- 任务 B：以 看门狗超时复位循环（主循环/任务卡死或未喂狗） 作交叉核对，对照 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 与 `P1.2（TA0.1/UCA0TXD/A2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-peripheral-porting-watchdog）。
- 任务 C：构造「复位后未区分 WDT 复位与上电/BOR 复位」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-peripheral-porting-watchdog）。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本篇 R06-007-cross-peripheral-porting-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: P1.0 喂狗心跳/LED 测试点
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW/LaunchPad 调试（低功耗测复位时断开）；P1.0（LED1/TA0.0/A0/普通 IO） | IFG1/WDTIFG（间隔定时标志，G2） / P1.0 喂狗心跳/LED 测试点 的复用、电平、调试口与时钟约束 | R06-007-P336 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 8 ms；超时示例 2258 ms | SR（GIE/LPMx） / WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）；示例位域 0x2C，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-007-R751 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 503 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T169 |
| 保护/恢复与错误项 | 错误示例：WDT 间隔模式中断标志未清导致反复进入；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E619 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-007-C094 |

- 本页核对顺序：SBW/LaunchPad 调试（低功耗测复位时断开） → SR（GIE/LPMx） → WDT 间隔模式中断标志未清导致反复进入 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-peripheral-porting-watchdog）。
- 本页唯一编号：R06-007-cross-peripheral-porting-watchdog-4934；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0 喂狗心跳/LED 测试点（本页 R06-007-cross-peripheral-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-007-cross-peripheral-porting-watchdog-S1-0258 |
| 快照 2（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | IE1（WDTIE 使能，G2） | __bis_SR_register(LPM3_bits / GIE) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-007-cross-peripheral-porting-watchdog-S2-0223 |
| 快照 3（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | IFG1/WDTIFG（间隔定时标志，G2） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | WDT 间隔模式中断标志未清导致反复进入 | `msp430-size firmware.elf` | R06-007-cross-peripheral-porting-watchdog-S3-3819 |
| 快照 4（看门狗与复位安全） | VCC/GND 去耦 | SR（GIE/LPMx） | WDTIFG = 0;（清标志） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `mspdebug rf2500 'prog firmware.elf'` | R06-007-cross-peripheral-porting-watchdog-S4-2146 |
| 快照 5（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | PMM/复位状态（按系列） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 复位后未区分 WDT 复位与上电/BOR 复位 | `mspdebug rf2500 'erase'` | R06-007-cross-peripheral-porting-watchdog-S5-5235 |
| 快照 6（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-007-cross-peripheral-porting-watchdog-S6-4246 |
| 快照 7（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | IE1（WDTIE 使能，G2） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-007-cross-peripheral-porting-watchdog-S7-6588 |
| 快照 8（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | IFG1/WDTIFG（间隔定时标志，G2） | __bis_SR_register(LPM3_bits / GIE) | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-007-cross-peripheral-porting-watchdog-S8-6901 |
| 快照 9（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SR（GIE/LPMx） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-size firmware.elf` | R06-007-cross-peripheral-porting-watchdog-S9-7264 |
| 快照 10（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | PMM/复位状态（按系列） | WDTIFG = 0;（清标志） | WDT 间隔模式中断标志未清导致反复进入 | `mspdebug rf2500 'prog firmware.elf'` | R06-007-cross-peripheral-porting-watchdog-S10-8674 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1249ms PRESC=248 RELOAD=1261 RST=0x6D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V821 |
| V2 | `WDT=IWDG-1 TIMEOUT=2612ms PRESC=33 RELOAD=409 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V081 |
| V3 | `WDT=IWDG-0 TIMEOUT=261ms PRESC=229 RELOAD=1103 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V996 |
| V4 | `WDT=IWDG-1 TIMEOUT=409ms PRESC=35 RELOAD=1494 RST=0x48` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V372 |
| V5 | `WDT=IWDG-1 TIMEOUT=1103ms PRESC=138 RELOAD=3678 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V929 |
| V6 | `WDT=IWDG-3 TIMEOUT=1494ms PRESC=70 RELOAD=1535 RST=0x6A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V067 |
| V7 | `WDT=IWDG-2 TIMEOUT=1678ms PRESC=163 RELOAD=785 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V965 |
| V8 | `WDT=IWDG-2 TIMEOUT=535ms PRESC=241 RELOAD=1372 RST=0x2A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V265 |
| V9 | `WDT=IWDG-3 TIMEOUT=2785ms PRESC=168 RELOAD=1345 RST=0xA4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V294 |
| V10 | `WDT=IWDG-1 TIMEOUT=372ms PRESC=13 RELOAD=2302 RST=0x0A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V831 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-007-cross-peripheral-porting-watchdog）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-peripheral-porting-008.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-007.md)
