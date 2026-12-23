---
title: "其他 AVR 引脚映射速查表：下载与调试接口（其他 AVR）（AT90USB1286）"
description: "其他 AVR 引脚映射速查表：下载与调试接口（其他 AVR）；适用 AT90USB1286 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：下载与调试接口（其他 AVR）（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表型号：AT90USB1286）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（其他 AVR）**：复用/功能为 RESET / UPDI（megaAVR 0 系列）；电气与使用约束：记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（其他 AVR）**（AVR 8-bit RISC 8–24 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（其他 AVR）** 支持 16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（其他 AVR）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC**（10-bit/12-bit SAR ADC（按型号））：输入阻抗、参考电压与采样时间影响精度；未用引脚可设 DIDR 降低功耗；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **AT90USB1286 USB** 支持原生 USB 2.0 Full-Speed（D+/D- 专用）；边界条件：USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PB0–PB7**：复用/功能为 GPIO / USART / PWM / 外部中断；电气与使用约束：端口功能按型号复用表；外接 3.3V 模块需电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（其他 AVR）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PE0–PE7** 支持 GPIO / SPI / USART / PWM（按型号）；边界条件：ATmega4809 默认 USART0/SPI0 分布在 PE/PB 端口，查引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ATmega1284P JTAG/调试**：复用/功能为 JTAG 调试接口（部分型号）；电气与使用约束：调试器支持有限；ISP 仍可用；保留 RESET/MOSI/MISO/SCK。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源与去耦（其他 AVR）**（VDD/GND/VDDA/IO 电压域与去耦）：5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **TWI/SPI/USART** 支持经典 AVR 外设或 megaAVR 0 系列新命名；边界条件：跨到 megaAVR 0 系列时 TWI 寄存器变为 TWIn.MADDR/MDATA/MCTRLA 等结构体访问；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（其他 AVR） | RESET / UPDI（megaAVR 0 系列） | 记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（其他 AVR） | AVR 8-bit RISC 8–24 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（其他 AVR） | 16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（其他 AVR） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ADC | 10-bit/12-bit SAR ADC（按型号） | 输入阻抗、参考电压与采样时间影响精度；未用引脚可设 DIDR 降低功耗 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| AT90USB1286 USB | 原生 USB 2.0 Full-Speed（D+/D- 专用） | USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：下载与调试接口（其他 AVR）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于其他 AVR 项目评审时，可按「下载与调试接口（其他 AVR）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 AT90USB1286 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（其他 AVR）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（其他 AVR）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-other-pinout-014](./r01-avr-other-pinout-014.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：PG0–PG7（ATmega32A）](./r01-avr-other-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：PWM/定时器资源（其他 AVR）（ATmega16/32 · R](./r01-avr-other-pinout-006.md)
