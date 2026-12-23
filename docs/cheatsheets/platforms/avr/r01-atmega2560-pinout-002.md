---
title: "ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)（ATmega2560-16AU）"
description: "ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)；适用 ATmega2560-16AU 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)（ATmega2560-16AU）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560-16AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D8–D13 (PH4–PH6/PB4–PB7 等)**：复用/功能为 PWM / GPIO；电气与使用约束：D13 板载 LED + SCK；具体端口以 Arduino Mega 引脚图为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D0–D1 (PE0/PE1)**（UART0 RX0/TX0）：5V 逻辑；Mega 默认 USB 串口走 UART0；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **XTAL1/XTAL2** 支持 16MHz 晶振；边界条件：CKDIV8 fuse 默认可能 8 分频；晶振/负载电容；F_CPU=16000000UL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D50–D53 (PB3–PB0)**：复用/功能为 SPI MISO/MOSI/SCK/SS；电气与使用约束：ICSP 共用；片选常用 D53 或自定义；长线降频。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **USB 接口（ATmega16U2）**（USB 转串口（独立 MCU））：驱动/固件问题先查 16U2；主 MCU 通过 UART0 D0/D1 通信；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（ATmega2560）** 支持 256 KB Flash，8 KB SRAM，4 KB EEPROM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ATmega2560 熔丝/bootloader**：复用/功能为 BOOTSZ/BOOTRST/CKDIV8/SPIEN；STK500 bootloader；电气与使用约束：修改 fuse/重烧 bootloader 前备份；用 USBasp/Arduino as ISP；波特率匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D30–D37 (PC0–PC7)**（GPIO / PCINT）：通用数字 IO；驱动大电流负载用 MOSFET/三极管；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ATmega2560）** 支持 AVR 8-bit RISC，16 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D38–D41 (PD2–PD7 按 Mega 引脚图)**：复用/功能为 GPIO / 部分 PWM；电气与使用约束：Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **D22–D49**（GPIO / 部分 PWM / PCINT）：Mega 大量数字口；PWM 在 D2–D13、D44–D46 等，查引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D2–D3 (PE4/PE5)** 支持 INT4/INT5（按 Mega 引脚图）；PWM 无；边界条件：Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D8–D13 (PH4–PH6/PB4–PB7 等) | PWM / GPIO | D13 板载 LED + SCK；具体端口以 Arduino Mega 引脚图为准 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D0–D1 (PE0/PE1) | UART0 RX0/TX0 | 5V 逻辑；Mega 默认 USB 串口走 UART0 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| XTAL1/XTAL2 | 16MHz 晶振 | CKDIV8 fuse 默认可能 8 分频；晶振/负载电容；F_CPU=16000000UL | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D50–D53 (PB3–PB0) | SPI MISO/MOSI/SCK/SS | ICSP 共用；片选常用 D53 或自定义；长线降频 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| USB 接口（ATmega16U2） | USB 转串口（独立 MCU） | 驱动/固件问题先查 16U2；主 MCU 通过 UART0 D0/D1 通信 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ATmega2560） | 256 KB Flash，8 KB SRAM，4 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：D8–D13 (PH4–PH6/PB4–PB7 等)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATmega2560 的「D8–D13 (PH4–PH6/PB4–PB7 等)」问题时，先对照本表确认 ATmega2560-16AU 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：D13 板载 LED + SCK；具体端口以 Arduino Mega 引脚图为准。
- 边界条件：5V 逻辑；Mega 默认 USB 串口走 UART0。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「D8–D13 (PH4–PH6/PB4–PB7 等)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D8–D13 (PH4–PH6/PB4–PB7 等)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega2560-pinout-006](./r01-atmega2560-pinout-006.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）（ATmega25](./r01-atmega2560-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)（](./r01-atmega2560-pinout-003.md)
