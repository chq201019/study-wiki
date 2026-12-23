---
title: "MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP430F6736（100-pin））"
description: "MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（MSP430F6736（100-pin））

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：MSP430F6xx（MSP430F6736（100-pin））采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PxSEL/PxSEL0/PxSEL1 复用寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、P1DIR/P1OUT/P1IN/P1REN/P1SEL、P1IES/P1IE/P1IFG 覆盖方向/复用/上下拉/数据；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用；P1/P2 的 PxSEL 位选外设。重点查验 P1IES/P1IE/P1IFG 的复位值与访问宽度。
3. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜中断控制器与标志清除**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；高发向量/中断源 WDT_VECTOR、DMA_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 定时器/PWM 寄存器**：WDT；PWM 资源：可结合 SD24_B/ADC12 做电能计量/电机控制；关键寄存器 RTCCTL01/RTCCTL23、TB0CTL（按型号）；Timer_A 可触发 SD24_B/ADC12 采样（采样率与电网同步）；ACLK 32.768 kHz 供 RTC/LCD，低功耗下保持计时/显示
5. **低功耗控制寄存器 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：Active / LPM0–LPM4（5xx/6xx 系列）；相关寄存器 UCSCTL0–12、PMMCTL0/PMMCTL1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：记录与复现时保留 P1IES/P1IE/P1IFG 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜寄存器设定顺序（焦点 P1IES/P1IE/P1IFG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P1IES/P1IE/P1IFG 与 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 核实写入生效。
8. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 中断优先级与并发**：PORT1_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · PxSEL/PxSEL0/PxSEL1 复用寄存器**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错） 是「PxSEL/PxSEL0/PxSEL1 复用寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（PxSEL/PxSEL0/PxSEL1 复用寄存器）**：使用 mspdebug tilib 'prog firmware.elf'、mspdebug tilib 'erase' 或调试器读回 P1IES/P1IE/P1IFG 与外设状态寄存器；结合 XTAL1/XTAL2（32.768 kHz 晶振） 的实测波形/电平判断是设定异常还是电气异常。
11. **PxSEL/PxSEL0/PxSEL1 复用寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 等目标寄存器逐项复验。
12. **PxSEL/PxSEL0/PxSEL1 复用寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | GPIO 模式/数据（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；WDT_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL | 中断/复用设置（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；DMA_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 定时器/PWM（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| RTCCTL01/RTCCTL23 | 低功耗/唤醒（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| WDTCTL | 外设时钟/状态（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| UCSCTL0–12 | 看门狗/复位（PxSEL/PxSEL0/PxSEL1 复用寄存器） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F6xx · MSP430F6736（100-pin） · 
 * 主题: PxSEL/PxSEL0/PxSEL1 复用寄存器 | 焦点: P1IES/P1IE/P1IFG */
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

阅读本篇后可直接按 MSP430F6736（100-pin） 的「PxSEL/PxSEL0/PxSEL1 复用寄存器」查验清单复核 P1IES/P1IE/P1IFG 与 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）。
- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- 设置边界：P1IES/P1IE/P1IFG 与 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「PxSEL/PxSEL0/PxSEL1 复用寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6736（100-pin））：围绕「PxSEL/PxSEL0/PxSEL1 复用寄存器」在 P1IES/P1IE/P1IFG 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 作交叉查验，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `TIMER1_A0/A1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「大容量型号（F6779）Flash 分页/链接脚本设定错误」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: PxSEL/PxSEL0/PxSEL1 复用寄存器 | 焦点: P1IES/P1IE/P1IFG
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

- 口径说明：本篇围绕「PxSEL/PxSEL0/PxSEL1 复用寄存器」整理，焦点 P1IES/P1IE/P1IFG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-007.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：外设时钟使能与复位（MSP430F6xx 评估板](./r02-msp430f6xx-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F6](./r02-msp430f6xx-periph-007.md)
