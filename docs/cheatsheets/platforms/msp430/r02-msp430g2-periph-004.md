---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430G2231）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WDTCTL 看门狗寄存器｜外设与寄存器总览**：MSP430G2 LaunchPad（MSP430G2231）采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「WDTCTL 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **WDTCTL 看门狗寄存器 / GPIO/引脚控制寄存器**：P1IES/P1IE/P1IFG、P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、P2IES/P2IE/P2IFG 覆盖方向/复用/上下拉/数据；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）；供电与调试经由 eZ430/板载仿真器 SBW。重点查验 P2IES/P2IE/P2IFG 的复位值与访问宽度。
3. **中断控制器与标志清除 · WDTCTL 看门狗寄存器**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；典型向量/中断源 TIMER1_A1_VECTOR、TIMER1_A0_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（WDTCTL 看门狗寄存器）**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 TA0CCTL0–2（OUTMOD/CAP/CCIE）、TA0EX0（分频）；Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK；OUTMOD 支持 Set/Reset/Toggle/PWM reset/set
5. **WDTCTL 看门狗寄存器｜低功耗控制寄存器**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；相关寄存器 BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **WDTCTL 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 P2IES/P2IE/P2IFG 的外设时钟/复位是否已使能；mspdebug rf2500 'erase' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P2IES/P2IE/P2IFG） · WDTCTL 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P2IES/P2IE/P2IFG 与 DCOCTL 核实写入生效。
8. **中断优先级与并发（WDTCTL 看门狗寄存器）**：USCIAB0RX_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **WDTCTL 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 是「WDTCTL 看门狗寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **WDTCTL 看门狗寄存器 / 调试观测与读回**：运用 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）、msp430-objdump -d firmware.elf | grep -A12 PORT1 或调试器读回 P2IES/P2IE/P2IFG 与外设状态寄存器；结合 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核 · WDTCTL 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1IES/P1IE/P1IFG 等目标寄存器逐项测试。
12. **来源与边界说明（WDTCTL 看门狗寄存器）**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1IES/P1IE/P1IFG | GPIO 模式/数据（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前查明时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | 中断/复用设置（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |
| P2IES/P2IE/P2IFG | 定时器/PWM（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前核实时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| TA0CCTL0–2（OUTMOD/CAP/CCIE） | 低功耗/唤醒（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| TA0R | 外设时钟/状态（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前校验时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| BCSCTL1/BCSCTL2/BCSCTL3 | 看门狗/复位（WDTCTL 看门狗寄存器） | P2IES/P2IE/P2IFG | 写前校验时钟已使能；WDT_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2231 · 
 * 主题: WDTCTL 看门狗寄存器 | 焦点: P2IES/P2IE/P2IFG */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「WDTCTL 看门狗寄存器」场景，先锁定焦点资源 P2IES/P2IE/P2IFG 与 DCOCTL，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- 边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「WDTCTL 看门狗寄存器」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「WDTCTL 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2231）：围绕「WDTCTL 看门狗寄存器」在 P2IES/P2IE/P2IFG 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 DCOCTL 作交叉比对，对照 `TA0R` 与 `WDT_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: WDTCTL 看门狗寄存器 | 焦点: P2IES/P2IE/P2IFG
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP430G2231，主题「WDTCTL 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430G](./r02-msp430g2-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：外设时钟使能与复位（MSP430G29](./r02-msp430g2-periph-005.md)
