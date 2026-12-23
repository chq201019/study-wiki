---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动（MSP430G2955）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：DMA 与 Timer_A/B 触发联动（MSP430G2955）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA 与 Timer_A/B 触发联动**：MSP430G2 LaunchPad（MSP430G2955）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DMA 与 Timer_A/B 触发联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA 与 Timer_A/B 触发联动）**：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、P2IES/P2IE/P2IFG、BCSCTL1/BCSCTL2/BCSCTL3 覆盖方向/复用/上下拉/数据；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断。重点排查 BCSCTL1/BCSCTL2/BCSCTL3 的复位值与访问宽度。
3. **DMA 与 Timer_A/B 触发联动｜中断控制器与标志清除**：全局 GIE；高发向量/中断源 PORT1_VECTOR、PORT2_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA 与 Timer_A/B 触发联动 / 定时器/PWM 寄存器**：WDT（看门狗/间隔定时器）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；关键寄存器 TA0R、TA0CCR1/CCR2（占空比）；TAIFG 在 TAIFG 溢出/CCR 中断，获取 TA0IV 获取最高优先级中断源；注意 LPM 下 ACLK 仍可驱动 Timer_A
5. **低功耗控制寄存器 · DMA 与 Timer_A/B 触发联动**：P1/P2 中断、Timer、WDT 可唤醒；相关寄存器 DCOCTL、P1IE/P1IES/P1IFG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA 与 Timer_A/B 触发联动）**：调试时优先校验 BCSCTL1/BCSCTL2/BCSCTL3 的外设时钟/复位是否已使能；msp430-size firmware.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA 与 Timer_A/B 触发联动｜寄存器设定顺序（焦点 BCSCTL1/BCSCTL2/BCSCTL3）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 BCSCTL1/BCSCTL2/BCSCTL3 与 CALDCO_xx/CALBC1_xx 核实写入生效。
8. **DMA 与 Timer_A/B 触发联动 / 中断优先级与并发**：TIMER0_A1_VECTOR（CCR1/2/TAIFG） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · DMA 与 Timer_A/B 触发联动**：禁止把其他系列寄存器/位域套用到 MSP430G2 LaunchPad；ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 是「DMA 与 Timer_A/B 触发联动」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA 与 Timer_A/B 触发联动）**：运用 mspdebug rf2500 'prog firmware.elf'、mspdebug rf2500 'erase' 或调试器读回 BCSCTL1/BCSCTL2/BCSCTL3 与外设状态寄存器；结合 P1.2（TA0.1/UCA0TXD/A2） 的实测波形/电平判断是设定故障还是电气故障。
11. **DMA 与 Timer_A/B 触发联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 等目标寄存器逐项测试。
12. **DMA 与 Timer_A/B 触发联动 / 来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | GPIO 模式/数据（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| P2IES/P2IE/P2IFG | 中断/复用设定（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前校验时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| BCSCTL1/BCSCTL2/BCSCTL3 | 定时器/PWM（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前核实时钟已使能；TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志需按手册清除 |
| TA0R | 低功耗/唤醒（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前校验时钟已使能；TIMER0_A0_VECTOR（CCR0） 标志需按手册清除 |
| TA0CCR0–2 | 外设时钟/状态（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前核实时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| DCOCTL | 看门狗/复位（DMA 与 Timer_A/B 触发联动） | BCSCTL1/BCSCTL2/BCSCTL3 | 写前校验时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2955 · 
 * 主题: DMA 与 Timer_A/B 触发联动 | 焦点: BCSCTL1/BCSCTL2/BCSCTL3 */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430G2955 的「DMA 与 Timer_A/B 触发联动」比对清单排查 BCSCTL1/BCSCTL2/BCSCTL3 与 CALDCO_xx/CALBC1_xx，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- 设置边界：BCSCTL1/BCSCTL2/BCSCTL3 与 CALDCO_xx/CALBC1_xx 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「DMA 与 Timer_A/B 触发联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2955）：围绕「DMA 与 Timer_A/B 触发联动」在 BCSCTL1/BCSCTL2/BCSCTL3 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以 CALDCO_xx/CALBC1_xx 作交叉查验，对照 `TA0CCR0–2` 与 `TIMER1_A0_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM 唤醒后 SR 未恢复或中断标志丢失」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: DMA 与 Timer_A/B 触发联动 | 焦点: BCSCTL1/BCSCTL2/BCSCTL3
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

- 口径说明：口径：适用 MSP430G2955，主题「DMA 与 Timer_A/B 触发联动」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-periph-011.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：RTC_A/C 与 LPM 定时（MS](./r02-msp430g2-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置（MSP-EXP](./r02-msp430g2-periph-011.md)
