---
title: "ATmega32U4 引脚映射速查表：D13 (PC7)（ATmega32U4-AU）"
description: "ATmega32U4 引脚映射速查表：D13 (PC7)；适用 ATmega32U4-AU 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ATmega32U4 引脚映射速查表：D13 (PC7)（ATmega32U4-AU）

> **适用型号/版本**：ATmega32U4（代表型号：ATmega32U4-AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32U4-AU（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **D13 (PC7)**：复用/功能为板载 LED / PWM (OC4A) / GPIO；电气与使用约束：Pro Micro/Leonardo LED 高电平点亮（按板卡核对）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **D2 (PD1)**（I2C SDA / INT1 / GPIO）：I2C SDA；4.7kΩ 上拉至 5V；3.3V 模块注意电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **D12 (PD6)** 支持 GPIO / A10 / PWM 按引脚图；边界条件：通用数字 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Fuse/Lock**：复用/功能为 ATmega32U4 熔丝与 bootloader 配置；电气与使用约束：HWBE、BOOTRST、BOOTSZ 决定 USB 复位进入 bootloader 行为；改 fuse 前备份。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（ATmega32U4）**（5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（ATmega32U4）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **D1 (PD3)**：复用/功能为 UART1 TXD / INT3 / GPIO；电气与使用约束：与 USB CDC Serial 区分；USB 烧录/调试用 Serial。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **D0 (PD2)**（UART1 RXD / INT2 / GPIO）：5V 逻辑；Leonardo 硬件串口与 USB CDC 独立；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **D10 (PB6)** 支持 PWM (OC1B) / GPIO；边界条件：Timer1 PWM B；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（ATmega32U4）**：复用/功能为 AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **5V / 3V3 / VIN / GND**（电源）：5V USB 或 VIN；3V3 输出电流有限；Pro Micro 3.3V 版本逻辑为 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **D3 (PD0)** 支持 I2C SCL / INT0 / GPIO；边界条件：I2C SCL；Leonardo/Micro 默认 SDA=D2, SCL=D3；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| D13 (PC7) | 板载 LED / PWM (OC4A) / GPIO | Pro Micro/Leonardo LED 高电平点亮（按板卡核对） | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D2 (PD1) | I2C SDA / INT1 / GPIO | I2C SDA；4.7kΩ 上拉至 5V；3.3V 模块注意电平 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| D12 (PD6) | GPIO / A10 / PWM 按引脚图 | 通用数字 IO | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| Fuse/Lock | ATmega32U4 熔丝与 bootloader 配置 | HWBE、BOOTRST、BOOTSZ 决定 USB 复位进入 bootloader 行为；改 fuse 前备份 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ATmega32U4） | 5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ATmega32U4） | VDD/GND/VDDA/IO 电压域与去耦 | 5V（Pro Micro 有 3.3V/8 MHz 版本）；GPIO 5V 逻辑；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ATmega32U4 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* ATmega32U4 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：D13 (PC7)；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于 ATmega32U4 的「D13 (PC7)」核对：先确认供电/共地与 ATmega32U4-AU 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：Pro Micro/Leonardo LED 高电平点亮（按板卡核对）。
- 边界条件：I2C SDA；4.7kΩ 上拉至 5V；3.3V 模块注意电平。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「D13 (PC7)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「D13 (PC7)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-atmega32u4-pinout-003](./r01-atmega32u4-pinout-003.md)

---

**上一篇**：[ATmega32U4 引脚映射速查表：D3 (PD0)（Pro Micro (ATmega32U](./r01-atmega32u4-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 引脚映射速查表：D12 (PD6)（ATmega32U4 (Arduino](./r01-atmega32u4-pinout-005.md)
