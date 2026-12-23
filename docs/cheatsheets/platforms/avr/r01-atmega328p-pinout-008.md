---
title: "ATmega328P 引脚映射速查表：XTAL1 / XTAL2（ATmega328PB）"
description: "ATmega328P 引脚映射速查表：XTAL1 / XTAL2；适用 ATmega328PB 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega328P 引脚映射速查表：XTAL1 / XTAL2（ATmega328PB）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328PB）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328PB（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **XTAL1 / XTAL2**：复用/功能为 16MHz 晶振（或陶瓷谐振器）；电气与使用约束：使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（ATmega328P）**（AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口/总线默认引脚（ATmega328P）** 支持 UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **A2 (PC2)**：复用/功能为 ADC2 / PCINT10；电气与使用约束：模拟输入；与数字 IO 复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（ATmega328P）**（32 KB Flash，2 KB SRAM，1 KB EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D9 (PB1)** 支持 OC1A / PWM / PCINT1；边界条件：16-bit Timer1 PWM，舵机常用 50Hz；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D5 (PD5)**：复用/功能为 OC0B / PWM / T1 / PCINT21；电气与使用约束：PWM Timer0 B；注意 Timer0 也用于 millis。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **A0 (PC0)**（ADC0 / PCINT8 / GPIO）：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D7 (PD7)** 支持 GPIO / AIN1 / PCINT23；边界条件：通用数字 IO；无 PWM；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（ATmega328P）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **A6 (ADC6)**（ADC6（仅模拟输入，TQFP-32 封装引出））：UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D2 (PD2)** 支持 INT0 / PCINT18 / GPIO；边界条件：外部中断 0；可用 attachInterrupt(digitalPinToInterrupt(2),...)；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| XTAL1 / XTAL2 | 16MHz 晶振（或陶瓷谐振器） | 使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ATmega328P） | AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ATmega328P） | UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A2 (PC2) | ADC2 / PCINT10 | 模拟输入；与数字 IO 复用 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ATmega328P） | 32 KB Flash，2 KB SRAM，1 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D9 (PB1) | OC1A / PWM / PCINT1 | 16-bit Timer1 PWM，舵机常用 50Hz | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：XTAL1 / XTAL2；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATmega328P 的「XTAL1 / XTAL2」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega328PB 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「XTAL1 / XTAL2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「XTAL1 / XTAL2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-010](./r01-atmega328p-pinout-010.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：电气与驱动能力（ATmega328P）（Pro Mini](./r01-atmega328p-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Ardu](./r01-atmega328p-pinout-009.md)
