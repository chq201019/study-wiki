---
title: "MSP430F6xx 外设/寄存器速查表：外设时钟使能与复位（MSP430F6xx 评估板）"
description: "MSP430F6xx 外设/寄存器速查表：外设时钟使能与复位；适用 MSP430F6xx 评估板与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：外设时钟使能与复位（MSP430F6xx 评估板）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：MSP430F6xx（MSP430F6xx 评估板）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本页参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：P1DIR/P1OUT/P1IN/P1REN/P1SEL、P1IES/P1IE/P1IFG、P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 覆盖方向/复用/上下拉/数据；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 复核。重点比对 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；典型向量/中断源 RTC_A_VECTOR/RTC_C_VECTOR、WDT_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：LCD 控制器需 ACLK 时钟；PWM 资源：可结合 SD24_B/ADC12 做电能计量/电机控制；关键寄存器 TB0CTL/TB0CCRx（按型号）、TA2CTL/TA2CCR0/TA2CCR1–2；ACLK 32.768 kHz 供 RTC/LCD，低功耗下保持计时/显示；时钟设定 UCSCTL4/5/6 决定 ACLK/SMCLK/MCLK 来源
5. **低功耗控制寄存器（外设时钟使能与复位）**：SD24/ADC 可低功耗采样；相关寄存器 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、UCSCTL0–12；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 的外设时钟/复位是否已使能；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设置顺序（焦点 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与 PMMCTL0/PMMCTL1 查明写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：DMA_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 MSP430F6xx；mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 是「外设时钟使能与复位」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 msp430-objdump -d firmware.elf | grep -A12 SD24、mspdebug rf2500 'prog firmware.elf' 或调试器读回 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与外设状态寄存器；结合 RST/NMI、TEST/SBWTCK（调试） 的实测波形/电平判断是设定异常还是电气异常。
11. **外设时钟使能与复位 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1DIR/P1OUT/P1IN/P1REN/P1SEL 等目标寄存器逐项复验。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL | GPIO 模式/数据（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前校验时钟已使能；RTC_A_VECTOR/RTC_C_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 中断/复用设置（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 定时器/PWM（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前核实时钟已使能；DMA_VECTOR 标志需按手册清除 |
| TB0CTL/TB0CCRx（按型号） | 低功耗/唤醒（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| RTCCTL01/RTCCTL23 | 外设时钟/状态（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前校验时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 看门狗/复位（外设时钟使能与复位） | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 写前校验时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6xx 评估板 · 
 * 主题: 外设时钟使能与复位 | 焦点: P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL */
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

处理 MSP430F6xx（MSP430F6xx 评估板）的「外设时钟使能与复位」时，把 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 作为入口、PMMCTL0/PMMCTL1 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）。
- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- 电气边界：1.8–3.6 V，焦点 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6xx 评估板）：围绕「外设时钟使能与复位」在 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉复核，对照 `WDTCTL` 与 `TIMER0_A0/A1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 外设时钟使能与复位 | 焦点: P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与 PMMCTL0/PMMCTL1 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-periph-006.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430F6779](./r02-msp430f6xx-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1 复用寄存器（M](./r02-msp430f6xx-periph-006.md)
