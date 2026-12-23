---
title: "ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 引脚映射速查表：D12 (PB4)；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega328P 引脚映射速查表：D12 (PB4)（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D12 (PB4)**：复用/功能为 MISO / PCINT4 / GPIO；电气与使用约束：SPI MISO；ISP 共用；可作数字输入/输出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **A7 (ADC7)**（ADC7（仅模拟输入，TQFP-32 封装））：无数字输入缓冲；不能 digitalRead/Write；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D1 (PD1)** 支持 UART0 TXD / PCINT17 / GPIO；边界条件：5V 逻辑；串口下载和 Serial.print 共用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（ATmega328P）**：复用/功能为 AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **RESET / ICSP**（复位（低有效）/ ISP 编程接口）：RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（ATmega328P）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **A1 (PC1)**：复用/功能为 ADC1 / PCINT9；电气与使用约束：模拟输入；外接高阻抗传感器需加运放缓冲。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（ATmega328P）**（5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **A5 (PC5)** 支持 ADC5 / SCL / PCINT13；边界条件：I2C SCL；5V 逻辑，3.3V 模块需电平转换/确认耐压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D10 (PB2)**：复用/功能为 OC1B / PWM / SS / PCINT2；电气与使用约束：SPI 从机片选（UNO 作主机时可作普通/PWM，注意从机模式冲突）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **D13 (PB5)**（SCK / LED_BUILTIN / PCINT5）：SPI SCK + 板载 LED；高电平点亮，驱动 LED 时注意负载；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **A0 (PC0)** 支持 ADC0 / PCINT8 / GPIO；边界条件：10-bit ADC，参考电压 AVCC/AREF；模拟输入 0–5V（5V 板）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D12 (PB4) | MISO / PCINT4 / GPIO | SPI MISO；ISP 共用；可作数字输入/输出 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| A7 (ADC7) | ADC7（仅模拟输入，TQFP-32 封装） | 无数字输入缓冲；不能 digitalRead/Write | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| D1 (PD1) | UART0 TXD / PCINT17 / GPIO | 5V 逻辑；串口下载和 Serial.print 共用 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ATmega328P） | AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
| RESET / ICSP | 复位（低有效）/ ISP 编程接口 | RESET 10k 上拉到 5V；ISP 6-pin：MISO/VCC/SCK/MOSI/RESET/GND | 按 ATmega328P 数据手册确认默认功能/上下拉后使用 |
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
    // 备注：D12 (PB4)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「D12 (PB4)」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P-PU (Arduino UNO R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：SPI MISO；ISP 共用；可作数字输入/输出。
- 边界条件：无数字输入缓冲；不能 digitalRead/Write。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「D12 (PB4)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D12 (PB4)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega328p-pinout-012](./r01-atmega328p-pinout-012.md)

---

**上一篇**：[ATmega328P 引脚映射速查表：XTAL1 / XTAL2（ATmega328PB · R](./r01-atmega328p-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 引脚映射速查表：D3 (PD3)（ATmega328P-AU (Ardui](./r01-atmega328p-pinout-010.md)
