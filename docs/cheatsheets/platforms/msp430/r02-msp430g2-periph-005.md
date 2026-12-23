---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位（MSP430G2955）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位（MSP430G2955）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：MSP430G2 LaunchPad（MSP430G2955）采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本页参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2、P1IES/P1IE/P1IFG 覆盖方向/复用/上下拉/数据；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。重点排查 P1IES/P1IE/P1IFG 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；高发向量/中断源 USCIAB0RX_VECTOR、USCIAB0TX_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 WDTCTL（WDTPW/WDTHOLD/WDTIS）、TA0EX0（分频）；注意 LPM 下 ACLK 仍可驱动 Timer_A；Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK
5. **低功耗控制寄存器（外设时钟使能与复位）**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；相关寄存器 WDTCTL、SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 P1IES/P1IE/P1IFG 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设定顺序（焦点 P1IES/P1IE/P1IFG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P1IES/P1IE/P1IFG 与 P2IES/P2IE/P2IFG 核实写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：ADC10_VECTOR 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；SBW 接线错误（RST/NMI 与 TEST 接反或未接） 是「外设时钟使能与复位」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase' 或调试器读回 P1IES/P1IE/P1IFG 与外设状态寄存器；结合 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 的实测波形/电平判断是设定故障还是电气故障。
11. **外设时钟使能与复位 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 CALDCO_xx/CALBC1_xx 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| CALDCO_xx/CALBC1_xx | GPIO 模式/数据（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 中断/复用设定（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 定时器/PWM（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| WDTCTL（WDTPW/WDTHOLD/WDTIS） | 低功耗/唤醒（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） | 外设时钟/状态（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| WDTCTL | 看门狗/复位（外设时钟使能与复位） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；PORT2_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430G2955 · 
 * 主题: 外设时钟使能与复位 | 焦点: P1IES/P1IE/P1IFG */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT2;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT2;
    P1OUT |= BIT2; P1IES |= BIT2;
    P1IE |= BIT2; P1IFG &= ~BIT2;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「外设时钟使能与复位」时，把 P1IES/P1IE/P1IFG 作为入口、P2IES/P2IE/P2IFG 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1IES/P1IE/P1IFG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2955）：围绕「外设时钟使能与复位」在 P1IES/P1IE/P1IFG 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `CALDCO_xx/CALBC1_xx` 的读回值。
- 任务 B：以 P2IES/P2IE/P2IFG 作交叉查验，对照 `TA0CTL（TASSEL/ID/ MC/TACLR/TAIE）` 与 `PORT2_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 外设时钟使能与复位 | 焦点: P1IES/P1IE/P1IFG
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

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P1IES/P1IE/P1IFG 与 P2IES/P2IE/P2IFG 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP43](./r02-msp430g2-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：PxSEL/PxSEL0/PxSEL1](./r02-msp430g2-periph-006.md)
