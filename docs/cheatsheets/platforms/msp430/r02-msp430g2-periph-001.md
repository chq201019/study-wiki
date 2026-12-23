---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（Timer_A/B CCR 与 OUTMOD 设定）**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_A/B CCR 与 OUTMOD 设定」，寄存器名与位域以本篇参考手册为准。
2. **Timer_A/B CCR 与 OUTMOD 设定｜GPIO/引脚控制寄存器**：DCOCTL、CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 覆盖方向/复用/上下拉/数据；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）。重点复核 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的复位值与访问宽度。
3. **Timer_A/B CCR 与 OUTMOD 设定 / 中断控制器与标志清除**：中断优先级固定（高向量优先）；高发向量/中断源 USCIAB0TX_VECTOR、ADC10_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · Timer_A/B CCR 与 OUTMOD 设置**：无 Timer_B；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；关键寄存器 TA1CTL/TA1CCTLx/TA1R/TA1CCRx、P1DIR/P1SEL（引脚方向与复用）；CCR0 可作周期寄存器；TAIFG 在 TAIFG 溢出/CCR 中断，读出 TA0IV 获取最高优先级中断源
5. **低功耗控制寄存器（Timer_A/B CCR 与 OUTMOD 设置）**：LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；相关寄存器 TA0CTL/TA1CTL、WDTCTL；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **Timer_A/B CCR 与 OUTMOD 设定｜时钟使能、复位与访问前提**：设定前排查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的外设时钟/复位是否已使能；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_A/B CCR 与 OUTMOD 设定 / 寄存器设定顺序（焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 核实写入生效。
8. **中断优先级与并发 · Timer_A/B CCR 与 OUTMOD 设定**：WDT_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（Timer_A/B CCR 与 OUTMOD 设置）**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 是「Timer_A/B CCR 与 OUTMOD 设置」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **Timer_A/B CCR 与 OUTMOD 设定｜调试观测与读回**：运用 msp430-objdump -d firmware.elf | grep -A12 PORT1、mspdebug tilib 'prog firmware.elf'（MSP-FET） 或调试器读回 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与外设状态寄存器；结合 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的实测波形/电平判断是设定异常还是电气异常。
11. **Timer_A/B CCR 与 OUTMOD 设置 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 DCOCTL 等目标寄存器逐项复验。
12. **来源与边界说明 · Timer_A/B CCR 与 OUTMOD 设定**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| DCOCTL | GPIO 模式/数据（Timer_A/B CCR 与 OUTMOD 设置） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| CALDCO_xx/CALBC1_xx | 中断/复用设定（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；ADC10_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 定时器/PWM（Timer_A/B CCR 与 OUTMOD 设置） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTLx/TA1R/TA1CCRx | 低功耗/唤醒（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| WDTCTL（WDTPW/WDTHOLD/WDTIS） | 外设时钟/状态（Timer_A/B CCR 与 OUTMOD 设置） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| TA0CTL/TA1CTL | 看门狗/复位（Timer_A/B CCR 与 OUTMOD 设定） | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 写前校验时钟已使能；TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1800;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「Timer_A/B CCR 与 OUTMOD 设定」时，把 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 作为入口、P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「Timer_A/B CCR 与 OUTMOD 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「Timer_A/B CCR 与 OUTMOD 设定」在 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `DCOCTL` 的读回值。
- 任务 B：以 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 作交叉排查，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `TIMER0_A1_VECTOR（CCR1/2/TAIFG）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM 唤醒后 SR 未恢复或中断标志丢失」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP-EXP430G2ET（MSP430G2553），主题「Timer_A/B CCR 与 OUTMOD 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-002.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：看门狗复位循环（MSP430G2553（DI](./r02-msp430g2-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（](./r02-msp430g2-periph-002.md)
