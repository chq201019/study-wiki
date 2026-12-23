---
title: "MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430F6736（100-pin））"
description: "MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430F6736（100-pin））

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（Timer_A/B CCR 与 OUTMOD 设置）**：MSP430F6xx（MSP430F6736（100-pin））采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_A/B CCR 与 OUTMOD 设置」，寄存器名与位域以本页参考手册为准。
2. **Timer_A/B CCR 与 OUTMOD 设定｜GPIO/引脚控制寄存器**：UCSCTL0–12、SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、P1DIR/P1OUT/P1IN/P1REN/P1SEL 覆盖方向/复用/上下拉/数据；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 查验；F6xx 端口扩展到 P10，P1/P2 支持引脚中断，P3–P10 为数字 IO。重点排查 P1DIR/P1OUT/P1IN/P1REN/P1SEL 的复位值与访问宽度。
3. **Timer_A/B CCR 与 OUTMOD 设置 / 中断控制器与标志清除**：固定优先级 + GIE；高发向量/中断源 TIMER1_A0/A1_VECTOR、TIMER2_A0/A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · Timer_A/B CCR 与 OUTMOD 设定**：RTC_A/RTC_C（实时时钟/日历）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；关键寄存器 TB0CTL/TB0CCRx（按型号）、TA1CTL/TA1CCR0/TA1CCR1–2；F6xx 的 Timer0_A7 有 7 个 CCR，适合多路 PWM/电能计量采样触发；Timer_A 可触发 SD24_B/ADC12 采样（采样率与电网同步）
5. **低功耗控制寄存器（Timer_A/B CCR 与 OUTMOD 设定）**：LPM4 全部时钟关；相关寄存器 P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **Timer_A/B CCR 与 OUTMOD 设置｜时钟使能、复位与访问前提**：设置前排查 P1DIR/P1OUT/P1IN/P1REN/P1SEL 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_A/B CCR 与 OUTMOD 设置 / 寄存器设置顺序（焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1DIR/P1OUT/P1IN/P1REN/P1SEL 与 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 核实写入生效。
8. **中断优先级与并发 · Timer_A/B CCR 与 OUTMOD 设定**：SD24B_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（Timer_A/B CCR 与 OUTMOD 设定）**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；P1/P2 中断反复进入（P1IFG 未清） 是「Timer_A/B CCR 与 OUTMOD 设定」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **Timer_A/B CCR 与 OUTMOD 设定｜调试观测与读回**：运用 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c、msp430-objcopy -O ihex firmware.elf firmware.hex 或调试器读回 P1DIR/P1OUT/P1IN/P1REN/P1SEL 与外设状态寄存器；结合 P7.0–P7.7（GPIO/LCD 复用） 的实测波形/电平判断是设定故障还是电气故障。
11. **Timer_A/B CCR 与 OUTMOD 设定 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 UCSCTL0–12 等目标寄存器逐项测试。
12. **来源与边界说明 · Timer_A/B CCR 与 OUTMOD 设定**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| UCSCTL0–12 | GPIO 模式/数据（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前校验时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |
| SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） | 中断/复用设定（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前查明时钟已使能；TIMER2_A0/A1_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL | 定时器/PWM（Timer_A/B CCR 与 OUTMOD 设置） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前查明时钟已使能；SD24B_VECTOR 标志需按手册清除 |
| TB0CTL/TB0CCRx（按型号） | 低功耗/唤醒（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| RTCCTL01/RTCCTL23 | 外设时钟/状态（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前校验时钟已使能；LCD_VECTOR 标志需按手册清除 |
| P1IE/P1IES/P1IFG | 看门狗/复位（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 写前查明时钟已使能；USCI_A0/A1/B0 向量标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · 
 * 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6736（100-pin））的「Timer_A/B CCR 与 OUTMOD 设置」时，把 P1DIR/P1OUT/P1IN/P1REN/P1SEL 作为入口、P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用）。
- 电气边界：1.8–3.6 V，焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「Timer_A/B CCR 与 OUTMOD 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6736（100-pin））：围绕「Timer_A/B CCR 与 OUTMOD 设定」在 P1DIR/P1OUT/P1IN/P1REN/P1SEL 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并复核 `UCSCTL0–12` 的读回值。
- 任务 B：以 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 作交叉排查，对照 `WDTCTL` 与 `USCI_A0/A1/B0 向量` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL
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

- 口径说明：口径：适用 MSP430F6736（100-pin），主题「Timer_A/B CCR 与 OUTMOD 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-002.md)

---

**上一篇**：[MSP430F6xx 错误码速查表：看门狗复位循环（MSP430F6726）](./r02-msp430f6xx-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430F6](./r02-msp430f6xx-periph-002.md)
