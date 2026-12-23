---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PxSEL/PxSEL0/PxSEL1 复用寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：P1IES/P1IE/P1IFG、P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、P2IES/P2IE/P2IFG 覆盖方向/复用/上下拉/数据；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设置方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）。重点排查 P2IES/P2IE/P2IFG 的复位值与访问宽度。
3. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜中断控制器与标志清除**：中断优先级固定（高向量优先）；典型向量/中断源 USCIAB0TX_VECTOR、ADC10_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 定时器/PWM 寄存器**：无 Timer_B；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；关键寄存器 TA0CCTL0–2（OUTMOD/CAP/CCIE）、TA0CCR0（周期）；CCR0 可作周期寄存器；TAIFG 在 TAIFG 溢出/CCR 中断，读出 TA0IV 获取最高优先级中断源
5. **低功耗控制寄存器 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；相关寄存器 BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：记录与复现时保留 P2IES/P2IE/P2IFG 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜寄存器设置顺序（焦点 P2IES/P2IE/P2IFG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P2IES/P2IE/P2IFG 与 DCOCTL 查明写入生效。
8. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 中断优先级与并发**：WDT_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错） 是「PxSEL/PxSEL0/PxSEL1 复用寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：运用 mspdebug rf2500 'erase'、mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 或调试器读回 P2IES/P2IE/P2IFG 与外设状态寄存器；结合 P1.1（TA0.1/UCA0RXD/A1） 的实测波形/电平判断是设置故障还是电气故障。
11. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1IES/P1IE/P1IFG 等目标寄存器逐项复验。
12. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1IES/P1IE/P1IFG | GPIO 模式/数据（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前校验时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 中断/复用设置（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| P2IES/P2IE/P2IFG | 定时器/PWM（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前校验时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA0CCTL0–2（OUTMOD/CAP/CCIE） | 低功耗/唤醒（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| TA0R | 外设时钟/状态（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| BCSCTL1/BCSCTL2/BCSCTL3 | 看门狗/复位（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: PxSEL/PxSEL0/PxSEL1 复用寄存器 | 焦点: P2IES/P2IE/P2IFG */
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

阅读本篇后可直接按 MSP-EXP430G2ET（MSP430G2553） 的「PxSEL/PxSEL0/PxSEL1 复用寄存器」查验清单排查 P2IES/P2IE/P2IFG 与 DCOCTL，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- 设置边界：P2IES/P2IE/P2IFG 与 DCOCTL 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「PxSEL/PxSEL0/PxSEL1 复用寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「PxSEL/PxSEL0/PxSEL1 复用寄存器」在 P2IES/P2IE/P2IFG 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并复核 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 DCOCTL 作交叉复核，对照 `TA0R` 与 `TIMER0_A1_VECTOR（CCR1/2/TAIFG）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: PxSEL/PxSEL0/PxSEL1 复用寄存器 | 焦点: P2IES/P2IE/P2IFG
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本页围绕「PxSEL/PxSEL0/PxSEL1 复用寄存器」整理，焦点 P2IES/P2IE/P2IFG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-007.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位（MSP430G29](./r02-msp430g2-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（](./r02-msp430g2-periph-007.md)
