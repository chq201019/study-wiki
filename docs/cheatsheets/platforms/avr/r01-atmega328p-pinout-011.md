---
title: "ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）（Pro Mini 3.3V/5V）"
description: "ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：下载与调试接口（ATmega328P）（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（ATmega328P）**：复用/功能为 RESET / ISP: MOSI/MISO/SCK；电气与使用约束：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **RESET / ICSP**（复位（低有效）/ ISP 编程接口）：RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口/总线默认引脚（ATmega328P）** 支持 UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **A3 (PC3)**：复用/功能为 ADC3 / PCINT11；电气与使用约束：模拟输入；可用作数字 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Fuse 位**（LOW/HIGH/EXTENDED: SPIEN、CKDIV8、BOOTSZ、BOOTRST、EESAVE、WDTON、RSTDISBL、DWEN）：ISP 下载失败常因 RSTDISBL/DWEN/SPIEN 错烧；用高压并行编程器或解砖救回；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（ATmega328P）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（ATmega328P）**：复用/功能为 5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D3 (PD3)**（INT1 / OC2B / PWM / PCINT19）：PWM Timer2 通道 B；外部中断 1；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **A6 (ADC6)** 支持 ADC6（仅模拟输入，TQFP-32 封装引出）；边界条件：UNO 排针未引出 A6/A7（仅 TQFP 封装存在），只能作模拟输入；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D0 (PD0)**：复用/功能为 UART0 RXD / PCINT16 / GPIO；电气与使用约束：5V 逻辑；与 USB-TTL 交叉，烧录时避免外部驱动冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **D5 (PD5)**（OC0B / PWM / T1 / PCINT21）：PWM Timer0 B；注意 Timer0 也用于 millis；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **A1 (PC1)** 支持 ADC1 / PCINT9；边界条件：模拟输入；外接高阻抗传感器需加运放缓冲；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（ATmega328P） | RESET / ISP: MOSI/MISO/SCK | 记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| RESET / ICSP | 复位（低有效）/ ISP 编程接口 | RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ATmega328P） | UART TX=D1 (PD1/TXD)、RX=D0 (PD0/RXD)；I2C SDA=A4 (PC4)、SCL=A5 (PC5)；SPI MOSI=D11 (PB3)、SCK=D13 (PB5) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A3 (PC3) | ADC3 / PCINT11 | 模拟输入；可用作数字 IO | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| Fuse 位 | LOW/HIGH/EXTENDED: SPIEN、CKDIV8、BOOTSZ、BOOTRST、EESAVE、WDTON、RSTDISBL、DWEN | ISP 下载失败常因 RSTDISBL/DWEN/SPIEN 错烧；用高压并行编程器或解砖救回 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ATmega328P） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：下载与调试接口（ATmega328P）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATmega328P「下载与调试接口（ATmega328P）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Pro Mini 3.3V/5V 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：记录 ATmega328P 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（ATmega328P）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（ATmega328P）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-016](./r01-atmega328p-pinout-016.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：D3 (PD3)（ATmega328P-AU (Ardui](./r01-atmega328p-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：Fuse 位（ATmega328PB）](./r01-atmega328p-pinout-012.md)
