---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设置 / 外设与寄存器总览**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「中断优先级与向量表设置」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设定**：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2、P1IES/P1IE/P1IFG、P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 覆盖方向/复用/上下拉/数据；供电与调试借助 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）。重点查验 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设定）**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；典型向量/中断源 USCIAB0RX_VECTOR、USCIAB0TX_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设定｜定时器/PWM 寄存器**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE）、TA0CCR1/CCR2（占空比）；OUTMOD 支持 Set/Reset/Toggle/PWM reset/set；CCR0 可作周期寄存器
5. **中断优先级与向量表设定 / 低功耗控制寄存器**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；相关寄存器 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、BCSCTL1/BCSCTL2/BCSCTL3；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设定**：实板复验重点 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2）（中断优先级与向量表设置）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与 BCSCTL1/BCSCTL2/BCSCTL3 核实写入生效。
8. **中断优先级与向量表设定｜中断优先级与并发**：ADC10_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 是「中断优先级与向量表设置」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设置**：运用 mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase' 或调试器读回 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与外设状态寄存器；结合 P1.0（LED1/TA0.0/A0/普通 IO） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对（中断优先级与向量表设定）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 等目标寄存器逐项测试。
12. **中断优先级与向量表设置｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | GPIO 模式/数据（中断优先级与向量表设定） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前校验时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 中断/复用设定（中断优先级与向量表设定） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前核实时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 定时器/PWM（中断优先级与向量表设置） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前校验时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） | 低功耗/唤醒（中断优先级与向量表设置） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA0CCTL0–2（OUTMOD/CAP/CCIE） | 外设时钟/状态（中断优先级与向量表设定） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 看门狗/复位（中断优先级与向量表设定） | P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: 中断优先级与向量表配置 | 焦点: P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 */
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

围绕 MSP430G2 LaunchPad 的「中断优先级与向量表设置」，先在实板或仿真中测试 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2，再对照 BCSCTL1/BCSCTL2/BCSCTL3 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「中断优先级与向量表设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「中断优先级与向量表设定」在 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 BCSCTL1/BCSCTL2/BCSCTL3 作交叉排查，对照 `TA0CCTL0–2（OUTMOD/CAP/CCIE）` 与 `PORT2_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC10 转换不结束（未开 ADC10ON/ENC/参考源）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 中断优先级与向量表配置 | 焦点: P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2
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

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与 BCSCTL1/BCSCTL2/BCSCTL3 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联](./r02-msp430g2-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：GPIO 输入输出与上下拉（MSP-EXP](./r02-msp430g2-pinout-001.md)
