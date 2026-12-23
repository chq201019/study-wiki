---
title: "ATtiny 引脚映射速查表：VCC / GND（ATtiny84）"
description: "ATtiny 引脚映射速查表：VCC / GND；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATtiny 引脚映射速查表：VCC / GND（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **VCC / GND**：复用/功能为 1.8–5.5V（频率随电压降额）；电气与使用约束：ATtiny85 @20MHz 需 4.5–5.5V；3.3V 下最高约 8–10MHz，查数据手册降额曲线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **VCC/GND/去耦**（1.8–5.5V（频率随电压降额））：0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UPDI（tinyAVR 1-series）** 支持单线 UPDI 编程/调试（ATtiny1614 等）；边界条件：UPDI 与 ISP 不同；仅需 VCC/GND/UPDI；旧 USBasp 不支持 UPDI；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **比较器 / 内部参考**：复用/功能为 ACSR 模拟比较器 / 1.1V 参考；电气与使用约束：比较器可唤醒；内部参考精度有限；输入共模范围查手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **看门狗 / 掉电检测**（WDTCSR / BODLEVEL）：低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PB4 (ATtiny85)** 支持 XTAL2 / CLKO / ADC2 / OC1B / PCINT4；边界条件：复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Fuse 位**：复用/功能为 CKDIV8、CKOUT、SUT、CKSEL、RSTDISBL、DWEN、SPIEN、BODLEVEL；电气与使用约束：新片默认 CKDIV8 可能 8 分频；烧录前先读 fuse 并备份。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（ATtiny）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATtiny85；1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；按 Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PB1 (ATtiny85)** 支持 MISO / DO / AIN1 / OC0B / OC1A / PCINT1；边界条件：PWM/ISP 复用；作 PWM 时注意 OC 通道；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC0–ADCx**：复用/功能为 10-bit ADC（通道按型号；ATtiny85 4 通道）；电气与使用约束：输入 0–VCC；参考电压可选；高阻信号需缓冲；未用引脚设高阻降功耗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USART TX/RX（ATtiny2313/1614）**（UART 发送/接收（ATtiny85 无硬件 UART，需软件串口））：硬件 UART 引脚按型号；3.3V/5V TTL；软件串口受中断影响；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash/PSRAM/存储占用（ATtiny）** 支持 512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| VCC / GND | 1.8–5.5V（频率随电压降额） | ATtiny85 @20MHz 需 4.5–5.5V；3.3V 下最高约 8–10MHz，查数据手册降额曲线 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| VCC/GND/去耦 | 1.8–5.5V（频率随电压降额） | 0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| UPDI（tinyAVR 1-series） | 单线 UPDI 编程/调试（ATtiny1614 等） | UPDI 与 ISP 不同；仅需 VCC/GND/UPDI；旧 USBasp 不支持 UPDI | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 比较器 / 内部参考 | ACSR 模拟比较器 / 1.1V 参考 | 比较器可唤醒；内部参考精度有限；输入共模范围查手册 | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| 看门狗 / 掉电检测 | WDTCSR / BODLEVEL | 低功耗看门狗唤醒；误烧 fuse 可能导致 ISP 失效；先备份 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |
| PB4 (ATtiny85) | XTAL2 / CLKO / ADC2 / OC1B / PCINT4 | 复位脚可配置为 GPIO（RSTDISBL），但会失去 ISP 下载，慎改 fuse | 按 ATtiny 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：VCC / GND；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 ATtiny84 上落实「VCC / GND」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：ATtiny85 @20MHz 需 4.5–5.5V；3.3V 下最高约 8–10MHz，查数据手册降额曲线。
- 边界条件：0.1uF 去耦靠近 VCC/GND；大电流负载独立供电；测低功耗断 LED/调试器。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「VCC / GND」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「VCC / GND」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-attiny-pinout-007](./r01-attiny-pinout-007.md)

---

**上一篇**：[ATtiny 引脚映射速查表：USI（ATtiny85）](./r01-attiny-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 引脚映射速查表：USART TX/RX（ATtiny2313/1614）（ATti](./r01-attiny-pinout-003.md)
