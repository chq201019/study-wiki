---
title: "ATtiny 引脚映射速查表：VCC/GND/去耦（ATtiny1614 (tinyAVR 1-series)）"
description: "ATtiny 引脚映射速查表：VCC/GND/去耦；适用 ATtiny1614 (tinyAVR 1-series) 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1614 (tinyAVR 1-series) / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATtiny 引脚映射速查表：VCC/GND/去耦（ATtiny1614 (tinyAVR 1-series)）

> **适用型号/版本**：ATtiny（代表型号：ATtiny1614 (tinyAVR 1-series)）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1614 (tinyAVR 1-series)（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **VCC/GND/去耦**：复用/功能为 1.8–5.5V（频率随电压降额）；电气与使用约束：0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（ATtiny）**（RESET / ISP: MOSI/MISO/SCK）：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PB0 (ATtiny85)** 支持 MOSI / DI / SDA / AIN0 / OC0A / PCINT0；边界条件：ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PA/PB 端口**：复用/功能为 DDRx / PORTx / PINx 寄存器；电气与使用约束：写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **看门狗 / 掉电检测**（WDTCSR / BODLEVEL）：低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Timer0 / Timer1 / Timer2** 支持 8-bit/16-bit 定时器/PWM（按型号；ATtiny85 无 Timer2）；边界条件：Timer0 8-bit fast PWM；Timer1 在 ATtiny85 上 8-bit 特殊；查 datasheet 寄存器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SPI MOSI/MISO/SCK**：复用/功能为 USI 或硬件 SPI（ATtiny1614 等）；电气与使用约束：ATtiny85 用 USI 模拟；ATtiny2313 有硬件 SPI/ UART；速率有限。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PA0–PA7 (ATtiny84/1614)**（GPIO / ADC / PWM / SPI / UART 按型号）：引脚复用查型号引脚图；tinyAVR 1-series 有事件系统与 UART；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC0–ADCx** 支持 10-bit ADC（通道按型号；ATtiny85 4 通道）；边界条件：输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（ATtiny）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **外部中断 INT0/PCINT**（INT0/PCINT（ATtiny85 引脚有限））：中断向量/引脚按型号；低功耗唤醒；ISR 简短；变量 volatile；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PB1 (ATtiny85)** 支持 MISO / DO / AIN1 / OC0B / OC1A / PCINT1；边界条件：PWM/ISP 复用；作 PWM 时注意 OC 通道；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| VCC/GND/去耦 | 1.8–5.5V（频率随电压降额） | 0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ATtiny） | RESET / ISP: MOSI/MISO/SCK | 记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB0 (ATtiny85) | MOSI / DI / SDA / AIN0 / OC0A / PCINT0 | ATtiny85 8-pin 复用密集；5V 逻辑；外部上拉/负载会影响 ISP | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PA/PB 端口 | DDRx / PORTx / PINx 寄存器 | 写 1 到 PINx 翻转输出；极小 RAM 注意栈溢出 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 看门狗 / 掉电检测 | WDTCSR / BODLEVEL | 低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| Timer0 / Timer1 / Timer2 | 8-bit/16-bit 定时器/PWM（按型号；ATtiny85 无 Timer2） | Timer0 8-bit fast PWM；Timer1 在 ATtiny85 上 8-bit 特殊；查 datasheet 寄存器 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：VCC/GND/去耦；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATtiny 项目评审时，可按「VCC/GND/去耦」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATtiny1614 (tinyAVR 1-series) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器。
- 边界条件：记录 ATtiny 下载/调试引脚、电平与工具链（Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTi）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「VCC/GND/去耦」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「VCC/GND/去耦」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-attiny-pinout-011](./r01-attiny-pinout-011.md)

---

**上一篇**：[ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）（ATti](./r01-attiny-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：下载与调试接口（ATtiny）（ATtiny13A](./r01-attiny-pinout-005.md)
