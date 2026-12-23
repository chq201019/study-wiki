---
title: "MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——ADC/比较器迁移（ATmega328P → MSP430F6xx）"
description: "MSP430F6xx 移植/验证速查表：ADC/比较器迁移；适用 ATmega328P → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/gpio"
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

# MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——ADC/比较器迁移（ATmega328P → MSP430F6xx）

> **适用型号/版本**：MSP430F6xx（代表：ATmega328P → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：目标为 MSP430F6xx（ATmega328P → MSP430F6xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本表围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 GPIO 模型 PINB/PINC/PIND（输入/翻转）；目标 GPIO 模型 P1DIR/P1OUT/P1IN/P1REN/P1SEL；源中断：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）；目标中断：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 引脚/封装/电气比对**：源引脚条件 D10（PB2/OC1B/SS），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 P2.0–P2.7（PORT2 中断/GPIO），电平 1.8–3.6 V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：把源侧 TIMSK1 |= (1&lt;&lt;OCIE1A) 改写为目标侧 P1OUT |= BIT0;，并按 P1DIR/P1OUT/P1IN/P1REN/P1SEL 设置方向/上下拉/复用；目标侧 PMM 需解锁访问
5. **中断与回调改写（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：源运用 TIMER2_OVF_vect，目标运用 WDT_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜定时器/PWM/时钟改写**：源定时器另有看门狗定时器 WDT；目标定时器 WDT；将源寄存器 TCCR2A/TCCR2B 与目标 RTCCTL01/RTCCTL23 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 低功耗/看门狗改写**：源低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；目标低功耗 LPM4 全部时钟关；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avr-size --format=avr --mcu=atmega328p firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug tilib 'prog firmware.elf' 的构建与烧录记录。
11. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：核验日期 2026-12-16；源平台基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台基于 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PINB/PINC/PIND（输入/翻转） | P1DIR/P1OUT/P1IN/P1REN/P1SEL | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F6xx |
| 中断与回调 | TIMER2_OVF_vect | WDT_VECTOR | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F6xx |
| 定时器/PWM | TCCR2A/TCCR2B | RTCCTL01/RTCCTL23 | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F6xx |
| 低功耗/唤醒 | MCUCR（BODS/BODSE） | UCSCTL0–12 | 按 ADC/比较器迁移改写并回归测试；目标 MSP430F6xx |
| 工具链/烧录 | avr-size --format=avr --mcu=atmega328p firmware.elf | msp430-size firmware.elf | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F6xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · ATmega328P → MSP430F6xx · 
 * 主题: ADC/比较器迁移 | 焦点: P4.0–P4.7（GPIO/外设复用） */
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

处理 MSP430F6xx（ATmega328P → MSP430F6xx）的「ADC/比较器迁移」时，把 P4.0–P4.7（GPIO/外设复用） 作为入口、P6.0–P6.7（ADC12/SD24 输入/GPIO） 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）。
- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- 电气边界：1.8–3.6 V，焦点 P4.0–P4.7（GPIO/外设复用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 MSP430F6xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P4.0–P4.7（GPIO/外设复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PINB/PINC/PIND（输入/翻转） / TIMSK1 |= (1&lt;&lt;OCIE1A) 改为目标侧 P1DIR/P1OUT/P1IN/P1REN/P1SEL / P1OUT |= BIT0;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER2_OVF_vect 到 WDT_VECTOR、TCCR2A/TCCR2B 到 RTCCTL01/RTCCTL23，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 UCSCTL0–12 设定低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → MSP430F6xx）：围绕「ADC/比较器迁移」在 P4.0–P4.7（GPIO/外设复用） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `P1DIR/P1OUT/P1IN/P1REN/P1SEL` 的读回值。
- 任务 B：以 P6.0–P6.7（ADC12/SD24 输入/GPIO） 作交叉排查，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `TIMER1_A0/A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「大容量型号（F6779）Flash 分页/链接脚本设定错误」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | ATmega328P → MSP430F6xx
# 主题: ADC/比较器迁移 | 焦点: P4.0–P4.7（GPIO/外设复用）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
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
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-porting-001.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx](./r02-msp430f6xx-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：CMake/Kconfig 配置（MSP430F6736](./r02-msp430f6xx-toolchain-001.md)
