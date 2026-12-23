---
title: "ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)（Arduino Mega 2560 PRO）"
description: "ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 PRO / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D38–D41 (PD2–PD7 按 Mega 引脚图)**：复用/功能为 GPIO / 部分 PWM；电气与使用约束：Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D2–D3 (PE4/PE5)**（INT4/INT5（按 Mega 引脚图）；PWM 无）：Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D20–D21 (PD1/PD0)** 支持 I2C SDA/SCL / INT1/INT0；边界条件：I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **端口映射**：复用/功能为 Arduino 数字脚到 AVR 端口无固定连续规律；电气与使用约束：写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（ATmega2560）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D0–D1 (PE0/PE1)** 支持 UART0 RX0/TX0；边界条件：5V 逻辑；Mega 默认 USB 串口走 UART0；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D14–D19 (PJ0–PJ5)**：复用/功能为 UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19）；电气与使用约束：Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D4–D7 (PG5/PG6 按引脚图)**（GPIO / PWM（D4–D7 部分））：Mega 引脚映射与 UNO 不同，使用引脚图核对端口；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **5V / 3V3 / VIN / GND** 支持电源；边界条件：USB 500mA 保险丝；外部电源 VIN 7–12V；3V3 仅约 50mA；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Flash/PSRAM/存储占用（ATmega2560）**：复用/功能为 256 KB Flash，8 KB SRAM，4 KB EEPROM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（ATmega2560）**（RESET / ICSP 6-pin）：记录 ATmega2560 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D22–D49** 支持 GPIO / 部分 PWM / PCINT；边界条件：Mega 大量数字口；PWM 在 D2–D13、D44–D46 等，查引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D38–D41 (PD2–PD7 按 Mega 引脚图) | GPIO / 部分 PWM | Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D2–D3 (PE4/PE5) | INT4/INT5（按 Mega 引脚图）；PWM 无 | Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D20–D21 (PD1/PD0) | I2C SDA/SCL / INT1/INT0 | I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 端口映射 | Arduino 数字脚到 AVR 端口无固定连续规律 | 写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATmega2560） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D0–D1 (PE0/PE1) | UART0 RX0/TX0 | 5V 逻辑；Mega 默认 USB 串口走 UART0 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATmega2560 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：D38–D41 (PD2–PD7 按 Mega 引脚图)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega2560「D38–D41 (PD2–PD7 按 Mega 引脚图)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Arduino Mega 2560 PRO 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表。
- 边界条件：Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「D38–D41 (PD2–PD7 按 Mega 引脚图)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D38–D41 (PD2–PD7 按 Mega 引脚图)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega2560 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-atmega2560-pinout-008](./r01-atmega2560-pinout-008.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)（AT](./r01-atmega2560-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）（ATmega2](./r01-atmega2560-pinout-004.md)
