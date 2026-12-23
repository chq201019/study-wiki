---
title: "ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）（Pro Micro (ATmega32U4)）"
description: "ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）；适用 Pro Micro (ATmega32U4) 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Pro Micro (ATmega32U4) / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：低功耗/唤醒（ATmega32U4）（Pro Micro (ATmega32U4)）

> **适用型号/版本**：ATmega32U4（代表型号：Pro Micro (ATmega32U4)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Micro (ATmega32U4)（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（ATmega32U4）**：复用/功能为 5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D11 (PB7)**（PWM (OC0A/OC1C) / GPIO）：PWM；注意 Timer0 影响 millis；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **A0–A5 (PF7–PF4, PF1, PF0)** 支持 ADC0–ADC5 / GPIO；边界条件：10-bit ADC；A0–A5 可作数字 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D5 (PC6)**：复用/功能为 PWM / OC3A / GPIO；电气与使用约束：PWM 输出；注意 Timer 资源。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D0 (PD2)**（UART1 RXD / INT2 / GPIO）：5V 逻辑；Leonardo 硬件串口与 USB CDC 独立；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Fuse/Lock** 支持 ATmega32U4 熔丝与 bootloader 配置；边界条件：HWBE、BOOTRST、BOOTSZ 决定 USB 复位进入 bootloader 行为；改 fuse 前备份；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（ATmega32U4）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATmega32U4 (Arduino Leonardo)；5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；按 Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D8 (PB4)**（GPIO / A8 / PCINT4）：数字/模拟复用；按 Leonardo 引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D4 (PD4)** 支持 GPIO / A6（部分板卡）/ XCK1；边界条件：可作为数字/模拟输入（按板卡引出）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D10 (PB6)**：复用/功能为 PWM (OC1B) / GPIO；电气与使用约束：Timer1 PWM B。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **RESET / ICSP**（复位 / ISP 6-pin）：USB 烧录通过 Caterina bootloader；ICSP 仍可用 ISP 下载；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D6 (PD7)** 支持 PWM (OC4D) / GPIO；边界条件：PWM 输出；Timer4 用于 PWM；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（ATmega32U4） | 5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D11 (PB7) | PWM (OC0A/OC1C) / GPIO | PWM；注意 Timer0 影响 millis | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| A0–A5 (PF7–PF4, PF1, PF0) | ADC0–ADC5 / GPIO | 10-bit ADC；A0–A5 可作数字 IO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D5 (PC6) | PWM / OC3A / GPIO | PWM 输出；注意 Timer 资源 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D0 (PD2) | UART1 RXD / INT2 / GPIO | 5V 逻辑；Leonardo 硬件串口与 USB CDC 独立 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| Fuse/Lock | ATmega32U4 熔丝与 bootloader 配置 | HWBE、BOOTRST、BOOTSZ 决定 USB 复位进入 bootloader 行为；改 fuse 前备份 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（ATmega32U4）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega32U4 的「低功耗/唤醒（ATmega32U4）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Pro Micro (ATmega32U4) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：PWM；注意 Timer0 影响 millis。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（ATmega32U4）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（ATmega32U4）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega32u4-pinout-001](./r01-atmega32u4-pinout-001.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：D16 (PB2)（Arduino Micro](./r01-atmega32u4-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：D11 (PB7)（ATmega32U4-AU](./r01-atmega32u4-pinout-008.md)
