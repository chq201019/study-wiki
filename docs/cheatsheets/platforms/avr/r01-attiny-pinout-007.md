---
title: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny84）"
description: "ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PB0–PB7（ATtiny2313/1614）**：复用/功能为 GPIO / UART / SPI / I2C / PWM（按型号）；电气与使用约束：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC**（ADC0–ADC3（ATtiny85）/ ADC 通道按型号）：10-bit ADC；参考电压 VCC/内部 1.1V；采样保持需足够时间；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Fuse 位** 支持 CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL；边界条件：新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA0–PA7 (ATtiny84/1614)**：复用/功能为 GPIO / ADC / PWM / SPI / UART 按型号；电气与使用约束：引脚复用查型号引脚图；tinyAVR 1-series 有事件系统与 UART。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（ATtiny）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（ATtiny）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（ATtiny）**：复用/功能为 UART TX=PB2（软件串口）、RX=PB1（软件串口）；I2C SDA=PB0 (SDA/MOSI)、SCL=PB2 (SCL/SCK)；SPI MOSI=PB0、SCK=PB2；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **VCC / GND**（1.8–5.5V（频率随电压降额））：ATtiny85 @20MHz 需 4.5–5.5V；3.3V 下最高约 8–10MHz，查数据手册降额曲线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **SPI MOSI/MISO/SCK** 支持 USI 或硬件 SPI（ATtiny1614 等）；边界条件：ATtiny85 用 USI 模拟；ATtiny2313 有硬件 SPI/ UART；速率有限；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（ATtiny）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（ATtiny）**（1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB5 (ATtiny85)** 支持 RESET / ADC0 / dW / PCINT5；边界条件：RESET 低有效；作 ADC0 时需烧 RSTDISBL 且需高压编程器恢复；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PB0–PB7（ATtiny2313/1614） | GPIO / UART / SPI / I2C / PWM（按型号） | 引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| ADC | ADC0–ADC3（ATtiny85）/ ADC 通道按型号 | 10-bit ADC；参考电压 VCC/内部 1.1V；采样保持需足够时间 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Fuse 位 | CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL | 新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 (ATtiny84/1614) | GPIO / ADC / PWM / SPI / UART 按型号 | 引脚复用查型号引脚图；tinyAVR 1-series 有事件系统与 UART | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ATtiny） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ATtiny） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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

把本表与相邻的引脚映射/外设/错误码表配合使用：ATtiny 的「PB0–PB7（ATtiny2313/1614）」往往牵涉时钟、复用与电平三处约束，ATtiny84 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：引脚复用密集；3.3V/5V 按型号；外接负载注意 ISP 引脚。
- 边界条件：10-bit ADC；参考电压 VCC/内部 1.1V；采样保持需足够时间。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PB0–PB7（ATtiny2313/1614）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-attiny-pinout-006](./r01-attiny-pinout-006.md)

---

**上一篇**：[ATtiny 引脚映射速查表：PB0 (ATtiny85)（ATtiny85](./r01-attiny-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：PB0–PB7（ATtiny2313/1614）（ATtiny23](./r01-attiny-pinout-008.md)
