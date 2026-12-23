---
title: "其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega32A）"
description: "其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）；适用 ATmega32A 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega32A / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega32A）

> **适用型号/版本**：其他 AVR（代表型号：ATmega32A）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32A（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（其他 AVR）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（其他 AVR）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Fuse / 配置位** 支持按型号：CKDIV8、BOOTRST、BODLEVEL、OSCCFG、UPDI 等；边界条件：不同系列 fuse 定义不同；改之前备份并核对 datasheet；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **UPDI / PDI / ISP**：复用/功能为编程接口按系列不同；电气与使用约束：megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA0–PA7**（GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射））：5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **下载与调试接口（其他 AVR）** 支持 RESET / UPDI（megaAVR 0 系列）；边界条件：记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ATmega1284P 外部总线**：复用/功能为 PA/PB/PC/PD 端口 + 外部存储器总线（A0–A15/D0–D7）；电气与使用约束：使用外部 SRAM/总线时相关引脚不可普通 GPIO；5V 逻辑；总线时序配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（其他 AVR）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PG0–PG7** 支持 GPIO / 外部存储器控制（ATmega1284P 等）；边界条件：使用外部 SRAM/总线时引脚不可作普通 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（其他 AVR）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ATmega16/32 JTAG**（JTAG 接口（TCK/TMS/TDO/TDI）+ GPIO 复用）：JTAG 使能熔丝/调试；JTAG 引脚可作 GPIO 但调试时占用；5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PC0–PC7** 支持 GPIO / I2C / JTAG 按型号；边界条件：ATmega1284P 等有外部存储器总线复用，注意地址/数据线占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（其他 AVR） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（其他 AVR） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Fuse / 配置位 | 按型号：CKDIV8、BOOTRST、BODLEVEL、OSCCFG、UPDI 等 | 不同系列 fuse 定义不同；改之前备份并核对 datasheet | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| UPDI / PDI / ISP | 编程接口按系列不同 | megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 | GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射） | 5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（其他 AVR） | RESET / UPDI（megaAVR 0 系列） | 记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：电气与驱动能力（其他 AVR）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于其他 AVR 的「电气与驱动能力（其他 AVR）」核对：先确认供电/共地与 ATmega32A 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（其他 AVR）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（其他 AVR）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-avr-other-pinout-008](./r01-avr-other-pinout-008.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：PC0–PC7（ATmega4809 (megaAVR 0-ser](./r01-avr-other-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：ATmega4809 定时器 TCA/TCB/TCD（AT90US](./r01-avr-other-pinout-010.md)
