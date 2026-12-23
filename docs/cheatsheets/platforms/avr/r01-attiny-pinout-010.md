---
title: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny13A）"
description: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）；适用 ATtiny13A 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny13A / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny13A）

> **适用型号/版本**：ATtiny（代表型号：ATtiny13A）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny13A（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0–PB7（ATtiny2313/1614）**：复用/功能为 GPIO / UART / SPI / I2C / PWM（按型号）；电气与使用约束：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（ATtiny）**（VDD/GND/VDDA/IO 电压域与去耦）：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **看门狗 / 掉电检测** 支持 WDTCSR / BODLEVEL；边界条件：低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PB3 (ATtiny85)**：复用/功能为 XTAL1 / CLKI / ADC3 / OC1B / PCINT3；电气与使用约束：外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Fuse 位**（CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL）：新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **USI** 支持 Universal Serial Interface（SPI/I2C 可复用）；边界条件：ATtiny85 无独立 SPI/TWI 外设，用 USI 或软件模拟；时钟/数据线按型号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PA0–PA7（ATtiny84/1614）**：复用/功能为 GPIO / ADC / PWM / USI / UART（按型号）；电气与使用约束：不同 ATtiny 型号端口差异大；查具体型号 pinout；tinyAVR 1-series 有额外外设。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PB5 (ATtiny85)**（RESET / ADC0 / dW / PCINT5）：RESET 低有效；作 ADC0 时需烧 RSTDISBL 且需高压编程器恢复；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB0 (ATtiny85)** 支持 MOSI / DI / SDA / AIN0 / OC0A / PCINT0；边界条件：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（ATtiny）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **I2C SDA/SCL**（USI 或软件 I2C（ATtiny85：PB0/PB2））：需 4.7kΩ 上拉到逻辑电压；ATtiny84/85 常用 USI 实现 TWI；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **外部中断 INT0/PCINT** 支持 INT0/PCINT（ATtiny85 引脚有限）；边界条件：中断向量/引脚按型号；低功耗唤醒；ISR 简短；变量 volatile；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0–PB7（ATtiny2313/1614） | GPIO / UART / SPI / I2C / PWM（按型号） | 引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ATtiny） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 看门狗 / 掉电检测 | WDTCSR / BODLEVEL | 低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB3 (ATtiny85) | XTAL1 / CLKI / ADC3 / OC1B / PCINT3 | 外接晶振时不可作 GPIO；内部 8MHz RC 可省晶振 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Fuse 位 | CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL | 新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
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

在 ATtiny13A 上落实「PB0–PB7（ATtiny2313/1614）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。
- 边界条件：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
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
- [相关速查表：引脚映射 / r01-attiny-pinout-002](./r01-attiny-pinout-002.md)

---

**上一篇**：[ATtiny 引脚映射速查表：PA/PB 端口（ATtiny1614 (tinyAVR 1-se](./r01-attiny-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：ADC/模拟输入（ATtiny）（ATtiny85](./r01-attiny-pinout-011.md)
