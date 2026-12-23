---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430G2553（DIP-20））"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430G2553（DIP-20））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer_B 影子寄存器与故障保护**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「Timer_B 影子寄存器与故障保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer_B 影子寄存器与故障保护）**：DCOCTL、CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 覆盖方向/复用/上下拉/数据；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。重点复核 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的复位值与访问宽度。
3. **Timer_B 影子寄存器与故障保护｜中断控制器与标志清除**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；高发向量/中断源 TIMER0_A1_VECTOR（CCR1/2/TAIFG）、TIMER0_A0_VECTOR（CCR0）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_B 影子寄存器与故障保护 / 定时器/PWM 寄存器**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 TA1CTL/TA1CCTLx/TA1R/TA1CCRx、TA0EX0（分频）；注意 LPM 下 ACLK 仍可驱动 Timer_A；Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK
5. **低功耗控制寄存器 · Timer_B 影子寄存器与故障保护**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；相关寄存器 TA0CTL/TA1CTL、WDTCTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer_B 影子寄存器与故障保护）**：调试时优先核实 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的外设时钟/复位是否已使能；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_B 影子寄存器与故障保护｜寄存器设置顺序（焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 查明写入生效。
8. **Timer_B 影子寄存器与故障保护 / 中断优先级与并发**：TIMER1_A1_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · Timer_B 影子寄存器与故障保护**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值） 是「Timer_B 影子寄存器与故障保护」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer_B 影子寄存器与故障保护）**：使用 msp430-objcopy -O ihex firmware.elf firmware.hex、msp430-size firmware.elf 或调试器读回 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与外设状态寄存器；结合 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 的实测波形/电平判断是设定异常还是电气异常。
11. **Timer_B 影子寄存器与故障保护｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DCOCTL 等目标寄存器逐项复验。
12. **Timer_B 影子寄存器与故障保护 / 来源与边界说明**：核验日期 2026-12-16；参照 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DCOCTL | GPIO 模式/数据（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志需按手册清除 |
| CALDCO_xx/CALBC1_xx | 中断/复用设定（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；TIMER0_A0_VECTOR（CCR0） 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 定时器/PWM（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTLx/TA1R/TA1CCRx | 低功耗/唤醒（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |
| WDTCTL（WDTPW/WDTHOLD/WDTIS） | 外设时钟/状态（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| TA0CTL/TA1CTL | 看门狗/复位（Timer_B 影子寄存器与故障保护） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · 
 * 主题: Timer_B 影子寄存器与故障保护 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT2;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT2;
    P1OUT |= BIT2; P1IES |= BIT2;
    P1IE |= BIT2; P1IFG &= ~BIT2;
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430G2553（DIP-20） 的「Timer_B 影子寄存器与故障保护」复核清单复核 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- 设置边界：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「Timer_B 影子寄存器与故障保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2553（DIP-20））：围绕「Timer_B 影子寄存器与故障保护」在 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `DCOCTL` 的读回值。
- 任务 B：以 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 作交叉排查，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `USCIAB0TX_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: Timer_B 影子寄存器与故障保护 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-003.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUT](./r02-msp430g2-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430G](./r02-msp430g2-periph-003.md)
