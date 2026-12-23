---
title: "其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）（ATmega16/32）"
description: "其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）；适用 ATmega16/32 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega16/32 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：引脚分配与 strapping 检查（其他 AVR）（ATmega16/32）

> **适用型号/版本**：其他 AVR（代表型号：ATmega16/32）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega16/32（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（其他 AVR）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **AT90USB1286 USB**（原生 USB 2.0 Full-Speed（D+/D- 专用））：USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **其他 AVR 供电/电平** 支持 5V 逻辑常见（3.3V 型号 8MHz）；VCC/AVCC/GND；边界条件：AVCC 经 LC 滤波；3.3V 外设电平转换；大电流负载 MOSFET/三极管；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ATmega16/32 JTAG**：复用/功能为 JTAG 接口（TCK/TMS/TDO/TDI）+ GPIO 复用；电气与使用约束：JTAG 使能熔丝/调试；JTAG 引脚可作 GPIO 但调试时占用；5V 逻辑。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PA0–PA7**（GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射））：5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（其他 AVR）** 支持 UART TX=PB0 (USART0_TX)、RX=PB1 (USART0_RX)；I2C SDA=PA2 (TWI0_SDA)、SCL=PA3 (TWI0_SCL)；SPI MOSI=PE0 (SPI0_MOSI)、SCK=PE3 (SPI0_SCK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电气与驱动能力（其他 AVR）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PG0–PG7**（GPIO / 外部存储器控制（ATmega1284P 等））：使用外部 SRAM/总线时引脚不可作普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ATmega4809 端口结构** 支持 PORTA–PORTF；PORTx.DIR/OUT/IN 结构体访问（megaAVR 0 系列）；边界条件：寄存器命名/结构与经典 AVR 不同；Arduino megaAVR core 封装；查 datasheet；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC**：复用/功能为 10-bit/12-bit SAR ADC（按型号）；电气与使用约束：输入阻抗、参考电压与采样时间影响精度；未用引脚可设 DIDR 降低功耗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ATmega4809 定时器 TCA/TCB/TCD**（TCA0 分频/PWM；TCB 定时/捕获；TCD 高分辨率 PWM）：与经典 AVR Timer0/1/2 寄存器不同；Arduino core 抽象；查 megaAVR 手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **UPDI / PDI / ISP** 支持编程接口按系列不同；边界条件：megaAVR 0 系列 UPDI 不能用传统 ISP 下载；工具与接线需匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（其他 AVR） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| AT90USB1286 USB | 原生 USB 2.0 Full-Speed（D+/D- 专用） | USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 其他 AVR 供电/电平 | 5V 逻辑常见（3.3V 型号 8MHz）；VCC/AVCC/GND | AVCC 经 LC 滤波；3.3V 外设电平转换；大电流负载 MOSFET/三极管 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ATmega16/32 JTAG | JTAG 接口（TCK/TMS/TDO/TDI）+ GPIO 复用 | JTAG 使能熔丝/调试；JTAG 引脚可作 GPIO 但调试时占用；5V 逻辑 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 | GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射） | 5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（其他 AVR） | UART TX=PB0 (USART0_TX)、RX=PB1 (USART0_RX)；I2C SDA=PA2 (TWI0_SDA)、SCL=PA3 (TWI0_SCL)；SPI MOSI=PE0 (SPI0_MOSI)、SCK=PE3 (SPI0_SCK) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：引脚分配与 strapping 检查（其他 AVR）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于其他 AVR 的「引脚分配与 strapping 检查（其他 AVR）」核对：先确认供电/共地与 ATmega16/32 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：适用 ATmega16/32；5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；按 Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（其他 AVR）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（其他 AVR）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-avr-other-pinout-006](./r01-avr-other-pinout-006.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：跨平台中断模型（ATmega1284P）](./r01-avr-other-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：UPDI / PDI / ISP（ATmega1284P · R0](./r01-avr-other-pinout-002.md)
