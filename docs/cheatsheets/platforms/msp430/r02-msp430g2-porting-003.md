---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——调试引脚与烧录接口迁移（MSP430F6xx → MSP430G2 LaunchPad）"
description: "MSP430G2 LaunchPad 移植/验证速查表：调试引脚与烧录接口迁移；适用 MSP430F6xx → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430F6xx → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP430G2 LaunchPad——调试引脚与烧录接口迁移（MSP430F6xx → MSP430G2 LaunchPad）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430F6xx → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6xx → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/测试（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台 / 迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（MSP430F6xx → MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 MSP430F6xx（TI MSP430 GCC 14.2）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台**：源 GPIO 模型 P1DIR/P1OUT/P1IN/P1REN/P1SEL；目标 GPIO 模型 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2；源中断：固定优先级 + GIE；目标中断：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台）**：源引脚条件 P8.0–P8.7（GPIO/LCD/SD24 复用），电平 1.8–3.6 V；目标引脚条件 P1.0（LED1/TA0.0/A0/普通 IO），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台｜GPIO 初始化改写**：把源侧 SD24CTL |= SD24REFON | SD24VMIDON; 改写为目标侧 TA0CCR0 = 1000;，并按 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 设置方向/上下拉/复用；目标侧 MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设置方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）
5. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台 / 中断与回调改写**：源运用 TIMER2_A0/A1_VECTOR，目标运用 TIMER0_A1_VECTOR（CCR1/2/TAIFG）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台**：源定时器 LCD 控制器须 ACLK 时钟；目标定时器 Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；将源寄存器 RTCCTL01/RTCCTL23 与目标 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台）**：源低功耗 P1/P2、Timer、RTC、WDT、LCD 可唤醒；目标低功耗 Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建改写**：目标构建命令 mspdebug rf2500 'erase'；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 mspdebug tilib 'erase'）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 的构建与烧录记录。
11. **易错边界与回滚（从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；目标平台基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P1DIR/P1OUT/P1IN/P1REN/P1SEL | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 中断与回调 | TIMER2_A0/A1_VECTOR | TIMER0_A1_VECTOR（CCR1/2/TAIFG） | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 定时器/PWM | RTCCTL01/RTCCTL23 | TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | RTCCTL01 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | mspdebug tilib 'erase' | mspdebug rf2500 'erase' | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP430F6xx → MSP430G2 LaunchPad · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: P1.3（按键 S2/TA0.2/A3/PORT1 中断） */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 P1.3（按键 S2/TA0.2/A3/PORT1 中断），再对照 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 与下方表格完成设置复核。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F6xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F6xx 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P1DIR/P1OUT/P1IN/P1REN/P1SEL / SD24CTL |= SD24REFON | SD24VMIDON; 改为目标侧 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 / TA0CCR0 = 1000;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER2_A0/A1_VECTOR 到 TIMER0_A1_VECTOR（CCR1/2/TAIFG）、RTCCTL01/RTCCTL23 到 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 设置低功耗与唤醒，按 mspdebug rf2500 'erase' 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（MSP430F6xx → MSP430G2 LaunchPad）：围绕「调试引脚与烧录接口迁移」在 P1.3（按键 S2/TA0.2/A3/PORT1 中断） 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 作交叉查验，对照 `TA0CCTL0–2（OUTMOD/CAP/CCIE）` 与 `USCIAB0TX_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6xx → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430F6xx → MSP430G2 LaunchPad
# 主题: 调试引脚与烧录接口迁移 | 焦点: P1.3（按键 S2/TA0.2/A3/PORT1 中断）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 P1.3（按键 S2/TA0.2/A3/PORT1 中断）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-porting-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP](./r02-msp430g2-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP4](./r02-msp430g2-porting-004.md)
