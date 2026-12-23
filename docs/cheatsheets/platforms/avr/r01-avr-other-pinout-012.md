---
title: "其他 AVR 引脚映射速查表：ATmega1284P 双 UART/SPI/I2C（ATmega1284P）"
description: "其他 AVR 引脚映射速查表：ATmega1284P 双 UART/SPI/I2C；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：ATmega1284P 双 UART/SPI/I2C（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ATmega1284P 双 UART/SPI/I2C**：复用/功能为 UART0/UART1、SPI、TWI 多外设；电气与使用约束：引脚复用按端口；5V 逻辑；3.3V 模块需电平转换；Arduino/MegaCoreX 支持。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（其他 AVR）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PH / PJ / PK 端口** 支持 GPIO / 更多外设（ATmega2560/1284P 等）；边界条件：封装引脚数决定引出端口；画板前查封装 pinout；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **XTAL1/XTAL2**：复用/功能为外部晶振或内部振荡器；电气与使用约束：megaAVR 0 系列可配内部 16/20MHz 振荡器；fuse 与时钟配置影响 UART 波特率。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（其他 AVR）**（16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **TWI/SPI/USART** 支持经典 AVR 外设或 megaAVR 0 系列新命名；边界条件：跨到 megaAVR 0 系列时 TWI 寄存器变为 TWIn.MADDR/MDATA/MCTRLA 等结构体访问；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（其他 AVR）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（其他 AVR）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC** 支持 10-bit/12-bit SAR ADC（按型号）；边界条件：输入阻抗、参考电压与采样时间影响精度；未用引脚可设 DIDR 降低功耗；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ATmega1284P 外部总线**：复用/功能为 PA/PB/PC/PD 端口 + 外部存储器总线（A0–A15/D0–D7）；电气与使用约束：使用外部 SRAM/总线时相关引脚不可普通 GPIO；5V 逻辑；总线时序配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（其他 AVR）**（UART TX=PB0 (USART0_TX)、RX=PB1 (USART0_RX)；I2C SDA=PA2 (TWI0_SDA)、SCL=PA3 (TWI0_SCL)；SPI MOSI=PE0 (SPI0_MOSI)、SCK=PE3 (SPI0_SCK)）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **其他 AVR 供电/电平** 支持 5V 逻辑常见（3.3V 型号 8MHz）；VCC/AVCC/GND；边界条件：AVCC 经 LC 滤波；3.3V 外设电平转换；大电流负载 MOSFET/三极管；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ATmega1284P 双 UART/SPI/I2C | UART0/UART1、SPI、TWI 多外设 | 引脚复用按端口；5V 逻辑；3.3V 模块需电平转换；Arduino/MegaCoreX 支持 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（其他 AVR） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PH / PJ / PK 端口 | GPIO / 更多外设（ATmega2560/1284P 等） | 封装引脚数决定引出端口；画板前查封装 pinout | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| XTAL1/XTAL2 | 外部晶振或内部振荡器 | megaAVR 0 系列可配内部 16/20MHz 振荡器；fuse 与时钟配置影响 UART 波特率 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（其他 AVR） | 16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| TWI/SPI/USART | 经典 AVR 外设或 megaAVR 0 系列新命名 | 跨到 megaAVR 0 系列时 TWI 寄存器变为 TWIn.MADDR/MDATA/MCTRLA 等结构体访问 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ATmega1284P 双 UART/SPI/I2C；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦其他 AVR 的「ATmega1284P 双 UART/SPI/I2C」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega1284P 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：引脚复用按端口；5V 逻辑；3.3V 模块需电平转换；Arduino/MegaCoreX 支持。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「ATmega1284P 双 UART/SPI/I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ATmega1284P 双 UART/SPI/I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-other-pinout-001](./r01-avr-other-pinout-001.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega16/32](./r01-avr-other-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：PH / PJ / PK 端口（ATmega4809 (megaA](./r01-avr-other-pinout-013.md)
