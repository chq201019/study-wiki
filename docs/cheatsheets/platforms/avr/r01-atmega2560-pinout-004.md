---
title: "ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM/定时器资源（ATmega2560）**：复用/功能为 AVR 8-bit RISC，16 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **端口映射**（Arduino 数字脚到 AVR 端口无固定连续规律）：写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源/去耦** 支持 5V/VIN 7–12V/3V3 约 50mA/GND；边界条件：USB 500mA 保险丝；外设大电流从 VIN 或独立 5V 供电共地；3V3 不可大电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **D30–D37 (PC0–PC7)**：复用/功能为 GPIO / PCINT；电气与使用约束：通用数字 IO；驱动大电流负载用 MOSFET/三极管。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D20–D21 (PD1/PD0)**（I2C SDA/SCL / INT1/INT0）：I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D44–D46 (PL3–PL5 等)** 支持 PWM（Timer1/3/4/5 按板卡）；边界条件：Mega 多路 PWM；Servo 库占用定时器；查引脚图确认定时器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ATmega2560 SRAM 8KB**：复用/功能为 SRAM 8KB / Flash 256KB / EEPROM 4KB；电气与使用约束：大缓冲/字符串/库注意 RAM；可用外部 SRAM（总线占用引脚）；PROGMEM 节省 RAM。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D14–D19 (PJ0–PJ5)**（UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19））：Mega 有 4 路 UART；TX/RX 交叉连接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D22–D29 (PA0–PA7)** 支持 GPIO / PCINT / 部分外部存储器总线；边界条件：5V 逻辑；Arduino Mega 引脚映射需查引脚图；可作数字 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D14–D19 (PJ0–PJ5)**：复用/功能为 UART3 TX/RX（D14/D15）、UART2（D16/D17）、UART1（D18/D19）；电气与使用约束：Mega 四路 UART；TX/RX 交叉；3.3V 外设需电平转换/确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **A0–A7 (PF0–PF7)**（ADC0–ADC7 / GPIO）：10-bit ADC；模拟输入 0–5V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（ATmega2560）** 支持 5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM/定时器资源（ATmega2560） | AVR 8-bit RISC，16 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 端口映射 | Arduino 数字脚到 AVR 端口无固定连续规律 | 写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| 电源/去耦 | 5V/VIN 7–12V/3V3 约 50mA/GND | USB 500mA 保险丝；外设大电流从 VIN 或独立 5V 供电共地；3V3 不可大电流 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D30–D37 (PC0–PC7) | GPIO / PCINT | 通用数字 IO；驱动大电流负载用 MOSFET/三极管 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D20–D21 (PD1/PD0) | I2C SDA/SCL / INT1/INT0 | I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D44–D46 (PL3–PL5 等) | PWM（Timer1/3/4/5 按板卡） | Mega 多路 PWM；Servo 库占用定时器；查引脚图确认定时器 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PWM/定时器资源（ATmega2560）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega2560 的「PWM/定时器资源（ATmega2560）」往往牵涉时钟、复用与电平三处约束，ATmega2560 (Arduino Mega 2560 R3) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：写寄存器前必须查 Mega 2560 引脚映射表；不要假设 Dn 对应固定端口。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「PWM/定时器资源（ATmega2560）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM/定时器资源（ATmega2560）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega2560-pinout-010](./r01-atmega2560-pinout-010.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：D38–D41 (PD2–PD7 按 Mega 引脚图)（](./r01-atmega2560-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）（](./r01-atmega2560-pinout-005.md)
