---
title: "ATmega328P 引脚映射速查表：低功耗/唤醒（ATmega328P）（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 引脚映射速查表：低功耗/唤醒（ATmega328P）；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：低功耗/唤醒（ATmega328P）（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（ATmega328P）**：复用/功能为 5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D7 (PD7)**（GPIO / AIN1 / PCINT23）：通用数字 IO；无 PWM；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D11 (PB3)** 支持 OC2A / PWM / MOSI / PCINT3；边界条件：SPI MOSI；烧录 ISP 时共用，外接模块可能影响 ISP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **A0 (PC0)**：复用/功能为 ADC0 / PCINT8 / GPIO；电气与使用约束：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D9 (PB1)**（OC1A / PWM / PCINT1）：16-bit Timer1 PWM，舵机常用 50Hz；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **引脚分配与 strapping 检查（ATmega328P）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ATmega328P-PU (Arduino UNO R3)；5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；按 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **XTAL1 / XTAL2**：复用/功能为 16MHz 晶振（或陶瓷谐振器）；电气与使用约束：使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **5V / 3V3 / VIN / GND**（电源）：UNO 可 5V 或 USB 供电；3V3 由板载 LDO 约 50mA，外设大电流从 5V 取电并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ATmega328P）** 支持 AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D2 (PD2)**：复用/功能为 INT0 / PCINT18 / GPIO；电气与使用约束：外部中断 0；可用 attachInterrupt(digitalPinToInterrupt(2),...)。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（ATmega328P）**（32 KB Flash，2 KB SRAM，1 KB EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D12 (PB4)** 支持 MISO / PCINT4 / GPIO；边界条件：SPI MISO；ISP 共用；可作数字输入/输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（ATmega328P） | 5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D7 (PD7) | GPIO / AIN1 / PCINT23 | 通用数字 IO；无 PWM | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D11 (PB3) | OC2A / PWM / MOSI / PCINT3 | SPI MOSI；烧录 ISP 时共用，外接模块可能影响 ISP | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A0 (PC0) | ADC0 / PCINT8 / GPIO | 10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板） | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D9 (PB1) | OC1A / PWM / PCINT1 | 16-bit Timer1 PWM，舵机常用 50Hz | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATmega328P） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega328P-PU (Arduino UNO R3)；5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；按 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（ATmega328P）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「低功耗/唤醒（ATmega328P）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P-PU (Arduino UNO R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：通用数字 IO；无 PWM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（ATmega328P）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（ATmega328P）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-012](./r01-atmega328p-pinout-012.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：模拟外设/内部资源（ATmega328P-AU (Ar](./r01-atmega328p-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：串口/总线默认引脚（ATmega328P）（ATmega3](./r01-atmega328p-pinout-002.md)
