---
title: "ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）（ATmega2560-16AU）"
description: "ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）；适用 ATmega2560-16AU 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATmega2560 引脚映射速查表：Flash/PSRAM/存储占用（ATmega2560）（ATmega2560-16AU）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560-16AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（ATmega2560）**：复用/功能为 256 KB Flash，8 KB SRAM，4 KB EEPROM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D0–D1 (PE0/PE1)**（UART0 RX0/TX0）：5V 逻辑；Mega 默认 USB 串口走 UART0；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ATmega2560 SRAM 8KB** 支持 SRAM 8KB / Flash 256KB / EEPROM 4KB；边界条件：大缓冲/字符串/库注意 RAM；可用外部 SRAM（总线占用引脚）；PROGMEM 节省 RAM；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **USB 接口**：复用/功能为 ATmega16U2 USB 转串口（Mega R3）；电气与使用约束：USB 驱动/DFU 与主 MCU 独立；无法识别先查 16U2 固件与串口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **D22–D49**（GPIO / 部分 PWM / PCINT）：Mega 大量数字口；PWM 在 D2–D13、D44–D46 等，查引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **D20–D21 (PD1/PD0)** 支持 I2C SDA/SCL / INT1/INT0；边界条件：I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ICSP 6-pin**：复用/功能为 MISO/VCC/SCK/MOSI/RESET/GND；电气与使用约束：ISP 下载/编程器接线；目标供电与复位时序；与 SPI 外设共用引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源与去耦（ATmega2560）**（VDD/GND/VDDA/IO 电压域与去耦）：5V 逻辑；GPIO 非 3.3V 容忍，接 3.3V 模块需电平转换；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ATmega2560）** 支持 AVR 8-bit RISC，16 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **D20–D21 (PD1/PD0)**：复用/功能为 I2C SDA/SCL / INT1/INT0；电气与使用约束：I2C 默认 SDA=20、SCL=21；外接 4.7kΩ 上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **D38–D41 (PD2–PD7 按 Mega 引脚图)**（GPIO / 部分 PWM）：Mega 引脚映射与 UNO 不同；使用寄存器前核对端口映射表；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Reset / ICSP** 支持 RESET / ISP 6-pin；边界条件：ISP 下载与 UNO 相同；注意供电与目标板电压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（ATmega2560） | 256 KB Flash，8 KB SRAM，4 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D0–D1 (PE0/PE1) | UART0 RX0/TX0 | 5V 逻辑；Mega 默认 USB 串口走 UART0 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| ATmega2560 SRAM 8KB | SRAM 8KB / Flash 256KB / EEPROM 4KB | 大缓冲/字符串/库注意 RAM；可用外部 SRAM（总线占用引脚）；PROGMEM 节省 RAM | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| USB 接口 | ATmega16U2 USB 转串口（Mega R3） | USB 驱动/DFU 与主 MCU 独立；无法识别先查 16U2 固件与串口 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D22–D49 | GPIO / 部分 PWM / PCINT | Mega 大量数字口；PWM 在 D2–D13、D44–D46 等，查引脚图 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |
| D20–D21 (PD1/PD0) | I2C SDA/SCL / INT1/INT0 | I2C 默认 D20/D21；4.7kΩ 上拉到 5V；3.3V 从机需电平转换 | 按 ATmega2560 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：Flash/PSRAM/存储占用（ATmega2560）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于 ATmega2560 的「Flash/PSRAM/存储占用（ATmega2560）」核对：先确认供电/共地与 ATmega2560-16AU 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：5V 逻辑；Mega 默认 USB 串口走 UART0。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（ATmega2560）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（ATmega2560）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-atmega2560-pinout-002](./r01-atmega2560-pinout-002.md)

---

**上一篇**：[ATmega2560 引脚映射速查表：PWM/定时器资源（ATmega2560）（ATmega2](./r01-atmega2560-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 引脚映射速查表：A0–A7 (PF0–PF7)（Arduino Mega](./r01-atmega2560-pinout-006.md)
