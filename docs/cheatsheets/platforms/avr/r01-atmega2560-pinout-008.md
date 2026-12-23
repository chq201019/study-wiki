---
title: "ATmega2560 引脚映射速查表：D14–D19 (PJ0–PJ5)（ATmega2560-16AU）"
description: "ATmega2560 引脚映射速查表：D14–D19 (PJ0–PJ5)；适用 ATmega2560-16AU 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：D14–D19 (PJ0–PJ5)（ATmega2560-16AU）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560-16AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D14–D19 (PJ0–PJ5)**：复用/功能为 UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19）；电气与使用约束：Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D14–D19 (PJ0–PJ5)**（UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19））：Mega 有 4 路 UART；TX/RX 交叉连接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D38–D41 (PD2–PD7 按 Mega 引脚图)** 支持 GPIO / 部分 PWM；边界条件：Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D22–D29 (PA0–PA7)**：复用/功能为 GPIO / PCINT / 部分外部存储器总线；电气与使用约束：5V 逻辑；Arduino Mega 引脚映射需查引脚图；可作数字 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（ATmega2560）**（256 KB Flash，8 KB SRAM，4 KB EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **XTAL1/XTAL2** 支持 16MHz 晶振；边界条件：CKDIV8 fuse 默认可能 8 分频；晶振/负载电容；F_CPU=16000000UL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源/去耦**：复用/功能为 5V/VIN 7–12V/3V3 约 50mA/GND；电气与使用约束：USB 500mA 保险丝；外设大电流从 VIN 或独立 5V 供电共地；3V3 不可大电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **A0–A7 (PF0–PF7)**（ADC0–ADC7 / GPIO）：10-bit ADC；模拟输入 0–5V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **A8–A15 (PK0–PK7)** 支持 ADC8–ADC15 / PCINT / GPIO；边界条件：仅 Mega 引出；可用于数字 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D22–D49**：复用/功能为 GPIO / 部分 PWM / PCINT；电气与使用约束：Mega 大量数字口；PWM 在 D2–D13、D44–D46 等，查引脚图。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（ATmega2560）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（ATmega2560）** 支持 AVR 8-bit RISC，16 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D14–D19 (PJ0–PJ5) | UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19） | Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D14–D19 (PJ0–PJ5) | UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19） | Mega 有 4 路 UART；TX/RX 交叉连接 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D38–D41 (PD2–PD7 按 Mega 引脚图) | GPIO / 部分 PWM | Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D22–D29 (PA0–PA7) | GPIO / PCINT / 部分外部存储器总线 | 5V 逻辑；Arduino Mega 引脚映射需查引脚图；可作数字 IO | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ATmega2560） | 256 KB Flash，8 KB SRAM，4 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| XTAL1/XTAL2 | 16MHz 晶振 | CKDIV8 fuse 默认可能 8 分频；晶振/负载电容；F_CPU=16000000UL | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：D14–D19 (PJ0–PJ5)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega2560 的「D14–D19 (PJ0–PJ5)」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega2560-16AU 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认。
- 边界条件：Mega 有 4 路 UART；TX/RX 交叉连接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「D14–D19 (PJ0–PJ5)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D14–D19 (PJ0–PJ5)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega2560-pinout-009](./r01-atmega2560-pinout-009.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：下载与调试接口（ATmega2560）（ATmega256](./r01-atmega2560-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：D44–D46 (PL3–PL5 等)（Arduino M](./r01-atmega2560-pinout-009.md)
