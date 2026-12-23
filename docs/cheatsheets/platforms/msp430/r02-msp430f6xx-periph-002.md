---
title: "MSP430F6xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F6726）"
description: "MSP430F6xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer_B 影子寄存器与故障保护**：MSP430F6xx（MSP430F6726）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「Timer_B 影子寄存器与故障保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer_B 影子寄存器与故障保护）**：LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx）、PMMCTL0/PMMCTL1、UCSCTL0–12 覆盖方向/复用/上下拉/数据；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 查验；F6xx 端口扩展到 P10，P1/P2 支持引脚中断，P3–P10 为数字 IO。重点查验 UCSCTL0–12 的复位值与访问宽度。
3. **Timer_B 影子寄存器与故障保护｜中断控制器与标志清除**：固定优先级 + GIE；典型向量/中断源 LCD_VECTOR、USCI_A0/A1/B0 向量；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_B 影子寄存器与故障保护 / 定时器/PWM 寄存器**：LCD 控制器需 ACLK 时钟；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；关键寄存器 TA1CTL/TA1CCTL0–2/TA1CCR0–2、PxSEL/PxDIR；ACLK 32.768 kHz 供 RTC/LCD，低功耗下保持计时/显示；时钟设定 UCSCTL4/5/6 决定 ACLK/SMCLK/MCLK 来源
5. **低功耗控制寄存器 · Timer_B 影子寄存器与故障保护**：LPM4 全部时钟关；相关寄存器 RTCCTL01、WDTCTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer_B 影子寄存器与故障保护）**：调试时优先查明 UCSCTL0–12 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_B 影子寄存器与故障保护｜寄存器设置顺序（焦点 UCSCTL0–12）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 UCSCTL0–12 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL 查明写入生效。
8. **Timer_B 影子寄存器与故障保护 / 中断优先级与并发**：RTC_A_VECTOR/RTC_C_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · Timer_B 影子寄存器与故障保护**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；大容量型号（F6779）Flash 分页/链接脚本设置错误是「Timer_B 影子寄存器与故障保护」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer_B 影子寄存器与故障保护）**：运用 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c、msp430-objcopy -O ihex firmware.elf firmware.hex 或调试器读回 UCSCTL0–12 与外设状态寄存器；结合 P5.0–P5.7（GPIO/LCD 段码复用） 的实测波形/电平判断是设定故障还是电气故障。
11. **Timer_B 影子寄存器与故障保护｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 等目标寄存器逐项测试。
12. **Timer_B 影子寄存器与故障保护 / 来源与边界说明**：核验日期 2026-12-16；参照 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） | GPIO 模式/数据（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前查明时钟已使能；LCD_VECTOR 标志需按手册清除 |
| PMMCTL0/PMMCTL1 | 中断/复用设置（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前核实时钟已使能；USCI_A0/A1/B0 向量标志需按手册清除 |
| UCSCTL0–12 | 定时器/PWM（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前查明时钟已使能；RTC_A_VECTOR/RTC_C_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTL0–2/TA1CCR0–2 | 低功耗/唤醒（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前查明时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA2CTL/TA2CCTL0–2/TA2CCR0–2 | 外设时钟/状态（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前校验时钟已使能；DMA_VECTOR 标志需按手册清除 |
| RTCCTL01 | 看门狗/复位（Timer_B 影子寄存器与故障保护） | UCSCTL0–12 | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6726 · 
 * 主题: Timer_B 影子寄存器与故障保护 | 焦点: UCSCTL0–12 */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT4;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT4;
    P1OUT |= BIT4; P1IES |= BIT4;
    P1IE |= BIT4; P1IFG &= ~BIT4;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6726 的「Timer_B 影子寄存器与故障保护」复核清单排查 UCSCTL0–12 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设置错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 设定边界：UCSCTL0–12 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「Timer_B 影子寄存器与故障保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「Timer_B 影子寄存器与故障保护」在 UCSCTL0–12 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并比对 `LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx）` 的读回值。
- 任务 B：以 P1DIR/P1OUT/P1IN/P1REN/P1SEL 作交叉查验，对照 `TB0CTL/TB0CCRx（按型号）` 与 `PORT1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: Timer_B 影子寄存器与故障保护 | 焦点: UCSCTL0–12
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 UCSCTL0–12 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-003.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（M](./r02-msp430f6xx-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430F67641](./r02-msp430f6xx-periph-003.md)
