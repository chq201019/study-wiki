---
title: "其他 AVR 引脚映射速查表：PG0–PG7（ATmega32A）"
description: "其他 AVR 引脚映射速查表：PG0–PG7；适用 ATmega32A 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega32A / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：PG0–PG7（ATmega32A）

> **适用型号/版本**：其他 AVR（代表型号：ATmega32A）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega32A（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：引脚映射（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PG0–PG7**：复用/功能为 GPIO / 外部存储器控制（ATmega1284P 等）；电气与使用约束：使用外部 SRAM/总线时引脚不可作普通 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Timer/计数器**（8-bit/16-bit Timer + PWM / 输入捕获）：ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **AT90USB1286 USB** 支持原生 USB 2.0 Full-Speed（D+/D- 专用）；边界条件：USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ATmega4809 事件系统**：复用/功能为 EVSYS 事件路由（无需 CPU 触发外设）；电气与使用约束：megaAVR 0 系列事件系统配置复杂；可定时器触发 ADC；查 datasheet 章节。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ATmega4809 ADC/模拟**（10-bit ADC（ATmega4809，按型号）/ ADC0 多通道）：参考电压/采样时间；引脚映射 PORTD/PORTF 等；未用引脚 DIDR 关闭数字输入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（其他 AVR）** 支持 AVR 8-bit RISC 8–24 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ATmega1284P JTAG/调试**：复用/功能为 JTAG 调试接口（部分型号）；电气与使用约束：调试器支持有限；ISP 仍可用；保留 RESET/MOSI/MISO/SCK。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（其他 AVR）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PA0–PA7** 支持 GPIO / ADC / TWI / SPI / USART（按型号与 megaAVR 端口映射）；边界条件：5V 逻辑；ATmega4809 等 megaAVR 0 系列使用 UPDI 单线下载；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（其他 AVR）**：复用/功能为 5V 逻辑（3.3V 型号 8 MHz）；GPIO 非 1.8V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PF0–PF7**（GPIO / ADC（按型号））：ADC 参考电压与量程按 AVCC/VREF 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ATmega4809 定时器 TCA/TCB/TCD** 支持 TCA0 分频/PWM；TCB 定时/捕获；TCD 高分辨率 PWM；边界条件：与经典 AVR Timer0/1/2 寄存器不同；Arduino core 抽象；查 megaAVR 手册；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PG0–PG7 | GPIO / 外部存储器控制（ATmega1284P 等） | 使用外部 SRAM/总线时引脚不可作普通 IO | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| Timer/计数器 | 8-bit/16-bit Timer + PWM / 输入捕获 | ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| AT90USB1286 USB | 原生 USB 2.0 Full-Speed（D+/D- 专用） | USB 枚举/时钟 16MHz/熔丝；LUFA/Arduino USB core；5V 逻辑 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ATmega4809 事件系统 | EVSYS 事件路由（无需 CPU 触发外设） | megaAVR 0 系列事件系统配置复杂；可定时器触发 ADC；查 datasheet 章节 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| ATmega4809 ADC/模拟 | 10-bit ADC（ATmega4809，按型号）/ ADC0 多通道 | 参考电压/采样时间；引脚映射 PORTD/PORTF 等；未用引脚 DIDR 关闭数字输入 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（其他 AVR） | AVR 8-bit RISC 8–24 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按其他 AVR 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PG0–PG7；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦其他 AVR 的「PG0–PG7」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega32A 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：使用外部 SRAM/总线时引脚不可作普通 IO。
- 边界条件：ATmega4809 有 TCA/TCB/TCD 等新定时器结构，寄存器与经典 AVR 不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「PG0–PG7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PG0–PG7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-avr-other-pinout-012](./r01-avr-other-pinout-012.md)

---

**上一篇**：[其他 AVR 引脚映射速查表：ATmega4809 定时器 TCA/TCB/TCD（ATmega](./r01-avr-other-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 引脚映射速查表：下载与调试接口（其他 AVR）（AT90USB1286](./r01-avr-other-pinout-005.md)
