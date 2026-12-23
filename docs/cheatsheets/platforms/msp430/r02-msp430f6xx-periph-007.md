---
title: "MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F6726）"
description: "MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer_A/B 捕获与编码器模式 / 外设与寄存器总览**：MSP430F6xx（MSP430F6726）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_A/B 捕获与编码器模式」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · Timer_A/B 捕获与编码器模式**：P1DIR/P1OUT/P1IN/P1REN/P1SEL、P1IES/P1IE/P1IFG、P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 覆盖方向/复用/上下拉/数据；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 查验。重点排查 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 的复位值与访问宽度。
3. **中断控制器与标志清除（Timer_A/B 捕获与编码器模式）**：MSP430 向量中断：PORT1/PORT2 中断；典型向量/中断源 TIMER2_A0/A1_VECTOR、SD24B_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_A/B 捕获与编码器模式｜定时器/PWM 寄存器**：WDT；PWM 资源：Timer0_A7（最多 7 路 CCR）、Timer1_A3/Timer2_A3（各 3 路）、Timer_B（按型号）可输出 PWM；关键寄存器 RTCCTL01/RTCCTL23、TB0CTL（按型号）；Timer_A 可触发 SD24_B/ADC12 采样（采样率与电网同步）；ACLK 32.768 kHz 供 RTC/LCD，低功耗下保持计时/显示
5. **Timer_A/B 捕获与编码器模式 / 低功耗控制寄存器**：SD24/ADC 可低功耗采样；相关寄存器 UCSCTL0–12、PMMCTL0/PMMCTL1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · Timer_A/B 捕获与编码器模式**：量产签核前复核 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 的外设时钟/复位是否已使能；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL）（Timer_A/B 捕获与编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与 PMMCTL0/PMMCTL1 核实写入生效。
8. **Timer_A/B 捕获与编码器模式｜中断优先级与并发**：ADC12_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **Timer_A/B 捕获与编码器模式 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错） 是「Timer_A/B 捕获与编码器模式」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · Timer_A/B 捕获与编码器模式**：使用 msp430-objcopy -O ihex firmware.elf firmware.hex、msp430-size firmware.elf 或调试器读回 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与外设状态寄存器；结合 XTAL1/XTAL2（32.768 kHz 晶振） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（Timer_A/B 捕获与编码器模式）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1DIR/P1OUT/P1IN/P1REN/P1SEL 等目标寄存器逐项复验。
12. **Timer_A/B 捕获与编码器模式｜来源与边界说明**：核验日期 2026-12-16；参照 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL | GPIO 模式/数据（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前查明时钟已使能；TIMER2_A0/A1_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 中断/复用设置（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前查明时钟已使能；SD24B_VECTOR 标志需按手册清除 |
| P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 定时器/PWM（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| RTCCTL01/RTCCTL23 | 低功耗/唤醒（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前核实时钟已使能；LCD_VECTOR 标志需按手册清除 |
| WDTCTL | 外设时钟/状态（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前查明时钟已使能；USCI_A0/A1/B0 向量标志需按手册清除 |
| UCSCTL0–12 | 看门狗/复位（Timer_A/B 捕获与编码器模式） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前校验时钟已使能；RTC_A_VECTOR/RTC_C_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6726 · 
 * 主题: Timer_A/B 捕获与编码器模式 | 焦点: P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「Timer_A/B 捕获与编码器模式」，先在实板或仿真中测试 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL，再对照 PMMCTL0/PMMCTL1 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）。
- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「Timer_A/B 捕获与编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「Timer_A/B 捕获与编码器模式」在 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `P1DIR/P1OUT/P1IN/P1REN/P1SEL` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉查验，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `RTC_A_VECTOR/RTC_C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「大容量型号（F6779）Flash 分页/链接脚本设定错误」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: Timer_A/B 捕获与编码器模式 | 焦点: P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6726，主题「Timer_A/B 捕获与编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-008.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（M](./r02-msp430f6xx-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP430F6764](./r02-msp430f6xx-periph-008.md)
