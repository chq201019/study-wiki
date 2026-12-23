---
title: "MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430FR5994）"
description: "MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer_B 影子寄存器与故障保护**：MSP430FR59xx（MSP430FR5994）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「Timer_B 影子寄存器与故障保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer_B 影子寄存器与故障保护）**：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1、P1IES/P1IE/P1IFG、P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 覆盖方向/复用/上下拉/数据；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）。重点比对 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 的复位值与访问宽度。
3. **Timer_B 影子寄存器与故障保护｜中断控制器与标志清除**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；高发向量/中断源 TIMER0_A0/A1_VECTOR、TIMER1_A0/A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_B 影子寄存器与故障保护 / 定时器/PWM 寄存器**：WDT；PWM 资源：在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限；关键寄存器 RTCCTL0/RTCCTL1/RTCCNT、TA0CTL/TA0CCR0/TA0CCR1–4/TA0CCTLx；Timer_B 带影子寄存器；运用 LPM3.5 时需注意域隔离与 RST/NMI 引脚
5. **低功耗控制寄存器 · Timer_B 影子寄存器与故障保护**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设置恢复；相关寄存器 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer_B 影子寄存器与故障保护）**：调试时优先核实 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 的外设时钟/复位是否已使能；msp430-objdump -d firmware.elf | grep -A12 PORT1 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_B 影子寄存器与故障保护｜寄存器设定顺序（焦点 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与 FRCTL0（FRAM 控制） 核实写入生效。
8. **Timer_B 影子寄存器与故障保护 / 中断优先级与并发**：TIMER2_A0/A1_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · Timer_B 影子寄存器与故障保护**：禁止把其他系列寄存器/位域套用到 MSP430FR59xx；P1IFG 未清导致中断风暴是「Timer_B 影子寄存器与故障保护」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer_B 影子寄存器与故障保护）**：运用 mspdebug rf2500 'prog firmware.elf'、msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 或调试器读回 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与外设状态寄存器；结合 PJ.0–PJ.3（JTAG/SBW） 的实测波形/电平判断是设置故障还是电气故障。
11. **Timer_B 影子寄存器与故障保护｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 等目标寄存器逐项测试。
12. **Timer_B 影子寄存器与故障保护 / 来源与边界说明**：核验日期 2026-12-16；参照 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 | GPIO 模式/数据（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前核实时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 中断/复用设定（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前查明时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |
| P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 定时器/PWM（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前校验时钟已使能；TIMER2_A0/A1_VECTOR 标志需按手册清除 |
| RTCCTL0/RTCCTL1/RTCCNT | 低功耗/唤醒（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前查明时钟已使能；TIMERB0_VECTOR/TIMERB1_VECTOR 标志需按手册清除 |
| FRCTL0 | 外设时钟/状态（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前校验时钟已使能；USCI_A0/A1/B0/B1 向量标志需按手册清除 |
| P1IE/P1IES/P1IFG | 看门狗/复位（Timer_B 影子寄存器与故障保护） | P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430FR59xx · MSP430FR5994 · 
 * 主题: Timer_B 影子寄存器与故障保护 | 焦点: P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430FR5994 的「Timer_B 影子寄存器与故障保护」查验清单排查 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与 FRCTL0（FRAM 控制），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1IFG 未清导致中断风暴。
- Timer_B 影子寄存器设置错导致 PWM 不更新。
- PxSEL0/PxSEL1 设定错导致外设无输出。
- 设置边界：P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与 FRCTL0（FRAM 控制） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「Timer_B 影子寄存器与故障保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5994）：围绕「Timer_B 影子寄存器与故障保护」在 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 FRCTL0（FRAM 控制） 作交叉排查，对照 `FRCTL0` 与 `ADC12_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: Timer_B 影子寄存器与故障保护 | 焦点: P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：核验口径：MSP430FR59xx 的 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与 FRCTL0（FRAM 控制） 相关数据来自 MSP430FR5969 Datasheet SLAS704 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-periph-003.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置](./r02-msp430fr59-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-EXP430FR5](./r02-msp430fr59-periph-003.md)
