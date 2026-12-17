---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——外部晶振与内部 RC 时钟切换（MSP430F6xx → MSP430G2 LaunchPad · R06-002）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——外部晶振与内部 RC 时钟切换；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx → MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——外部晶振与内部 RC 时钟切换（MSP430F6xx → MSP430G2 LaunchPad · R06-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430g2-porting-clock

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R06-002-msp430g2-porting-clock）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-002-msp430g2-porting-clock）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-002-msp430g2-porting-clock）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-002-msp430g2-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-002-msp430g2-porting-clock）
- 源平台口径：MSP430F6xx 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-002-msp430g2-porting-clock）
- 目标平台口径：MSP430G2 LaunchPad 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-002-msp430g2-porting-clock）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R06-002-msp430g2-porting-clock）
- 核验日期：2026-12-17（本页 R06-002-msp430g2-porting-clock）
- 本页编号：R06-002-msp430g2-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 MSP430F6xx 与 MSP430G2 LaunchPad 在「外部晶振与内部 RC 时钟切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-msp430g2-porting-clock；源 SDK/RTOS 基线 TI MSP430 GCC 14.2，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 MSP430F673x/F672x Datasheet SLAS731，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-msp430g2-porting-clock）。
2. **源/目标能力口径总览**：MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 WDTCTL 时钟源（SMCLK/ACLK） 与 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-msp430g2-porting-clock）。
3. **引脚/调试/电平/供电对照**：MSP430F6xx：VCC/GND 去耦与 SBW 调试；P1.0–P1.7（PORT1 中断/GPIO）；MSP430G2 LaunchPad：VCC/GND 去耦与 SBW 调试；P1.0（LED1/TA0.0/A0/普通 IO）；MSP430F6xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-msp430g2-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：MSP430F6xx：UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL）；TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）；MSP430G2 LaunchPad：BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2）；TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本篇 R06-002-msp430g2-porting-clock）。
5. **API/命令/工具链迁移**：MSP430F6xx：UCSCTL0_H = UCSCTL1_H 写保护（按系列）；UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;；命令 `echo verify`；MSP430G2 LaunchPad：BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS）；BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-msp430g2-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：MSP430F6xx：MSP430F6xx 用 UCSCTL0–UCSCTL12 与 FLL 设定 MCLK/SMCLK（写操作需按用户指南解锁）；MSP430G2 LaunchPad：MSP430G2 用 BCSCTL1/BCSCTL2/BCSCTL3 与 DCOCTL 及校准常量设定时钟（按 SLAU144 与时序）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-msp430g2-porting-clock 定位码；先按 实板复验重点 WDTCTL 时钟源（SMCLK/ACLK） 与 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-msp430g2-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：MSP430F6xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断，Timer0_A7、Timer1_A3、Timer2_A…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；看门狗与复位安全（看门狗）：MSP430F6xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-msp430g2-porting-clock）。
8. **模块接线与电源/保护迁移**：MSP430F6xx：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；MSP430G2 LaunchPad：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-msp430g2-porting-clock）。
9. **错误码/日志定位与失败回退**：MSP430F6xx：LPM3 下定时器用 SMCLK 导致节拍停止；UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）；DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；MSP430G2 LaunchPad：LPM3 下定时器用 SMCLK 导致节拍停止；BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差；DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-002-msp430g2-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：MSP430F6xx：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；MSP430G2 LaunchPad：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-002-msp430g2-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 MSP430F6xx 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-002-msp430g2-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-msp430g2-porting-clock；源侧 MSP430F6xx 依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，目标侧 MSP430G2 LaunchPad 依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-msp430g2-porting-clock）。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F6xx：VCC/GND 去耦与 SBW 调试 | MSP430G2 LaunchPad：VCC/GND 去耦与 SBW 调试 | 按「外部晶振与内部 RC 时钟切换」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | MSP430F6xx：UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | MSP430G2 LaunchPad：BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | 按「外部晶振与内部 RC 时钟切换」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | MSP430F6xx：UCSCTL0_H = UCSCTL1_H 写保护（按系列） | MSP430G2 LaunchPad：BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | 按「外部晶振与内部 RC 时钟切换」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | MSP430F6xx：LPM3 下定时器用 SMCLK 导致节拍停止 | MSP430G2 LaunchPad：LPM3 下定时器用 SMCLK 导致节拍停止 | 按「外部晶振与内部 RC 时钟切换」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | 按「外部晶振与内部 RC 时钟切换」逐项改写并回归；先对照 MSP430F6xx 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6736（100-pin） · R06-002
// 主题: 外部晶振与内部 RC 时钟切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2452 · R06-002
// 主题: 外部晶振与内部 RC 时钟切换
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

阅读本表后可按 MSP430G2452 的「外部晶振与内部 RC 时钟切换」查验清单查验 WDTCTL 时钟源（SMCLK/ACLK） 与 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-002-msp430g2-porting-clock）。 本页给出从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-msp430g2-porting-clock）。

## 易错点与边界条件

- LPM3 下定时器用 SMCLK 导致节拍停止（本表 R06-002-msp430g2-porting-clock 观察项）。
- BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差（本篇 R06-002-msp430g2-porting-clock 观察项）。
- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本表 R06-002-msp430g2-porting-clock 观察项）。
- 复现边界：R06-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-002-msp430g2-porting-clock）。
- 版本边界：R06-002-msp430g2-porting-clock 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-msp430g2-porting-clock）。

## 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F6xx 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WDTCTL 时钟源（SMCLK/ACLK） 与 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） 的目标接口差异（R06-002-msp430g2-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） 改写为目标侧 BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-msp430g2-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 UCSCTL0_H = UCSCTL1_H 写保护（按系列） 改写为目标侧 BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS），重写任务/队列/信号量/定时器/中断/看门狗与 LPM3 下定时器用 SMCLK 导致节拍停止 的错误恢复（R06-002-msp430g2-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-msp430g2-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-002-msp430g2-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（MSP430G2452）：围绕「外部晶振与内部 RC 时钟切换」在 WDTCTL 时钟源（SMCLK/ACLK） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2）` 的读回值（R06-002-msp430g2-porting-clock）。
- 任务 B：以 BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） 作交叉查验，对照 `TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）` 与 `XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430g2-porting-clock）。
- 任务 C：构造「XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430g2-porting-clock）。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：时钟树与定时源（交叉五类）｜R06-002｜本篇 R06-002-msp430g2-porting-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: WDTCTL 时钟源（SMCLK/ACLK）
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0（LED1/TA0.0/A0/普通 IO）；P1.2（TA0.1/UCA0TXD/A2） | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） / VCC/GND 去耦与 SBW 调试 的复用、电平、调试口与时钟约束 | R06-002-P127 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 18 ms；超时示例 331 ms | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） / WDTCTL 时钟源（SMCLK/ACLK）；示例位域 0x29，按 MSP430F673x/F672x Datasheet SLAS731 读回 | R06-002-R103 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2886 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T055 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E300 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430F6xx → MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-002-C311 |

- 本页核对顺序：P1.0（LED1/TA0.0/A0/普通 IO） → BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） → mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430g2-porting-clock）。
- 本页唯一编号：R06-002-msp430g2-porting-clock-5218；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦与 SBW 调试（本页 R06-002-msp430g2-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | BCSCTL1/BCSCTL2/BCSCTL3 | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430g2-porting-clock-S1-7549 |
| 快照 2（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | SR（CPUOFF/OSCOFF/SCG0/SCG1） | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430g2-porting-clock-S2-2904 |
| 快照 3（时钟树与定时源） | P1.0（LED1/TA0.0/A0/普通 IO） | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-002-msp430g2-porting-clock-S3-8609 |
| 快照 4（时钟树与定时源） | P1.1（TA0.1/UCA0RXD/A1） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430g2-porting-clock-S4-7255 |
| 快照 5（时钟树与定时源） | P1.2（TA0.1/UCA0TXD/A2） | WDTCTL 时钟源（SMCLK/ACLK） | __bis_SR_register(LPM3_bits / GIE) | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug rf2500 'erase'` | R06-002-msp430g2-porting-clock-S5-9512 |
| 快照 6（时钟树与定时源） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | Timer_A/端口中断唤醒（无 RTC 模块） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-002-msp430g2-porting-clock-S6-8351 |
| 快照 7（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | BCSCTL/DCOCTL 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-002-msp430g2-porting-clock-S7-9004 |
| 快照 8（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | BCSCTL1/BCSCTL2/BCSCTL3 | BCSCTL1 = CALBC1_1MHZ; DCOCTL = CALDCO_1MHZ;（G2 校准常量，按 DS） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430g2-porting-clock-S8-2573 |
| 快照 9（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | BCSCTL2 /= SELM_2 / SELS;（DCO 作为 MCLK/SMCLK 源，按 DS） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-size firmware.elf` | R06-002-msp430g2-porting-clock-S9-9460 |
| 快照 10（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL（G2） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `mspdebug rf2500 'prog firmware.elf'` | R06-002-msp430g2-porting-clock-S10-2315 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=330MHz APB=48MHz TICK=833Hz PPM=35 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V994 |
| V2 | `SYSCLK=374MHz APB=25MHz TICK=195Hz PPM=27 TRIM=0x2A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V937 |
| V3 | `SYSCLK=281MHz APB=17MHz TICK=387Hz PPM=15 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V849 |
| V4 | `SYSCLK=443MHz APB=29MHz TICK=695Hz PPM=-22 TRIM=0xBC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V497 |
| V5 | `SYSCLK=435MHz APB=67MHz TICK=598Hz PPM=29 TRIM=0xD9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V224 |
| V6 | `SYSCLK=343MHz APB=60MHz TICK=249Hz PPM=-9 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V359 |
| V7 | `SYSCLK=146MHz APB=71MHz TICK=491Hz PPM=-4 TRIM=0x14` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V144 |
| V8 | `SYSCLK=197MHz APB=43MHz TICK=216Hz PPM=38 TRIM=0x62` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V520 |
| V9 | `SYSCLK=239MHz APB=38MHz TICK=878Hz PPM=18 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V425 |
| V10 | `SYSCLK=164MHz APB=70MHz TICK=938Hz PPM=25 TRIM=0x83` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V582 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-002-msp430g2-porting-clock）：适用 MSP430G2452，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430g2-porting-003.md)
- [上一轮同类速查表 R05](./r05-msp430g2-porting-002.md)
