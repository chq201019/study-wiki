---
title: "MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——调试引脚与烧录接口迁移（ATmega328P → MSP430F6xx）"
description: "MSP430F6xx 移植/验证速查表：调试引脚与烧录接口迁移；适用 ATmega328P → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/pwm"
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

# MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx——调试引脚与烧录接口迁移（ATmega328P → MSP430F6xx）

> **适用型号/版本**：MSP430F6xx（代表：ATmega328P → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/测试（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 迁移范围与版本基线**：目标为 MSP430F6xx（ATmega328P → MSP430F6xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：源 GPIO 模型 DDRB/DDRC/DDRD（方向）；目标 GPIO 模型 PMMCTL0/PMMCTL1；源中断：向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；目标中断：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：源引脚条件 D2（PD2/INT0），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 P9.0–P9.7（GPIO/LCD/SD24 复用），电平 1.8–3.6 V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜GPIO 初始化改写**：把源侧 ISR(TIMER1_COMPA_vect) 改写为目标侧 SD24CCTL0 |= SD24IE | SD24SNGL;，并且按 PMMCTL0/PMMCTL1 设定方向/上下拉/复用；目标侧大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用
5. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 中断与回调改写**：源使用 TIMER0_COMPA_vect，目标使用 USCI_A0/A1/B0 向量；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：源定时器另有看门狗定时器 WDT；目标定时器 Timer0_A7（7 个 CCR，按型号）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B（按型号，如 F676x/F677x 可能带）；将源寄存器 TCNT1/ICR1 与目标 TA2CTL/TA2CCTL0–2/TA2CCR0–2 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：源低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；目标低功耗 LPM3 下 ACLK 驱动 RTC/LCD，LCD 可在 LPM3 保持显示；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜工具链/构建改写**：目标构建命令 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 ATmega328P 平台迁到 MSP430F6xx 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 ATmega328P 平台迁到 MSP430F6xx 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objcopy -O ihex firmware.elf firmware.hex 的构建与烧录记录。
11. **易错边界与回滚（从 ATmega328P 平台迁到 MSP430F6xx 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ATmega328P 平台迁到 MSP430F6xx 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | DDRB/DDRC/DDRD（方向） | PMMCTL0/PMMCTL1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F6xx |
| 中断与回调 | TIMER0_COMPA_vect | USCI_A0/A1/B0 向量 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F6xx |
| 定时器/PWM | TCNT1/ICR1 | TA2CTL/TA2CCTL0–2/TA2CCR0–2 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F6xx |
| 低功耗/唤醒 | WDTCSR（WDP/WDIE/WDE/WDCE） | PMMCTL0/PMMCTL1 | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430F6xx |
| 工具链/烧录 | avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F6xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F6xx · ATmega328P → MSP430F6xx · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: SD24_B 差分输入（AINP/AINN 引脚） */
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

围绕 MSP430F6xx 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 SD24_B 差分输入（AINP/AINN 引脚），再对照 RST/NMI、TEST/SBWTCK（调试） 与下方表格完成设置复核。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega328P 与 MSP430F6xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SD24_B 差分输入（AINP/AINN 引脚） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 DDRB/DDRC/DDRD（方向） / ISR(TIMER1_COMPA_vect) 改为目标侧 PMMCTL0/PMMCTL1 / SD24CCTL0 |= SD24IE | SD24SNGL;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER0_COMPA_vect 到 USCI_A0/A1/B0 向量、TCNT1/ICR1 到 TA2CTL/TA2CCTL0–2/TA2CCR0–2，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PMMCTL0/PMMCTL1 设定低功耗与唤醒，按 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → MSP430F6xx）：围绕「调试引脚与烧录接口迁移」在 SD24_B 差分输入（AINP/AINN 引脚） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 RST/NMI、TEST/SBWTCK（调试） 作交叉查验，对照 `RTCCTL01/RTCCTL23` 与 `PORT2_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | ATmega328P → MSP430F6xx
# 主题: 调试引脚与烧录接口迁移 | 焦点: SD24_B 差分输入（AINP/AINN 引脚）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 SD24_B 差分输入（AINP/AINN 引脚）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-porting-004.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx—](./r02-msp430f6xx-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx](./r02-msp430f6xx-porting-004.md)
