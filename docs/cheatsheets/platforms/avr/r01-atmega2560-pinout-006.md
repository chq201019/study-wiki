---
title: "ATmega2560 引脚映射速查表：A0–A7 (PF0–PF7)（Arduino Mega 2560 PRO）"
description: "ATmega2560 引脚映射速查表：A0–A7 (PF0–PF7)；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 PRO / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：A0–A7 (PF0–PF7)（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **A0–A7 (PF0–PF7)**：复用/功能为 ADC0–ADC7 / GPIO；电气与使用约束：10-bit ADC；模拟输入 0–5V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D20–D21 (PD1/PD0)**（I2C SDA/SCL / INT1/INT0）：I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（ATmega2560）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D8–D13 (PH4–PH6/PB4–PB7 等)**：复用/功能为 PWM / GPIO；电气与使用约束：D13 板载 LED + SCK；具体端口以 Arduino Mega 引脚图为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D14–D19 (PJ0–PJ5)**（UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19））：Mega 有 4 路 UART；TX/RX 交叉连接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ATmega2560 熔丝/bootloader** 支持 BOOTSZ/BOOTRST/CKDIV8/SPIEN；STK500 bootloader；边界条件：修改 fuse/重烧 bootloader 前备份；用 USBasp/Arduino as ISP；波特率匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D22–D29 (PA0–PA7)**：复用/功能为 GPIO / PCINT / 部分外部存储器总线；电气与使用约束：5V 逻辑；Arduino Mega 引脚映射需查引脚图；可作数字 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（ATmega2560）**（RESET / ICSP 6-pin）：记录 ATmega2560 下载/调试引脚、电平与工具链（Arduino AVR Core 1.8.6 / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（ATmega2560）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB 接口**：复用/功能为 ATmega16U2 USB 转串口（Mega R3）；电气与使用约束：USB 驱动/DFU 与主 MCU 独立；无法识别先查 16U2 固件与串口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **A8–A15 (PK0–PK7)**（ADC8–ADC15 / PCINT / GPIO）：仅 Mega 引出；可用于数字 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ICSP 6-pin** 支持 MISO/VCC/SCK/MOSI/RESET/GND；边界条件：ISP 下载/编程器接线；目标供电与复位时序；与 SPI 外设共用引脚；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| A0–A7 (PF0–PF7) | ADC0–ADC7 / GPIO | 10-bit ADC；模拟输入 0–5V | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D20–D21 (PD1/PD0) | I2C SDA/SCL / INT1/INT0 | I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ATmega2560） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega2560 (Arduino Mega 2560 R3)；5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；按 Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D8–D13 (PH4–PH6/PB4–PB7 等) | PWM / GPIO | D13 板载 LED + SCK；具体端口以 Arduino Mega 引脚图为准 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D14–D19 (PJ0–PJ5) | UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19） | Mega 有 4 路 UART；TX/RX 交叉连接 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| ATmega2560 熔丝/bootloader | BOOTSZ/BOOTRST/CKDIV8/SPIEN；STK500 bootloader | 修改 fuse/重烧 bootloader 前备份；用 USBasp/Arduino as ISP；波特率匹配 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：A0–A7 (PF0–PF7)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作 ATmega2560 的「A0–A7 (PF0–PF7)」检查单：硬件上先查 Arduino Mega 2560 PRO 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：10-bit ADC；模拟输入 0–5V。
- 边界条件：I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「A0–A7 (PF0–PF7)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「A0–A7 (PF0–PF7)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）（](./r01-atmega2560-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：下载与调试接口（ATmega2560）（ATmega256](./r01-atmega2560-pinout-007.md)
