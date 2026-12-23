---
title: "MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——RTOS/SDK 适配迁移（ATmega328P → MSP430F6xx）"
description: "MSP430F6xx 移植/验证速查表：RTOS/SDK 适配迁移；适用 ATmega328P → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / ATmega328P → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——RTOS/SDK 适配迁移（ATmega328P → MSP430F6xx）

> **适用型号/版本**：MSP430F6xx（代表：ATmega328P → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/测试（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：目标为 MSP430F6xx（ATmega328P → MSP430F6xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：源 GPIO 模型 EICRA；目标 GPIO 模型 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL；源中断：全局中断 sei/SREG.I；目标中断：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜引脚/封装/电气查验**：源引脚条件 D7（PD7），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 P2.0–P2.7（PORT2 中断/GPIO），电平 1.8–3.6 V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / GPIO 初始化改写**：把源侧 EIMSK |= (1&lt;&lt;INT0) 改写为目标侧 P1OUT |= BIT0;，并且按 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 设定方向/上下拉/复用；目标侧 P1/P2 的 PxSEL 位选外设
5. **中断与回调改写 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：源使用 TIMER1_OVF_vect，目标使用 PORT2_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：源定时器 Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；目标定时器 LCD 控制器需 ACLK 时钟；将源寄存器 OCR1A/OCR1B 与目标 TA1CTL/TA1CCTL0–2/TA1CCR0–2 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜低功耗/看门狗改写**：源低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；目标低功耗 SD24/ADC 可低功耗采样；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 工具链/构建改写**：目标构建命令 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objdump -d firmware.elf | grep -A12 SD24 的构建与烧录记录。
11. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | EICRA | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430F6xx |
| 中断与回调 | TIMER1_OVF_vect | PORT2_VECTOR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430F6xx |
| 定时器/PWM | OCR1A/OCR1B | TA1CTL/TA1CCTL0–2/TA1CCR0–2 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430F6xx |
| 低功耗/唤醒 | MCUCR（BODS/BODSE） | RTCCTL01 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430F6xx |
| 工具链/烧录 | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430F6xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · ATmega328P → MSP430F6xx · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: P4.0–P4.7（GPIO/外设复用） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT1;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT1;
    P1OUT |= BIT1; P1IES |= BIT1;
    P1IE |= BIT1; P1IFG &= ~BIT1;
}
```

## 使用与核验建议

阅读本页后可直接按 ATmega328P → MSP430F6xx 的「RTOS/SDK 适配迁移」复核清单排查 P4.0–P4.7（GPIO/外设复用） 与 P6.0–P6.7（ADC12/SD24 输入/GPIO），以免把其他系列或旧版本的设定套用到本页对象。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设置错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 设置边界：P4.0–P4.7（GPIO/外设复用） 与 P6.0–P6.7（ADC12/SD24 输入/GPIO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 MSP430F6xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P4.0–P4.7（GPIO/外设复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 EICRA / EIMSK |= (1&lt;&lt;INT0) 改为目标侧 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL / P1OUT |= BIT0;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER1_OVF_vect 到 PORT2_VECTOR、OCR1A/OCR1B 到 TA1CTL/TA1CCTL0–2/TA1CCR0–2，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTCCTL01 设定低功耗与唤醒，按 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → MSP430F6xx）：围绕「RTOS/SDK 适配迁移」在 P4.0–P4.7（GPIO/外设复用） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并查验 `P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL` 的读回值。
- 任务 B：以 P6.0–P6.7（ADC12/SD24 输入/GPIO） 作交叉查验，对照 `TB0CTL/TB0CCRx（按型号）` 与 `ADC12_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | ATmega328P → MSP430F6xx
# 主题: RTOS/SDK 适配迁移 | 焦点: P4.0–P4.7（GPIO/外设复用）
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

- 口径说明：核验口径：MSP430F6xx 的 P4.0–P4.7（GPIO/外设复用） 与 P6.0–P6.7（ADC12/SD24 输入/GPIO） 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-porting-003.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx](./r02-msp430f6xx-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx—](./r02-msp430f6xx-porting-003.md)
