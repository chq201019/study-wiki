---
title: "STC89 引脚映射速查表：ADC/PWM（型号差异）（STC89C58RD+）"
description: "STC89 引脚映射速查表：ADC/PWM（型号差异）；适用 STC89C58RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C58RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC89 引脚映射速查表：ADC/PWM（型号差异）（STC89C58RD+）

> **适用型号/版本**：STC89（代表型号：STC89C58RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C58RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM（型号差异）**：复用/功能为 STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有；电气与使用约束：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.7**（RD（外部数据存储器读）/ GPIO）：外部总线控制；不用外部 RAM 时可作 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（STC89）** 支持 8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.5**：复用/功能为 T1 / 定时器 1 外部输入；电气与使用约束：也常作串口波特率发生器（Timer1）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源与去耦（STC89）**（VDD/GND/VDDA/IO 电压域与去耦）：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（STC89）** 支持 5V（LE 后缀 3.3V）；P0 开漏需外接上拉；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P3.1**：复用/功能为 TXD（串口发送）/ P3.1；电气与使用约束：接 USB-TTL RX；下载时 STC 需冷启动重新上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P1.0–P1.7**（P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号））：准双向口，复位后为高电平；作输入前先写 1 到锁存器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.6** 支持 WR（外部数据存储器写）/ GPIO；边界条件：外部总线控制；不用外部 RAM 时可作 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P0.0–P0.7**：复用/功能为 P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO；电气与使用约束：P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **XTAL1 / XTAL2**（外部晶振（11.0592MHz 或 12MHz））：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（STC89）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/PWM（型号差异） | STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有 | 迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.7 | RD（外部数据存储器读）/ GPIO | 外部总线控制；不用外部 RAM 时可作 IO | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STC89） | 8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.5 | T1 / 定时器 1 外部输入 | 也常作串口波特率发生器（Timer1） | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STC89） | VDD/GND/VDDA/IO 电压域与去耦 | 5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STC89） | 5V（LE 后缀 3.3V）；P0 开漏需外接上拉 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STC89 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STC89 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
#include <reg51.h>
sbit LED = P1^0;
void timer0_init(void) {
    TMOD = 0x01;               // Timer0 模式 1：16-bit
    TH0 = 0xFC; TL0 = 0x18;    // 12T @11.0592MHz 约 1ms，STC15/8 1T 需重算
    ET0 = 1; EA = 1; TR0 = 1;
}
void main(void) {
    LED = 0;                   // 灌电流点亮（按板卡接法）
    timer0_init();
    while (1) { }
}
void timer0_isr(void) interrupt 1 {
    TH0 = 0xFC; TL0 = 0x18;
    LED = ~LED;
    // 备注：ADC/PWM（型号差异）
}
```

## 使用与核验建议

用于 STC89 项目评审时，可按「ADC/PWM（型号差异）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STC89C58RD+ 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。
- 边界条件：外部总线控制；不用外部 RAM 时可作 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC/PWM（型号差异）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/PWM（型号差异）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- STC-ISP v6.92 用户手册（冷启动下载与选项）
- Keil C51 v9.61 User's Guide
- STC89 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stc89-pinout-009](./r01-stc89-pinout-009.md)

---

**上一篇**：[STC89 引脚映射速查表：电源与去耦（STC89）（STC89C52RC）](./r01-stc89-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 引脚映射速查表：EA / VPP（STC90C516RD+）](./r01-stc89-pinout-011.md)
