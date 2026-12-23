---
title: "ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560 (Arduino Mega 2560 R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：ADC/模拟输入（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入（ATmega2560）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D2–D3 (PE4/PE5)**（INT4/INT5（按 Mega 引脚图）；PWM 无）：Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（ATmega2560）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **端口映射**：复用/功能为 Arduino 数字脚到 AVR 端口无固定连续规律；电气与使用约束：写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D4–D7 (PG5/PG6 按引脚图)**（GPIO / PWM（D4–D7 部分））：Mega 引脚映射与 UNO 不同，使用引脚图核对端口；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（ATmega2560）** 支持 UART TX=D1 (TX0)、RX=D0 (RX0)；I2C SDA=D20 (SDA)、SCL=D21 (SCL)；SPI MOSI=D51 (MOSI)、SCK=D52 (SCK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D14–D19 (PJ0–PJ5)**：复用/功能为 UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19）；电气与使用约束：Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **XTAL1/XTAL2**（16MHz 晶振）：Mega 2560 使用 16MHz；fuse 与 UNO 类似（CKDIV8/BOOTSZ）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **A0–A7 (PF0–PF7)** 支持 ADC0–ADC7 / GPIO；边界条件：10-bit ADC；模拟输入 0–5V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ATmega2560 熔丝/bootloader**：复用/功能为 BOOTSZ/BOOTRST/CKDIV8/SPIEN；STK500 bootloader；电气与使用约束：修改 fuse/重烧 bootloader 前备份；用 USBasp/Arduino as ISP；波特率匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Reset / ICSP**（RESET / ISP 6-pin）：ISP 下载与 UNO 相同；注意供电与目标板电压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D14–D19 (PJ0–PJ5)** 支持 UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19）；边界条件：Mega 有 4 路 UART；TX/RX 交叉连接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/模拟输入（ATmega2560） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D2–D3 (PE4/PE5) | INT4/INT5（按 Mega 引脚图）；PWM 无 | Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATmega2560） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 端口映射 | Arduino 数字脚到 AVR 端口无固定连续规律 | 写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D4–D7 (PG5/PG6 按引脚图) | GPIO / PWM（D4–D7 部分） | Mega 引脚映射与 UNO 不同，使用引脚图核对端口 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ATmega2560） | UART TX=D1 (TX0)、RX=D0 (RX0)；I2C SDA=D20 (SDA)、SCL=D21 (SCL)；SPI MOSI=D51 (MOSI)、SCK=D52 (SCK) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ADC/模拟输入（ATmega2560）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega2560 项目评审时，可按「ADC/模拟输入（ATmega2560）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega2560 (Arduino Mega 2560 R3) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：Mega 外部中断在 D2/D3（INT4/INT5），查 Arduino Mega 引脚图。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ADC/模拟输入（ATmega2560）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/模拟输入（ATmega2560）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega2560-pinout-004](./r01-atmega2560-pinout-004.md)

---

**上一篇**：[ATmega2560 外设/寄存器速查表：跨平台低功耗（Arduino Mega 2560 PR](./r01-atmega2560-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：D8–D13 (PH4–PH6/PB4–PB7 等)（AT](./r01-atmega2560-pinout-002.md)
