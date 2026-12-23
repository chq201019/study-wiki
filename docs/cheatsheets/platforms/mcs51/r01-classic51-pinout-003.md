---
title: "经典 8051 引脚映射速查表：ADC/PWM（型号差异）（STC89C52RC）"
description: "经典 8051 引脚映射速查表：ADC/PWM（型号差异）；适用 STC89C52RC 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STC89C52RC / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 经典 8051 引脚映射速查表：ADC/PWM（型号差异）（STC89C52RC）

> **适用型号/版本**：经典 8051（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM（型号差异）**：复用/功能为 STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有；电气与使用约束：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.1**（TXD（串口发送）/ P3.1）：接 USB-TTL RX；下载时 STC 需冷启动重新上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P3.5** 支持 T1 / 定时器 1 外部输入；边界条件：也常作串口波特率发生器（Timer1）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（经典 8051）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（经典 8051）**（冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1)）：记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（经典 8051）** 支持 5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **XTAL1 / XTAL2**：复用/功能为外部晶振（11.0592MHz 或 12MHz）；电气与使用约束：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（经典 8051）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（经典 8051）** 支持 4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **RST**：复用/功能为复位输入（高有效）；电气与使用约束：10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P4 端口（STC89 等）**（P4.0–P4.6 扩展 IO（部分封装））：STC89 有 P4 口但部分封装未引出；查数据手册引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P3.2** 支持 INT0 / 外部中断 0；边界条件：低电平/下降沿触发（IT0 配置）；可作为普通 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/PWM（型号差异） | STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有 | 迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| P3.1 | TXD（串口发送）/ P3.1 | 接 USB-TTL RX；下载时 STC 需冷启动重新上电 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| P3.5 | T1 / 定时器 1 外部输入 | 也常作串口波特率发生器（Timer1） | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（经典 8051） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（经典 8051） | 冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1) | 记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（经典 8051） | 5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* 经典 8051 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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

在 STC89C52RC 上落实「ADC/PWM（型号差异）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。
- 边界条件：接 USB-TTL RX；下载时 STC 需冷启动重新上电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「ADC/PWM（型号差异）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/PWM（型号差异）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）
- Keil C51 User's Guide & 8051 Instruction Set Manual
- 经典 8051 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-classic51-pinout-008](./r01-classic51-pinout-008.md)

---

**上一篇**：[经典 8051 引脚映射速查表：P3.2（AT89S52）](./r01-classic51-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 引脚映射速查表：P3.1（P89V51RD2）](./r01-classic51-pinout-004.md)
