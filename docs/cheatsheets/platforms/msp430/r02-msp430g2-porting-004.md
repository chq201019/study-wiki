---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——RTC/低功耗定时迁移（ATmega328P → MSP430G2 LaunchPad）"
description: "MSP430G2 LaunchPad 移植/验证速查表：RTC/低功耗定时迁移；适用 ATmega328P → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / ATmega328P → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——RTC/低功耗定时迁移（ATmega328P → MSP430G2 LaunchPad）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：ATmega328P → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/测试（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（ATmega328P → MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台 / 核心差异总览**：源 GPIO 模型 EICRA；目标 GPIO 模型 BCSCTL1/BCSCTL2/BCSCTL3；源中断：全局中断 sei/SREG.I；目标中断：中断优先级固定（高向量优先）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台**：源引脚条件 D9（PB1/OC1A/PWM），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 RST/NMI（SBW 调试数据/复位），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台）**：把源侧 PORTB |= (1&lt;&lt;PB5) 改写为目标侧 TA0CCR1 = 500;，并且按 BCSCTL1/BCSCTL2/BCSCTL3 设置方向/上下拉/复用；目标侧供电与调试经由 eZ430/板载仿真器 SBW
5. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜中断与回调改写**：源运用 PCINT0_vect，目标运用 WDT_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台 / 定时器/PWM/时钟改写**：源定时器 Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；目标定时器无 Timer_B；将源寄存器 OCR0A/OCR0B 与目标 TA0EX0（分频扩展） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台**：源低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；目标低功耗 LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台）**：目标构建命令 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 的构建与烧录记录。
11. **易错边界与回滚 · 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台）**：核验日期 2026-12-16；源平台基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台基于 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | EICRA | BCSCTL1/BCSCTL2/BCSCTL3 | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 中断与回调 | PCINT0_vect | WDT_VECTOR | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 定时器/PWM | OCR0A/OCR0B | TA0EX0（分频扩展） | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | EIMSK/EICRA/PCICR | P2IE/P2IES/P2IFG | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · ATmega328P → MSP430G2 LaunchPad · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P1.0（LED1/TA0.0/A0/普通 IO） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（ATmega328P → MSP430G2 LaunchPad）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P1.0（LED1/TA0.0/A0/普通 IO） 与 P1.2（TA0.1/UCA0TXD/A2），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega328P 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P1.0（LED1/TA0.0/A0/普通 IO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 EICRA / PORTB |= (1&lt;&lt;PB5) 改为目标侧 BCSCTL1/BCSCTL2/BCSCTL3 / TA0CCR1 = 500;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PCINT0_vect 到 WDT_VECTOR、OCR0A/OCR0B 到 TA0EX0（分频扩展），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 P2IE/P2IES/P2IFG 设置低功耗与唤醒，按 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → MSP430G2 LaunchPad）：围绕「RTC/低功耗定时迁移」在 P1.0（LED1/TA0.0/A0/普通 IO） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `BCSCTL1/BCSCTL2/BCSCTL3` 的读回值。
- 任务 B：以 P1.2（TA0.1/UCA0TXD/A2） 作交叉排查，对照 `TA1CTL/TA1CCTLx/TA1R/TA1CCRx` 与 `TIMER1_A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | ATmega328P → MSP430G2 LaunchPad
# 主题: RTC/低功耗定时迁移 | 焦点: P1.0（LED1/TA0.0/A0/普通 IO）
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

- 口径说明：口径：适用 ATmega328P → MSP430G2 LaunchPad，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-porting-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP4](./r02-msp430g2-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MS](./r02-msp430g2-porting-005.md)
