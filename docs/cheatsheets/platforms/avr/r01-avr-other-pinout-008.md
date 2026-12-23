---
title: "其他 AVR 引脚映射速查表：PC0–PC7（ATmega4809 (megaAVR 0-series)）"
description: "其他 AVR 引脚映射速查表：PC0–PC7；适用 ATmega4809 (megaAVR 0-series) 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809 (megaAVR 0-series) / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：PC0–PC7（ATmega4809 (megaAVR 0-series)）

> **适用型号/版本**：其他 AVR（代表型号：ATmega4809 (megaAVR 0-series)）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809 (megaAVR 0-series)（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PC0–PC7**：复用/功能为 GPIO / I2C / JTAG 按型号；电气与使用约束：ATmega1284P 等有外部存储器总线复用，注意地址/数据线占用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PF0–PF7**（GPIO / ADC（按型号））：ADC 参考电压与量程按 AVCC/VREF 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（其他 AVR）** 支持 5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PH / PJ / PK 端口**：复用/功能为 GPIO / 更多外设（ATmega2560/1284P 等）；电气与使用约束：封装引脚数决定引出端口；画板前查封装 pinout。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Fuse / 配置位**（按型号：CKDIV8、BOOTRST、BODLEVEL、OSCCFG、UPDI 等）：不同系列 fuse 定义不同；改之前备份并核对 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PA0–PA7** 支持 GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射）；边界条件：5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（其他 AVR）**：复用/功能为 RESET / UPDI（megaAVR 0 系列）；电气与使用约束：记录其他 AVR 下载/调试引脚、电平与工具链（Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ATmega4809 端口结构**（PORTA–PORTF；PORTx.DIR/OUT/IN 结构体访问（megaAVR 0 系列））：寄存器命名/结构与经典 AVR 不同；Arduino megaAVR core 封装；查 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **XTAL1/XTAL2** 支持外部晶振或内部振荡器；边界条件：megaAVR 0 系列可配内部 16/20MHz 振荡器；fuse 与时钟配置影响 UART 波特率；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PG0–PG7**：复用/功能为 GPIO / 外部存储器控制（ATmega1284P 等）；电气与使用约束：使用外部 SRAM/总线时引脚不可作普通 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ATmega1284P 双 UART/SPI/I2C**（UART0/UART1、SPI、TWI 多外设）：引脚复用按端口；5V 逻辑；3.3V 模块需电平转换；Arduino/MegaCoreX 支持；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ATmega16/32 JTAG** 支持 JTAG 接口（TCK/TMS/TDO/TDI）+ GPIO 复用；边界条件：JTAG 使能熔丝/调试；JTAG 引脚可作 GPIO 但调试时占用；5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PC0–PC7 | GPIO / I2C / JTAG 按型号 | ATmega1284P 等有外部存储器总线复用，注意地址/数据线占用 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PF0–PF7 | GPIO / ADC（按型号） | ADC 参考电压与量程按 AVCC/VREF 配置 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（其他 AVR） | 5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PH / PJ / PK 端口 | GPIO / 更多外设（ATmega2560/1284P 等） | 封装引脚数决定引出端口；画板前查封装 pinout | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Fuse / 配置位 | 按型号：CKDIV8、BOOTRST、BODLEVEL、OSCCFG、UPDI 等 | 不同系列 fuse 定义不同；改之前备份并核对 datasheet | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PA0–PA7 | GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射） | 5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PC0–PC7；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：其他 AVR 的「PC0–PC7」往往牵涉时钟、复用与电平三处约束，ATmega4809 (megaAVR 0-series) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：ATmega1284P 等有外部存储器总线复用，注意地址/数据线占用。
- 边界条件：ADC 参考电压与量程按 AVCC/VREF 配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「PC0–PC7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PC0–PC7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[其他 AVR 引脚映射速查表：PWM/定时器资源（其他 AVR）（ATmega1284P · R](./r01-avr-other-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：电气与驱动能力（其他 AVR）（ATmega32A](./r01-avr-other-pinout-009.md)
