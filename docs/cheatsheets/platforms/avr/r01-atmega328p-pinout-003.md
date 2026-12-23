---
title: "ATmega328P 引脚映射速查表：D4 (PD4)（Pro Mini 3.3V/5V）"
description: "ATmega328P 引脚映射速查表：D4 (PD4)；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：D4 (PD4)（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D4 (PD4)**：复用/功能为 GPIO / PCINT20 / T0（外部计数）；电气与使用约束：通用数字 IO；无 PWM。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（ATmega328P）**（RESET / ISP: MOSI/MISO/SCK）：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D12 (PB4)** 支持 MISO / PCINT4 / GPIO；边界条件：SPI MISO；ISP 共用；可作数字输入/输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（ATmega328P）**：复用/功能为 32 KB Flash，2 KB SRAM，1 KB EEPROM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **A0 (PC0)**（ADC0 / PCINT8 / GPIO）：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D1 (PD1)** 支持 UART0 TXD / PCINT17 / GPIO；边界条件：5V 逻辑；串口下载和 Serial.print 共用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电气与驱动能力（ATmega328P）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **XTAL1 / XTAL2**（16MHz 晶振（或陶瓷谐振器））：使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **A5 (PC5)** 支持 ADC5 / SCL / PCINT13；边界条件：I2C SCL；5V 逻辑，3.3V 模块需电平转换/确认耐压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **A3 (PC3)**：复用/功能为 ADC3 / PCINT11；电气与使用约束：模拟输入；可用作数字 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源与去耦（ATmega328P）**（VDD/GND/VDDA/IO 电压域与去耦）：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RESET / ICSP** 支持复位（低有效）/ ISP 编程接口；边界条件：RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D4 (PD4) | GPIO / PCINT20 / T0（外部计数） | 通用数字 IO；无 PWM | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ATmega328P） | RESET / ISP: MOSI/MISO/SCK | 记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D12 (PB4) | MISO / PCINT4 / GPIO | SPI MISO；ISP 共用；可作数字输入/输出 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ATmega328P） | 32 KB Flash，2 KB SRAM，1 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A0 (PC0) | ADC0 / PCINT8 / GPIO | 10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板） | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D1 (PD1) | UART0 TXD / PCINT17 / GPIO | 5V 逻辑；串口下载和 Serial.print 共用 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：D4 (PD4)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega328P「D4 (PD4)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Pro Mini 3.3V/5V 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：通用数字 IO；无 PWM。
- 边界条件：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「D4 (PD4)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D4 (PD4)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-atmega328p-pinout-016](./r01-atmega328p-pinout-016.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：串口/总线默认引脚（ATmega328P）（ATmega3](./r01-atmega328p-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：A3 (PC3)（ATmega328PB](./r01-atmega328p-pinout-004.md)
