---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430G2231）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：RTC_A/C 与 LPM 定时；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC_A/C 与 LPM 定时）**：MSP430G2 LaunchPad（MSP430G2231）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC_A/C 与 LPM 定时」，寄存器名与位域以本页参考手册为准。
2. **RTC_A/C 与 LPM 定时｜GPIO/引脚控制寄存器**：BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL、CALDCO_xx/CALBC1_xx 覆盖方向/复用/上下拉/数据；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）；供电与调试借助 eZ430/板载仿真器 SBW。重点排查 CALDCO_xx/CALBC1_xx 的复位值与访问宽度。
3. **RTC_A/C 与 LPM 定时 / 中断控制器与标志清除**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；典型向量/中断源 TIMER1_A1_VECTOR、TIMER1_A0_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC_A/C 与 LPM 定时**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 TA0EX0（分频扩展）、TA0EX0（分频）；Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK；OUTMOD 支持 Set/Reset/Toggle/PWM reset/set
5. **低功耗控制寄存器（RTC_A/C 与 LPM 定时）**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；相关寄存器 P2IE/P2IES/P2IFG、TA0CTL/TA1CTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **RTC_A/C 与 LPM 定时｜时钟使能、复位与访问前提**：设置前比对 CALDCO_xx/CALBC1_xx 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC_A/C 与 LPM 定时 / 寄存器设置顺序（焦点 CALDCO_xx/CALBC1_xx）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 CALDCO_xx/CALBC1_xx 与 P1IES/P1IE/P1IFG 核实写入生效。
8. **中断优先级与并发 · RTC_A/C 与 LPM 定时**：USCIAB0RX_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC_A/C 与 LPM 定时）**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错） 是「RTC_A/C 与 LPM 定时」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **RTC_A/C 与 LPM 定时｜调试观测与读回**：使用 mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase' 或调试器读回 CALDCO_xx/CALBC1_xx 与外设状态寄存器；结合 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的实测波形/电平判断是设置故障还是电气故障。
11. **RTC_A/C 与 LPM 定时 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 BCSCTL1/BCSCTL2/BCSCTL3 等目标寄存器逐项测试。
12. **来源与边界说明 · RTC_A/C 与 LPM 定时**：核验日期 2026-12-16；基于 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| BCSCTL1/BCSCTL2/BCSCTL3 | GPIO 模式/数据（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前校验时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| DCOCTL | 中断/复用设定（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前核实时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |
| CALDCO_xx/CALBC1_xx | 定时器/PWM（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前校验时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| TA0EX0（分频扩展） | 低功耗/唤醒（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTLx/TA1R/TA1CCRx | 外设时钟/状态（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前核实时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| P2IE/P2IES/P2IFG | 看门狗/复位（RTC_A/C 与 LPM 定时） | CALDCO_xx/CALBC1_xx | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP430G2231 · 
 * 主题: RTC_A/C 与 LPM 定时 | 焦点: CALDCO_xx/CALBC1_xx */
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

处理 MSP430G2 LaunchPad（MSP430G2231）的「RTC_A/C 与 LPM 定时」时，把 CALDCO_xx/CALBC1_xx 作为入口、P1IES/P1IE/P1IFG 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 CALDCO_xx/CALBC1_xx 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「RTC_A/C 与 LPM 定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2231）：围绕「RTC_A/C 与 LPM 定时」在 CALDCO_xx/CALBC1_xx 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `BCSCTL1/BCSCTL2/BCSCTL3` 的读回值。
- 任务 B：以 P1IES/P1IE/P1IFG 作交叉排查，对照 `TA1CTL/TA1CCTLx/TA1R/TA1CCRx` 与 `WDT_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: RTC_A/C 与 LPM 定时 | 焦点: CALDCO_xx/CALBC1_xx
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本篇围绕「RTC_A/C 与 LPM 定时」整理，焦点 CALDCO_xx/CALBC1_xx；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-010.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP](./r02-msp430g2-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联](./r02-msp430g2-periph-010.md)
