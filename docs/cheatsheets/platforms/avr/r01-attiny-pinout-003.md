---
title: "ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）（ATtiny2313）"
description: "ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）；适用 ATtiny2313 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny2313 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）（ATtiny2313）

> **适用型号/版本**：ATtiny（代表型号：ATtiny2313）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny2313（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USART TX/RX（ATtiny2313/1614）**：复用/功能为 UART 发送/接收（ATtiny85 无硬件 UART，需软件串口）；电气与使用约束：硬件 UART 引脚按型号；3.3V/5V TTL；软件串口受中断影响。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Timer0/Timer1**（OC0A/OC0B、OC1A/OC1B PWM；Timer2（ATtiny85 无 Timer2））：Timer0 8-bit fast PWM；Timer1 8-bit 用于高分辨率/双通道；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PA/PB 端口** 支持 DDRx / PORTx / PINx 寄存器；边界条件：写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB0 (ATtiny85)**：复用/功能为 MOSI / DI / SDA / AIN0 / OC0A / PCINT0；电气与使用约束：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **比较器 / 内部参考**（ACSR 模拟比较器 / 1.1V 参考）：比较器可唤醒；内部参考精度有限；输入共模范围查手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **引脚分配与 strapping 检查（ATtiny）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **USI**：复用/功能为 Universal Serial Interface（SPI/I2C 可复用）；电气与使用约束：ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（ATtiny）**（512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB5 (ATtiny85)** 支持 RESET / ADC0 / dW / PCINT5；边界条件：RESET 低有效；作 ADC0 时需烧 RSTDISBL 且需高压编程器恢复；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（ATtiny）**：复用/功能为 AVR 8-bit RISC 1–20 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PA0–PA7 (ATtiny84/1614)**（GPIO / ADC / PWM / SPI / UART 按型号）：引脚复用查型号引脚图；tinyAVR 1-series 有事件系统与 UART；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（ATtiny）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| USART TX/RX（ATtiny2313/1614） | UART 发送/接收（ATtiny85 无硬件 UART，需软件串口） | 硬件 UART 引脚按型号；3.3V/5V TTL；软件串口受中断影响 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Timer0/Timer1 | OC0A/OC0B、OC1A/OC1B PWM；Timer2（ATtiny85 无 Timer2） | Timer0 8-bit fast PWM；Timer1 8-bit 用于高分辨率/双通道 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PA/PB 端口 | DDRx / PORTx / PINx 寄存器 | 写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB0 (ATtiny85) | MOSI / DI / SDA / AIN0 / OC0A / PCINT0 | ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 比较器 / 内部参考 | ACSR 模拟比较器 / 1.1V 参考 | 比较器可唤醒；内部参考精度有限；输入共模范围查手册 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATtiny） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：USART TX/RX（ATtiny2313/1614）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATtiny 的「USART TX/RX（ATtiny2313/1614）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATtiny2313 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：硬件 UART 引脚按型号；3.3V/5V TTL；软件串口受中断影响。
- 边界条件：Timer0 8-bit fast PWM；Timer1 8-bit 用于高分辨率/双通道。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「USART TX/RX（ATtiny2313/1614）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USART TX/RX（ATtiny2313/1614）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-attiny-pinout-009](./r01-attiny-pinout-009.md)

---

**上一篇**：[ATtiny 引脚映射速查表：VCC / GND（ATtiny84）](./r01-attiny-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：VCC/GND/去耦（ATtiny1614 (tinyAVR 1](./r01-attiny-pinout-004.md)
