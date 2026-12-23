---
title: "ATmega32U4 引脚映射速查表：D12 (PD6)（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 引脚映射速查表：D12 (PD6)；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4 (Arduino Leonardo) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：D12 (PD6)（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D12 (PD6)**：复用/功能为 GPIO / A10 / PWM 按引脚图；电气与使用约束：通用数字 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D8 (PB4)**（GPIO / A8 / PCINT4）：数字/模拟复用；按 Leonardo 引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D14 (PB3)** 支持 MISO / GPIO；边界条件：ICSP 与 SPI MISO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（ATmega32U4）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **A6–A11 (PF7 / PD4 / PB4 / PB6 / PB5 / PB4 按型号)**（ADC6–ADC11 / GPIO）：部分仅模拟输入；Leonardo 排针引出 A0–A5，Micro 更多；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D16 (PB2)** 支持 MOSI / GPIO；边界条件：SPI MOSI；SPI 默认引脚与 UNO 不同（14–16）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D1 (PD3)**：复用/功能为 UART1 TXD / INT3 / GPIO；电气与使用约束：与 USB CDC Serial 区分；USB 烧录/调试用 Serial。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D4 (PD4)**（GPIO / A6（部分板卡）/ XCK1）：可作为数字/模拟输入（按板卡引出）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D7 (PE6)** 支持 GPIO / INT6 / PWM 按引脚图；边界条件：Leonardo D7 为普通数字/PWM 视核心定义；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Flash/PSRAM/存储占用（ATmega32U4）**：复用/功能为 32 KB Flash，2.5 KB SRAM，1 KB EEPROM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（ATmega32U4）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega32U4 (Arduino Leonardo)；5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；按 Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **USB D+/D-** 支持原生 USB 2.0 Full-Speed（内部 USB 专用引脚）；边界条件：无需 USB 转串口芯片；USB 枚举失败检查 16MHz 晶振、保险丝/BOOT 引导与驱动；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D12 (PD6) | GPIO / A10 / PWM 按引脚图 | 通用数字 IO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D8 (PB4) | GPIO / A8 / PCINT4 | 数字/模拟复用；按 Leonardo 引脚图 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D14 (PB3) | MISO / GPIO | ICSP 与 SPI MISO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（ATmega32U4） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| A6–A11 (PF7 / PD4 / PB4 / PB6 / PB5 / PB4 按型号) | ADC6–ADC11 / GPIO | 部分仅模拟输入；Leonardo 排针引出 A0–A5，Micro 更多 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D16 (PB2) | MOSI / GPIO | SPI MOSI；SPI 默认引脚与 UNO 不同（14–16） | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATmega32U4 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：D12 (PD6)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作 ATmega32U4 的「D12 (PD6)」检查单：硬件上先查 ATmega32U4 (Arduino Leonardo) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：通用数字 IO。
- 边界条件：数字/模拟复用；按 Leonardo 引脚图。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「D12 (PD6)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D12 (PD6)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-atmega32u4-pinout-006](./r01-atmega32u4-pinout-006.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：D13 (PC7)（ATmega32U4-AU](./r01-atmega32u4-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：D16 (PB2)（Arduino Micro](./r01-atmega32u4-pinout-006.md)
