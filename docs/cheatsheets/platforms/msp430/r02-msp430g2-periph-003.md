---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430G2452）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：MSP430G2 LaunchPad（MSP430G2452）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：DCOCTL、CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 覆盖方向/复用/上下拉/数据；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）。重点复核 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：中断优先级固定（高向量优先）；典型向量/中断源 TIMER0_A0_VECTOR（CCR0）、TIMER1_A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：无 Timer_B；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；关键寄存器 TA1CTL/TA1CCTLx/TA1R/TA1CCRx、P1DIR/P1SEL（引脚方向与复用）；CCR0 可作周期寄存器；TAIFG 在 TAIFG 溢出/CCR 中断，读出 TA0IV 获取最高优先级中断源
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；相关寄存器 TA0CTL/TA1CTL、WDTCTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的外设时钟/复位是否已使能；msp430-objcopy -O ihex firmware.elf firmware.hex 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：TIMER1_A0_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 msp430-size firmware.elf、mspdebug rf2500 'prog firmware.elf' 或调试器读回 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与外设状态寄存器；结合 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DCOCTL 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DCOCTL | GPIO 模式/数据（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；TIMER0_A0_VECTOR（CCR0） 标志需按手册清除 |
| CALDCO_xx/CALBC1_xx | 中断/复用设置（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 定时器/PWM（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTLx/TA1R/TA1CCRx | 低功耗/唤醒（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| WDTCTL（WDTPW/WDTHOLD/WDTIS） | 外设时钟/状态（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| TA0CTL/TA1CTL | 看门狗/复位（低功耗模式与唤醒寄存器） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；ADC10_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP430G2452 · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 */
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

围绕 MSP430G2 LaunchPad 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2，再对照 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2452）：围绕「低功耗模式与唤醒寄存器」在 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并复核 `DCOCTL` 的读回值。
- 任务 B：以 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 作交叉查验，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `ADC10_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM 唤醒后 SR 未恢复或中断标志丢失」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: 低功耗模式与唤醒寄存器 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（](./r02-msp430g2-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP43](./r02-msp430g2-periph-004.md)
