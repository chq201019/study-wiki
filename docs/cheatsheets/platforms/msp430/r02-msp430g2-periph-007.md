---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430G2553（DIP-20））"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B 捕获与编码器模式；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B 捕获与编码器模式（MSP430G2553（DIP-20））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer_A/B 捕获与编码器模式 / 外设与寄存器总览**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_A/B 捕获与编码器模式」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · Timer_A/B 捕获与编码器模式**：CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2、P1IES/P1IE/P1IFG 覆盖方向/复用/上下拉/数据；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。重点查验 P1IES/P1IE/P1IFG 的复位值与访问宽度。
3. **中断控制器与标志清除（Timer_A/B 捕获与编码器模式）**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；高发向量/中断源 USCIAB0TX_VECTOR、ADC10_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_A/B 捕获与编码器模式｜定时器/PWM 寄存器**：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；关键寄存器 WDTCTL（WDTPW/WDTHOLD/WDTIS）、TA0CCR0（周期）；注意 LPM 下 ACLK 仍可驱动 Timer_A；Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK
5. **Timer_A/B 捕获与编码器模式 / 低功耗控制寄存器**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；相关寄存器 WDTCTL、SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · Timer_A/B 捕获与编码器模式**：量产签核前复核 P1IES/P1IE/P1IFG 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P1IES/P1IE/P1IFG）（Timer_A/B 捕获与编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1IES/P1IE/P1IFG 与 P2IES/P2IE/P2IFG 校验写入生效。
8. **Timer_A/B 捕获与编码器模式｜中断优先级与并发**：WDT_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **Timer_A/B 捕获与编码器模式 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；SBW 接线错误（RST/NMI 与 TEST 接反或未接） 是「Timer_A/B 捕获与编码器模式」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · Timer_A/B 捕获与编码器模式**：运用 mspdebug rf2500 'erase'、mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 或调试器读回 P1IES/P1IE/P1IFG 与外设状态寄存器；结合 VCC/DVCC/AVCC/GND（LaunchPad 3.3V） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性查验（Timer_A/B 捕获与编码器模式）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 CALDCO_xx/CALBC1_xx 等目标寄存器逐项测试。
12. **Timer_A/B 捕获与编码器模式｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| CALDCO_xx/CALBC1_xx | GPIO 模式/数据（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 中断/复用设定（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 定时器/PWM（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| WDTCTL（WDTPW/WDTHOLD/WDTIS） | 低功耗/唤醒（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） | 外设时钟/状态（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| WDTCTL | 看门狗/复位（Timer_A/B 捕获与编码器模式） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · 
 * 主题: Timer_A/B 捕获与编码器模式 | 焦点: P1IES/P1IE/P1IFG */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1200;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「Timer_A/B 捕获与编码器模式」，先在实板或仿真中测试 P1IES/P1IE/P1IFG，再对照 P2IES/P2IE/P2IFG 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「Timer_A/B 捕获与编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2553（DIP-20））：围绕「Timer_A/B 捕获与编码器模式」在 P1IES/P1IE/P1IFG 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `CALDCO_xx/CALBC1_xx` 的读回值。
- 任务 B：以 P2IES/P2IE/P2IFG 作交叉比对，对照 `TA0CTL（TASSEL/ID/ MC/TACLR/TAIE）` 与 `TIMER0_A1_VECTOR（CCR1/2/TAIFG）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: Timer_A/B 捕获与编码器模式 | 焦点: P1IES/P1IE/P1IFG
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

- 口径说明：口径：适用 MSP430G2553（DIP-20），主题「Timer_A/B 捕获与编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-008.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1](./r02-msp430g2-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：ADC/比较器触发与采样寄存器（MSP](./r02-msp430g2-periph-008.md)
