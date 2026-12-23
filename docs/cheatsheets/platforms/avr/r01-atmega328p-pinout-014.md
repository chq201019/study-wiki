---
title: "ATmega328P 引脚映射速查表：A6 (ADC6)（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 引脚映射速查表：A6 (ADC6)；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：A6 (ADC6)（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **A6 (ADC6)**：复用/功能为 ADC6（仅模拟输入，TQFP-32 封装引出）；电气与使用约束：UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（ATmega328P）**（RESET / ISP: MOSI/MISO/SCK）：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（ATmega328P）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **A0 (PC0)**：复用/功能为 ADC0 / PCINT8 / GPIO；电气与使用约束：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Fuse 位**（LOW/HIGH/EXTENDED: SPIEN、CKDIV8、BOOTSZ、BOOTRST、EESAVE、WDTON、RSTDISBL、DWEN）：ISP 下载失败常因 RSTDISBL/DWEN/SPIEN 错烧；用高压并行编程器或解砖救回；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D0 (PD0)** 支持 UART0 RXD / PCINT16 / GPIO；边界条件：5V 逻辑；与 USB-TTL 交叉，烧录时避免外部驱动冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（ATmega328P）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATmega328P-PU (Arduino UNO R3)；5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；按 Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **XTAL1 / XTAL2**（16MHz 晶振（或陶瓷谐振器））：使用外部时钟/晶振时 fuse 需匹配；CKDIV8 默认可能 8 分频，需烧 fuse 关闭；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（ATmega328P）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **A2 (PC2)**：复用/功能为 ADC2 / PCINT10；电气与使用约束：模拟输入；与数字 IO 复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **D9 (PB1)**（OC1A / PWM / PCINT1）：16-bit Timer1 PWM，舵机常用 50Hz；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（ATmega328P）** 支持 AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| A6 (ADC6) | ADC6（仅模拟输入，TQFP-32 封装引出） | UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ATmega328P） | RESET / ISP: MOSI/MISO/SCK | 记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ATmega328P） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A0 (PC0) | ADC0 / PCINT8 / GPIO | 10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板） | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| Fuse 位 | LOW/HIGH/EXTENDED: SPIEN、CKDIV8、BOOTSZ、BOOTRST、EESAVE、WDTON、RSTDISBL、DWEN | ISP 下载失败常因 RSTDISBL/DWEN/SPIEN 错烧；用高压并行编程器或解砖救回 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D0 (PD0) | UART0 RXD / PCINT16 / GPIO | 5V 逻辑；与 USB-TTL 交叉，烧录时避免外部驱动冲突 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：A6 (ADC6)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作 ATmega328P 的「A6 (ADC6)」检查单：硬件上先查 ATmega328P-AU (Arduino Nano) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入。
- 边界条件：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「A6 (ADC6)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「A6 (ADC6)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-005](./r01-atmega328p-pinout-005.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Ardu](./r01-atmega328p-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：电气与驱动能力（ATmega328P）（Pro Mini](./r01-atmega328p-pinout-015.md)
