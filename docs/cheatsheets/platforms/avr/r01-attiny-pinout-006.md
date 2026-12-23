---
title: "ATtiny 引脚映射速查表：PB0 (ATtiny85)（ATtiny85）"
description: "ATtiny 引脚映射速查表：PB0 (ATtiny85)；适用 ATtiny85 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：PB0 (ATtiny85)（ATtiny85）

> **适用型号/版本**：ATtiny（代表型号：ATtiny85）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny85（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0 (ATtiny85)**：复用/功能为 MOSI / DI / SDA / AIN0 / OC0A / PCINT0；电气与使用约束：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（ATtiny）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB4 (ATtiny85)** 支持 XTAL2 / CLKO / ADC2 / OC1B / PCINT4；边界条件：复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（ATtiny）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（ATtiny）**（512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **下载与调试接口（ATtiny）** 支持 RESET / ISP: MOSI/MISO/SCK；边界条件：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB0–PB7（ATtiny2313/1614）**：复用/功能为 GPIO / UART / SPI / I2C / PWM（按型号）；电气与使用约束：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Timer0/Timer1**（OC0A/OC0B、OC1A/OC1B PWM；Timer2（ATtiny85 无 Timer2））：Timer0 8-bit fast PWM；Timer1 8-bit 用于高分辨率/双通道；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB2 (ATtiny85)** 支持 SCK / USCK / SCL / ADC1 / T0 / INT0 / PCINT2；边界条件：I2C 软件 SCL/SPI SCK；5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SPI MOSI/MISO/SCK**：复用/功能为 USI 或硬件 SPI（ATtiny1614 等）；电气与使用约束：ATtiny85 用 USI 模拟；ATtiny2313 有硬件 SPI/ UART；速率有限。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC0–ADCx**（10-bit ADC（通道按型号；ATtiny85 4 通道））：输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **DebugWIRE / ISP** 支持 PB5 RESET 作 DebugWIRE；ISP：MOSI/MISO/SCK/RESET；边界条件：RSTDISBL/DWEN 误烧会导致 ISP 失效；准备高压编程/LED 调试方案；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0 (ATtiny85) | MOSI / DI / SDA / AIN0 / OC0A / PCINT0 | ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATtiny） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB4 (ATtiny85) | XTAL2 / CLKO / ADC2 / OC1B / PCINT4 | 复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（ATtiny） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ATtiny） | 512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ATtiny） | RESET / ISP: MOSI/MISO/SCK | 记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：PB0 (ATtiny85)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATtiny「PB0 (ATtiny85)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATtiny85 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP。
- 边界条件：适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「PB0 (ATtiny85)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB0 (ATtiny85)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-attiny-pinout-004](./r01-attiny-pinout-004.md)

---

**上一篇**：[ATtiny 引脚映射速查表：下载与调试接口（ATtiny）（ATtiny13A](./r01-attiny-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny84](./r01-attiny-pinout-007.md)
