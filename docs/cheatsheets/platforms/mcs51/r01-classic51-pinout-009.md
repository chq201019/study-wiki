---
title: "经典 8051 引脚映射速查表：ADC/PWM（型号差异）（AT89C51）"
description: "经典 8051 引脚映射速查表：ADC/PWM（型号差异）；适用 AT89C51 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 经典 8051 引脚映射速查表：ADC/PWM（型号差异）（AT89C51）

> **适用型号/版本**：经典 8051（代表型号：AT89C51）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89C51（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM（型号差异）**：复用/功能为 STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有；电气与使用约束：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（经典 8051）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（经典 8051）** 支持冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1)；边界条件：记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **EA / VPP**：复用/功能为程序存储器选择（STC 接高电平使用内部 Flash）；电气与使用约束：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **VCC / GND**（5V 电源（STC89C52RC 4.0–5.5V））：USB 5V 可直接供；电流可达数十 mA；下载时需断电冷启动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P4 端口（STC89 等）** 支持 P4.0–P4.6 扩展 IO（部分封装）；边界条件：STC89 有 P4 口但部分封装未引出；查数据手册引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ISP 下载**：复用/功能为 P3.0/P3.1 串口 ISP，STC-ISP 冷启动；电气与使用约束：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P3.4**（T0 / 定时器 0 外部输入）：定时/计数模式选择 C/T；外部脉冲计数输入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.7** 支持 RD（外部数据存储器读）/ GPIO；边界条件：外部总线控制；不用外部 RAM 时可作 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **XTAL1 / XTAL2**：复用/功能为外部晶振（11.0592MHz 或 12MHz）；电气与使用约束：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P2.0–P2.7**（P2 端口 / 高 8 位地址 A8–A15 / 通用 IO）：访问外部存储器时作地址总线；否则可作普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（经典 8051）** 支持 8051 8-bit，12T 架构，11.0592/12 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/PWM（型号差异） | STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有 | 迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（经典 8051） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（经典 8051） | 冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1) | 记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| EA / VPP | 程序存储器选择（STC 接高电平使用内部 Flash） | EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| VCC / GND | 5V 电源（STC89C52RC 4.0–5.5V） | USB 5V 可直接供；电流可达数十 mA；下载时需断电冷启动 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| P4 端口（STC89 等） | P4.0–P4.6 扩展 IO（部分封装） | STC89 有 P4 口但部分封装未引出；查数据手册引脚图 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |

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

本表用于经典 8051 的「ADC/PWM（型号差异）」核对：先确认供电/共地与 AT89C51 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。
- 边界条件：适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC/PWM（型号差异）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-classic51-pinout-001](./r01-classic51-pinout-001.md)

---

**上一篇**：[经典 8051 引脚映射速查表：ADC/模拟输入（经典 8051）（P89V51RD2 · R0](./r01-classic51-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 引脚映射速查表：串口/总线默认引脚（经典 8051）（AT89S52](./r01-classic51-pinout-010.md)
