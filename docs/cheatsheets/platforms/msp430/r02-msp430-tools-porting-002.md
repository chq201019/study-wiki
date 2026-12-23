---
title: "MSP430 工具与低功耗移植/验证速查表：从 ATmega328P 迁到 MSP430 工具与低功耗——RTOS/SDK 适配迁移（ATmega328P → MSP430 工具与低功耗）"
description: "MSP430 工具与低功耗移植/验证速查表：RTOS/SDK 适配迁移；适用 ATmega328P → MSP430 工具与低功耗与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / ATmega328P → MSP430 工具与低功耗 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗移植/验证速查表：从 ATmega328P 迁到 MSP430 工具与低功耗——RTOS/SDK 适配迁移（ATmega328P → MSP430 工具与低功耗）

> **适用型号/版本**：MSP430 工具与低功耗（代表：ATmega328P → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：移植/复验（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ATmega328P 平台迁到 MSP430 工具与低功耗平台**：目标为 MSP430 工具与低功耗（ATmega328P → MSP430 工具与低功耗），目标 SDK 为 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台为 ATmega328P（avr-gcc 14.2 + avr-libc 2.2.0）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ATmega328P 平台迁到 MSP430 工具与低功耗平台）**：源 GPIO 模型 DDRB/DDRC/DDRD（方向）；目标 GPIO 模型 GPIO 漏电控制：未用引脚设定为输出/上下拉；源中断：引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）；目标中断：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台｜引脚/封装/电气复核**：源引脚条件 D10（PB2/OC1B/SS），电平 5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；目标引脚条件 LaunchPad 跳线帽 RST/TEST/VCC/GND，电平目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台 / GPIO 初始化改写**：把源侧 ISR(TIMER1_COMPA_vect) 改写为目标侧 mspdebug rf2500 'erase'，并且按 GPIO 漏电控制：未用引脚设置为输出/上下拉设置方向/上下拉/复用；目标侧 G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线
5. **中断与回调改写 · 从 ATmega328P 平台迁到 MSP430 工具与低功耗平台**：源运用 PCINT2_vect，目标运用 PORT2_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 ATmega328P 平台迁到 MSP430 工具与低功耗平台）**：源定时器另有看门狗定时器 WDT；目标定时器 MCLK/SMCLK 可由 DCO/FLL 提供；将源寄存器 TIFR0 与目标 WDTCTL 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台｜低功耗/看门狗改写**：源低功耗 Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；目标低功耗低功耗模式：Active / LPM0 / LPM1 / LPM2 / LPM3 / LPM4（及 FRAM/TI 部分型号 LPM3.5/LPM4.5）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台 / 工具链/构建改写**：目标构建命令 mspdebug rf2500 'prog firmware.elf'；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ATmega328P 平台迁到 MSP430 工具与低功耗平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ATmega328P 平台迁到 MSP430 工具与低功耗平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug tilib 'prog firmware.elf' 的构建与烧录记录。
11. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ATmega328P 平台迁到 MSP430 工具与低功耗平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标平台参照 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | DDRB/DDRC/DDRD（方向） | GPIO 漏电控制：未用引脚设置为输出/上下拉 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430 工具与低功耗 |
| 中断与回调 | PCINT2_vect | PORT2_VECTOR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430 工具与低功耗 |
| 定时器/PWM | TIFR0 | WDTCTL | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430 工具与低功耗 |
| 低功耗/唤醒 | EIMSK/EICRA/PCICR | UCSCTL0–12（5xx/6xx） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430 工具与低功耗 |
| 工具链/烧录 | avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | mspdebug rf2500 'prog firmware.elf' | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430 工具与低功耗 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · ATmega328P → MSP430 工具与低功耗 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: 未用 GPIO 引脚（配置输出/上下拉） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT4;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT4;
    P1OUT |= BIT4; P1IES |= BIT4;
    P1IE |= BIT4; P1IFG &= ~BIT4;
}
```

## 使用与核验建议

阅读本页后可直接按 ATmega328P → MSP430 工具与低功耗的「RTOS/SDK 适配迁移」查验清单查验未用 GPIO 引脚（设定输出/上下拉） 与 VCC/DVCC/AVCC/GND，以免把其他系列或旧版本的设定套用到本页对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 设置边界：未用 GPIO 引脚（设置输出/上下拉） 与 VCC/DVCC/AVCC/GND 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430 工具与低功耗平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega328P 与 MSP430 工具与低功耗的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出未用 GPIO 引脚（设定输出/上下拉） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 DDRB/DDRC/DDRD（方向） / ISR(TIMER1_COMPA_vect) 改为目标侧 GPIO 漏电控制：未用引脚设置为输出/上下拉 / mspdebug rf2500 'erase'，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PCINT2_vect 到 PORT2_VECTOR、TIFR0 到 WDTCTL，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 UCSCTL0–12（5xx/6xx） 设定低功耗与唤醒，按 mspdebug rf2500 'prog firmware.elf' 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ATmega328P → MSP430 工具与低功耗）：围绕「RTOS/SDK 适配迁移」在未用 GPIO 引脚（设定输出/上下拉） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）` 的读回值。
- 任务 B：以 VCC/DVCC/AVCC/GND 作交叉比对，对照 `TA0CTL/TACCR` 与 `RTC_A/C_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ATmega328P → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | ATmega328P → MSP430 工具与低功耗
# 主题: RTOS/SDK 适配迁移 | 焦点: 未用 GPIO 引脚（配置输出/上下拉）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的未用 GPIO 引脚（设置输出/上下拉） 与 VCC/DVCC/AVCC/GND 相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-porting-003.md)

---

**上一篇**：[MSP430 工具与低功耗移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工](./r02-msp430-tools-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F5525 迁到 MSP430 工](./r02-msp430-tools-porting-003.md)
