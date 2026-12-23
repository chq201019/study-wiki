---
title: "ATmega328P 引脚映射速查表：电源与去耦（ATmega328P）（ATmega328PB）"
description: "ATmega328P 引脚映射速查表：电源与去耦（ATmega328P）；适用 ATmega328PB 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328PB / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：电源与去耦（ATmega328P）（ATmega328PB）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328PB）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328PB（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（ATmega328P）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **A0 (PC0)**（ADC0 / PCINT8 / GPIO）：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D10 (PB2)** 支持 OC1B / PWM / SS / PCINT2；边界条件：SPI 从机片选（UNO 作主机时可作普通/PWM，注意从机模式冲突）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D12 (PB4)**：复用/功能为 MISO / PCINT4 / GPIO；电气与使用约束：SPI MISO；ISP 共用；可作数字输入/输出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D9 (PB1)**（OC1A / PWM / PCINT1）：16-bit Timer1 PWM，舵机常用 50Hz；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D1 (PD1)** 支持 UART0 TXD / PCINT17 / GPIO；边界条件：5V 逻辑；串口下载和 Serial.print 共用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **A6 (ADC6)**：复用/功能为 ADC6（仅模拟输入，TQFP-32 封装引出）；电气与使用约束：UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（ATmega328P）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（ATmega328P）** 支持 32 KB Flash，2 KB SRAM，1 KB EEPROM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D7 (PD7)**：复用/功能为 GPIO / AIN1 / PCINT23；电气与使用约束：通用数字 IO；无 PWM。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **5V / 3V3 / VIN / GND**（电源）：UNO 可 5V 或 USB 供电；3V3 由板载 LDO 约 50mA，外设大电流从 5V 取电并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D2 (PD2)** 支持 INT0 / PCINT18 / GPIO；边界条件：外部中断 0；可用 attachInterrupt(digitalPinToInterrupt(2),...)；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（ATmega328P） | VDD/GND/VDDA/IO 电压域与去耦 | 5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A0 (PC0) | ADC0 / PCINT8 / GPIO | 10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板） | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D10 (PB2) | OC1B / PWM / SS / PCINT2 | SPI 从机片选（UNO 作主机时可作普通/PWM，注意从机模式冲突） | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D12 (PB4) | MISO / PCINT4 / GPIO | SPI MISO；ISP 共用；可作数字输入/输出 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D9 (PB1) | OC1A / PWM / PCINT1 | 16-bit Timer1 PWM，舵机常用 50Hz | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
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
    // 备注：电源与去耦（ATmega328P）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega328P 的「电源与去耦（ATmega328P）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega328PB 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（ATmega328P）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（ATmega328P）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-009](./r01-atmega328p-pinout-009.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：电气与驱动能力（ATmega328P）（Pro Mini](./r01-atmega328p-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）（ATmega328](./r01-atmega328p-pinout-017.md)
