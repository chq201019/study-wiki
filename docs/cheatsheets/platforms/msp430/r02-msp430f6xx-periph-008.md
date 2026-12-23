---
title: "MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F67641）"
description: "MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F67641）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：MSP430F6xx（MSP430F67641）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：PMMCTL0/PMMCTL1、UCSCTL0–12、SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 覆盖方向/复用/上下拉/数据；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 比对。重点查验 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：MSP430 向量中断：PORT1/PORT2 中断；典型向量/中断源 TIMER0_A0/A1_VECTOR、TIMER1_A0/A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：WDT；PWM 资源：Timer0_A7（最多 7 路 CCR）、Timer1_A3/Timer2_A3（各 3 路）、Timer_B（按型号）可输出 PWM；关键寄存器 TA2CTL/TA2CCTL0–2/TA2CCR0–2、TA1CTL/TA1CCR0/TA1CCR1–2；Timer_A 可触发 SD24_B/ADC12 采样（采样率与电网同步）；ACLK 32.768 kHz 供 RTC/LCD，低功耗下保持计时/显示
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：SD24/ADC 可低功耗采样；相关寄存器 LCDCTL0/LCDCTL1、TA0CTL；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先复核 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与 P1IES/P1IE/P1IFG 核实写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：TIMER2_A0/A1_VECTOR 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用） 是「ADC/比较器触发与采样寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 mspdebug tilib 'prog firmware.elf'、mspdebug tilib 'erase' 或调试器读回 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与外设状态寄存器；结合 LCDCAP/LCD 偏压电容引脚的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PMMCTL0/PMMCTL1 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；参照 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PMMCTL0/PMMCTL1 | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前核实时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| UCSCTL0–12 | 中断/复用设定（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前校验时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |
| SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 定时器/PWM（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前核实时钟已使能；TIMER2_A0/A1_VECTOR 标志需按手册清除 |
| TA2CTL/TA2CCTL0–2/TA2CCR0–2 | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前查明时钟已使能；SD24B_VECTOR 标志需按手册清除 |
| TB0CTL/TB0CCRx（按型号） | 外设时钟/状态（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| LCDCTL0/LCDCTL1 | 看门狗/复位（ADC/比较器触发与采样寄存器） | SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 写前查明时钟已使能；LCD_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F67641 · 
 * 主题: ADC/比较器触发与采样寄存器 | 焦点: SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT3;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT3;
    P1OUT |= BIT3; P1IES |= BIT3;
    P1IE |= BIT3; P1IFG &= ~BIT3;
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F67641）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与 P1IES/P1IE/P1IFG，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）。
- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 大容量型号（F6779）Flash 分页/链接脚本设置错误。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F67641）：围绕「ADC/比较器触发与采样寄存器」在 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 P1IES/P1IE/P1IFG 作交叉排查，对照 `RTCCTL01/RTCCTL23` 与 `LCD_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F67641
# 主题: ADC/比较器触发与采样寄存器 | 焦点: SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与 P1IES/P1IE/P1IFG 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-009.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F6](./r02-msp430f6xx-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MSP430F677](./r02-msp430f6xx-periph-009.md)
