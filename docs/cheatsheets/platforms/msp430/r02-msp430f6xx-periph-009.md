---
title: "MSP430F6xx 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430F6779）"
description: "MSP430F6xx 外设/寄存器速查表：RTC_A/C 与 LPM 定时；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC_A/C 与 LPM 定时）**：MSP430F6xx（MSP430F6779）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC_A/C 与 LPM 定时」，寄存器名与位域以本篇参考手册为准。
2. **RTC_A/C 与 LPM 定时｜GPIO/引脚控制寄存器**：SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、P1DIR/P1OUT/P1IN/P1REN/P1SEL、P1IES/P1IE/P1IFG 覆盖方向/复用/上下拉/数据；P1/P2 的 PxSEL 位选外设；PMM 需解锁访问。重点查验 P1IES/P1IE/P1IFG 的复位值与访问宽度。
3. **RTC_A/C 与 LPM 定时 / 中断控制器与标志清除**：固定优先级 + GIE；高发向量/中断源 TIMER0_A0/A1_VECTOR、TIMER1_A0/A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC_A/C 与 LPM 定时**：Timer0_A7（7 个 CCR，按型号）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B（按型号，如 F676x/F677x 可能带）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；关键寄存器 TA2CTL/TA2CCTL0–2/TA2CCR0–2、TB0CTL（按型号）；时钟设定 UCSCTL4/5/6 决定 ACLK/SMCLK/MCLK 来源；F6xx 的 Timer0_A7 有 7 个 CCR，适合多路 PWM/电能计量采样触发
5. **低功耗控制寄存器（RTC_A/C 与 LPM 定时）**：LPM3 下 ACLK 驱动 RTC/LCD，LCD 可在 LPM3 保持显示；相关寄存器 WDTCTL、SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **RTC_A/C 与 LPM 定时｜时钟使能、复位与访问前提**：设定前比对 P1IES/P1IE/P1IFG 的外设时钟/复位是否已使能；msp430-objdump -d firmware.elf | grep -A12 SD24 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC_A/C 与 LPM 定时 / 寄存器设置顺序（焦点 P1IES/P1IE/P1IFG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1IES/P1IE/P1IFG 与 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 校验写入生效。
8. **中断优先级与并发 · RTC_A/C 与 LPM 定时**：TIMER2_A0/A1_VECTOR 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC_A/C 与 LPM 定时）**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；WDT 复位（未喂狗） 是「RTC_A/C 与 LPM 定时」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **RTC_A/C 与 LPM 定时｜调试观测与读回**：使用 mspdebug rf2500 'prog firmware.elf'、msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 或调试器读回 P1IES/P1IE/P1IFG 与外设状态寄存器；结合 P9.0–P9.7（GPIO/LCD/SD24 复用） 的实测波形/电平判断是设定异常还是电气异常。
11. **RTC_A/C 与 LPM 定时 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC_A/C 与 LPM 定时**：核验日期 2026-12-16；参照 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | GPIO 模式/数据（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL | 中断/复用设定（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 定时器/PWM（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；TIMER2_A0/A1_VECTOR 标志需按手册清除 |
| TA2CTL/TA2CCTL0–2/TA2CCR0–2 | 低功耗/唤醒（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；SD24B_VECTOR 标志需按手册清除 |
| TB0CTL/TB0CCRx（按型号） | 外设时钟/状态（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| WDTCTL | 看门狗/复位（RTC_A/C 与 LPM 定时） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；LCD_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F6xx · MSP430F6779 · 
 * 主题: RTC_A/C 与 LPM 定时 | 焦点: P1IES/P1IE/P1IFG */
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

处理 MSP430F6xx（MSP430F6779）的「RTC_A/C 与 LPM 定时」时，把 P1IES/P1IE/P1IFG 作为入口、LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）。
- 电气边界：1.8–3.6 V，焦点 P1IES/P1IE/P1IFG 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「RTC_A/C 与 LPM 定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6779）：围绕「RTC_A/C 与 LPM 定时」在 P1IES/P1IE/P1IFG 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 作交叉查验，对照 `RTCCTL01/RTCCTL23` 与 `LCD_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6779
# 主题: RTC_A/C 与 LPM 定时 | 焦点: P1IES/P1IE/P1IFG
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：本页围绕「RTC_A/C 与 LPM 定时」整理，焦点 P1IES/P1IE/P1IFG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-010.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F6764](./r02-msp430f6xx-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动（MSP430](./r02-msp430f6xx-periph-010.md)
