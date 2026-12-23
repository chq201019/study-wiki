---
title: "ATmega32U4 引脚映射速查表：引脚分配与 strapping 检查（ATmega32U4）（ATmega32U4 (Arduino Leonardo)）"
description: "ATmega32U4 引脚映射速查表：引脚分配与 strapping 检查（ATmega32U4）；适用 ATmega32U4 (Arduino Leonardo) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega32U4 引脚映射速查表：引脚分配与 strapping 检查（ATmega32U4）（ATmega32U4 (Arduino Leonardo)）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4 (Arduino Leonardo)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4 (Arduino Leonardo)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（ATmega32U4）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATmega32U4 (Arduino Leonardo)；5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；按 Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **A0–A5 (PF7–PF4, PF1, PF0)**（ADC0–ADC5 / GPIO）：10-bit ADC；A0–A5 可作数字 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D5 (PC6)** 支持 PWM / OC3A / GPIO；边界条件：PWM 输出；注意 Timer 资源；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D4 (PD4)**：复用/功能为 GPIO / A6（部分板卡）/ XCK1；电气与使用约束：可作为数字/模拟输入（按板卡引出）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D16 (PB2)**（MOSI / GPIO）：SPI MOSI；SPI 默认引脚与 UNO 不同（14–16）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（ATmega32U4）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D11 (PB7)**：复用/功能为 PWM (OC0A/OC1C) / GPIO；电气与使用约束：PWM；注意 Timer0 影响 millis。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D10 (PB6)**（PWM (OC1B) / GPIO）：Timer1 PWM B；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D7 (PE6)** 支持 GPIO / INT6 / PWM 按引脚图；边界条件：Leonardo D7 为普通数字/PWM 视核心定义；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（ATmega32U4）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（ATmega32U4）**（UART TX=D1 (PD3/TXD1)、RX=D0 (PD2/RXD1)；I2C SDA=D2 (PD1/SDA)、SCL=D3 (PD0/SCL)；SPI MOSI=D16 (PB2/MOSI)、SCK=D15 (PB1/SCK)）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D12 (PD6)** 支持 GPIO / A10 / PWM 按引脚图；边界条件：通用数字 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（ATmega32U4） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega32U4 (Arduino Leonardo)；5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；按 Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| A0–A5 (PF7–PF4, PF1, PF0) | ADC0–ADC5 / GPIO | 10-bit ADC；A0–A5 可作数字 IO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D5 (PC6) | PWM / OC3A / GPIO | PWM 输出；注意 Timer 资源 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D4 (PD4) | GPIO / A6（部分板卡）/ XCK1 | 可作为数字/模拟输入（按板卡引出） | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D16 (PB2) | MOSI / GPIO | SPI MOSI；SPI 默认引脚与 UNO 不同（14–16） | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ATmega32U4） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：引脚分配与 strapping 检查（ATmega32U4）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATmega32U4 的「引脚分配与 strapping 检查（ATmega32U4）」问题时，先对照本表确认 ATmega32U4 (Arduino Leonardo) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：适用 ATmega32U4 (Arduino Leonardo)；5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；按 Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：10-bit ADC；A0–A5 可作数字 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（ATmega32U4）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（ATmega32U4）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ATmega32U4 外设/寄存器速查表：跨平台时钟树（ATmega32U4-AU ·](./r01-atmega32u4-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）（Arduino Mi](./r01-atmega32u4-pinout-002.md)
