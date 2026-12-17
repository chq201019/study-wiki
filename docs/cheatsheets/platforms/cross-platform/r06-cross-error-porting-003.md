---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——时钟源与硬件定时器对照（R06-003）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：时钟源与硬件定时器对照；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——时钟源与硬件定时器对照（R06-003）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-error-porting-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R06-003-cross-error-porting-clock）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-003-cross-error-porting-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-003-cross-error-porting-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-003-cross-error-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟源与硬件定时器对照（本页 R06-003-cross-error-porting-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-cross-error-porting-clock）
- 能力口径 B：MSP430G2 LaunchPad 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-003-cross-error-porting-clock）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R06-003-cross-error-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-cross-error-porting-clock）
- 本页编号：R06-003-cross-error-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32F1 与 MSP430G2 LaunchPad 在「时钟源与硬件定时器对照」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-cross-error-porting-clock；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-cross-error-porting-clock）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 分别来自源/目标，逐项校验后再动手改写（本表 R06-003-cross-error-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F1：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MSP430G2 LaunchPad：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）；XT2IN/XT2OUT 高频晶振（部分型号）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-cross-error-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC_AHBENR；TIM1_CR1；MSP430G2 LaunchPad：SR（CPUOFF/OSCOFF/SCG0/SCG1）；BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本篇 R06-003-cross-error-porting-clock）。
5. **API/命令/工具链迁移**：STM32F1：HAL_RCC_GetPCLK1Freq()；HAL_RCC_GetPCLK2Freq()；命令 `echo verify`；MSP430G2 LaunchPad：BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS）；msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-cross-error-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；MSP430G2 LaunchPad：晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-003-cross-error-porting-clock 定位码；先按 写代码前先锁定 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 与 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-cross-error-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-cross-error-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430G2 LaunchPad：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-cross-error-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F1：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；MSP430G2 LaunchPad：XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）；LPM3 下定时器用 SMCLK 导致节拍停止；BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-003-cross-error-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-cross-error-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本篇 R06-003-cross-error-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-cross-error-porting-clock；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-cross-error-porting-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | MSP430G2 LaunchPad：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | STM32F1 与 MSP430G2 LaunchPad 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 控制器/寄存器 | STM32F1：TIM1_CR1 | MSP430G2 LaunchPad：BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | STM32F1 与 MSP430G2 LaunchPad 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MSP430G2 LaunchPad 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（时钟源与硬件定时器对照）。 |
| API/命令 | STM32F1：__HAL_RCC_GPIOA_CLK_ENABLE() | MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE) | STM32F1 与 MSP430G2 LaunchPad 的差异：MCO 引脚可用于实测验证；MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量配置时钟（按 SLAU144 与时序）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 错误/日志 | STM32F1：LSI 偏差导致 IWDG 超时与预期不符 | MSP430G2 LaunchPad：DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | STM32F1 与 MSP430G2 LaunchPad 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK）；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 验证/回归 | STM32F1：cmake --build build --target firmware | MSP430G2 LaunchPad：msp430-size firmware.elf | STM32F1 与 MSP430G2 LaunchPad 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（时钟源与硬件定时器对照）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（时钟源与硬件定时器对照） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；通过 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE) | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 时钟源与硬件定时器对照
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-003
// 主题: 时钟源与硬件定时器对照
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430G2 LaunchPad 的「时钟源与硬件定时器对照」，先在实板或仿真中复验 Timer_A/端口中断唤醒（无 RTC 模块），再对照 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-cross-error-porting-clock）。 本页给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-error-porting-clock）。

## 易错点与边界条件

- XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）（本表 R06-003-cross-error-porting-clock 观察项）。
- LPM3 下定时器用 SMCLK 导致节拍停止（本篇 R06-003-cross-error-porting-clock 观察项）。
- BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差（本表 R06-003-cross-error-porting-clock 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟源与硬件定时器对照」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-003-cross-error-porting-clock）。
- 版本边界：R06-003-cross-error-porting-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-cross-error-porting-clock）。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 Timer_A/端口中断唤醒（无 RTC 模块） 与 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 的目标接口差异（R06-003-cross-error-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_AHBENR 改写为目标侧 SR（CPUOFF/OSCOFF/SCG0/SCG1），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-cross-error-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_GetPCLK1Freq() 改写为目标侧 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS），重写任务/队列/信号量/定时器/中断/看门狗与 XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） 的错误恢复（R06-003-cross-error-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-cross-error-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-003-cross-error-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「时钟源与硬件定时器对照」在 Timer_A/端口中断唤醒（无 RTC 模块） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1）` 的读回值（R06-003-cross-error-porting-clock）。
- 任务 B：以 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 作交叉核对，对照 `BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2）` 与 `P1.1（TA0.1/UCA0RXD/A1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-error-porting-clock）。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-error-porting-clock）。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-cross-error-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 时钟源与硬件定时器对照 | 域: 时钟树与定时源 | 焦点: Timer_A/端口中断唤醒（无 RTC 模块）
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XT2IN/XT2OUT 高频晶振（部分型号）；VCC/GND 去耦与 SBW 调试 | SR（CPUOFF/OSCOFF/SCG0/SCG1） / XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 的复用、电平、调试口与时钟约束 | R06-003-P428 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 5 ms；超时示例 2347 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1） / TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）；示例位域 0x52，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-003-R506 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1318 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T580 |
| 保护/恢复与错误项 | 错误示例：时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E614 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-003-C099 |

- 本页核对顺序：XT2IN/XT2OUT 高频晶振（部分型号） → SR（CPUOFF/OSCOFF/SCG0/SCG1） → 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-error-porting-clock）。
- 本页唯一编号：R06-003-cross-error-porting-clock-7005；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）（本页 R06-003-cross-error-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-error-porting-clock-S1-0958 |
| 快照 2（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | BCSCTL1/BCSCTL2/BCSCTL3 | BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-size firmware.elf` | R06-003-cross-error-porting-clock-S2-2388 |
| 快照 3（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-error-porting-clock-S3-6688 |
| 快照 4（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'erase'` | R06-003-cross-error-porting-clock-S4-9916 |
| 快照 5（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-003-cross-error-porting-clock-S5-5320 |
| 快照 6（时钟树与定时源） | P1.0（LED1/TA0.0/A0/普通 IO） | WDTCTL 时钟源（SMCLK/ACLK） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-003-cross-error-porting-clock-S6-1681 |
| 快照 7（时钟树与定时源） | P1.1（TA0.1/UCA0RXD/A1） | Timer_A/端口中断唤醒（无 RTC 模块） | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-003-cross-error-porting-clock-S7-0518 |
| 快照 8（时钟树与定时源） | P1.2（TA0.1/UCA0TXD/A2） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） | BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-size firmware.elf` | R06-003-cross-error-porting-clock-S8-7720 |
| 快照 9（时钟树与定时源） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | BCSCTL1/BCSCTL2/BCSCTL3 | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `mspdebug rf2500 'prog firmware.elf'` | R06-003-cross-error-porting-clock-S9-0435 |
| 快照 10（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(LPM3_bits / GIE) | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `mspdebug rf2500 'erase'` | R06-003-cross-error-porting-clock-S10-3359 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=179MHz APB=62MHz TICK=154Hz PPM=-15 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V292 |
| V2 | `SYSCLK=48MHz APB=66MHz TICK=345Hz PPM=11 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V102 |
| V3 | `SYSCLK=302MHz APB=77MHz TICK=731Hz PPM=-40 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V907 |
| V4 | `SYSCLK=393MHz APB=13MHz TICK=180Hz PPM=28 TRIM=0x5A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V580 |
| V5 | `SYSCLK=179MHz APB=92MHz TICK=988Hz PPM=-2 TRIM=0x83` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V802 |
| V6 | `SYSCLK=128MHz APB=90MHz TICK=918Hz PPM=-29 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V627 |
| V7 | `SYSCLK=436MHz APB=20MHz TICK=591Hz PPM=-11 TRIM=0x73` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V217 |
| V8 | `SYSCLK=166MHz APB=53MHz TICK=869Hz PPM=-11 TRIM=0xA4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V777 |
| V9 | `SYSCLK=139MHz APB=61MHz TICK=509Hz PPM=-2 TRIM=0x5D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V747 |
| V10 | `SYSCLK=317MHz APB=61MHz TICK=598Hz PPM=-15 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V387 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-003-cross-error-porting-clock）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「时钟源与硬件定时器对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-error-porting-004.md)
- [上一轮同类速查表 R05](./r05-cross-error-porting-003.md)
