---
title: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny2313）"
description: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）；适用 ATtiny2313 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny2313）

> **适用型号/版本**：ATtiny（代表型号：ATtiny2313）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny2313（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0–PB7（ATtiny2313/1614）**：复用/功能为 GPIO / UART / SPI / I2C / PWM（按型号）；电气与使用约束：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **比较器 / 内部参考**（ACSR 模拟比较器 / 1.1V 参考）：比较器可唤醒；内部参考精度有限；输入共模范围查手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB3 (ATtiny85)** 支持 XTAL1 / CLKI / ADC3 / OC1B / PCINT3；边界条件：外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **串口/总线默认引脚（ATtiny）**：复用/功能为 UART TX=PB2（软件串口）、RX=PB1（软件串口）；I2C SDA=PB0 (SDA/MOSI)、SCL=PB2 (SCL/SCK)；SPI MOSI=PB0、SCK=PB2；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（ATtiny）**（AVR 8-bit RISC 1–20 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **USI** 支持 Universal Serial Interface（SPI/I2C 可复用）；边界条件：ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（ATtiny）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（ATtiny）**（1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **USART TX/RX（ATtiny2313/1614）** 支持 UART 发送/接收（ATtiny85 无硬件 UART，需软件串口）；边界条件：硬件 UART 引脚按型号；3.3V/5V TTL；软件串口受中断影响；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PB0 (ATtiny85)**：复用/功能为 MOSI / DI / SDA / AIN0 / OC0A / PCINT0；电气与使用约束：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PB2 (ATtiny85)**（SCK / USCK / SCL / ADC1 / T0 / INT0 / PCINT2）：I2C 软件 SCL/SPI SCK；5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash/PSRAM/存储占用（ATtiny）** 支持 512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0–PB7（ATtiny2313/1614） | GPIO / UART / SPI / I2C / PWM（按型号） | 引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 比较器 / 内部参考 | ACSR 模拟比较器 / 1.1V 参考 | 比较器可唤醒；内部参考精度有限；输入共模范围查手册 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB3 (ATtiny85) | XTAL1 / CLKI / ADC3 / OC1B / PCINT3 | 外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ATtiny） | UART TX=PB2（软件串口）、RX=PB1（软件串口）；I2C SDA=PB0 (SDA/MOSI)、SCL=PB2 (SCL/SCK)；SPI MOSI=PB0、SCK=PB2 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ATtiny） | AVR 8-bit RISC 1–20 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| USI | Universal Serial Interface（SPI/I2C 可复用） | ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PB0–PB7（ATtiny2313/1614）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于 ATtiny 的「PB0–PB7（ATtiny2313/1614）」核对：先确认供电/共地与 ATtiny2313 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。
- 边界条件：比较器可唤醒；内部参考精度有限；输入共模范围查手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「PB0–PB7（ATtiny2313/1614）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PB0–PB7（ATtiny2313/1614）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny84](./r01-attiny-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：PA/PB 端口（ATtiny1614 (tinyAVR 1-se](./r01-attiny-pinout-009.md)
