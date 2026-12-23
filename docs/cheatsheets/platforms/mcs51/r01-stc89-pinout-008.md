---
title: "STC89 引脚映射速查表：XTAL1 / XTAL2（STC89LE52RC (3.3V)）"
description: "STC89 引脚映射速查表：XTAL1 / XTAL2；适用 STC89LE52RC (3.3V) 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89LE52RC (3.3V) / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC89 引脚映射速查表：XTAL1 / XTAL2（STC89LE52RC (3.3V)）

> **适用型号/版本**：STC89（代表型号：STC89LE52RC (3.3V)）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89LE52RC (3.3V)（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **XTAL1 / XTAL2**：复用/功能为外部晶振（11.0592MHz 或 12MHz）；电气与使用约束：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（STC89）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P4 端口（STC89 等）** 支持 P4.0–P4.6 扩展 IO（部分封装）；边界条件：STC89 有 P4 口但部分封装未引出；查数据手册引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P0.0–P0.7**：复用/功能为 P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO；电气与使用约束：P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（STC89）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 STC89C52RC；5V（LE 后缀 3.3V）；P0 开漏需外接上拉；按 STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P2.0–P2.7** 支持 P2 端口 / 高 8 位地址 A8–A15 / 通用 IO；边界条件：访问外部存储器时作地址总线；否则可作普通 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（STC89）**：复用/功能为 5V（LE 后缀 3.3V）；P0 开漏需外接上拉；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P3.5**（T1 / 定时器 1 外部输入）：也常作串口波特率发生器（Timer1）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ALE / PSEN** 支持地址锁存 / 外部程序存储器读选通；边界条件：不用外部总线时悬空或按数据手册处理；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（STC89）**：复用/功能为冷启动 ISP（P3.0/P3.1） / UART ISP；电气与使用约束：记录 STC89 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（STC89）**（8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P1.0–P1.7** 支持 P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号）；边界条件：准双向口，复位后为高电平；作输入前先写 1 到锁存器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| XTAL1 / XTAL2 | 外部晶振（11.0592MHz 或 12MHz） | 11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STC89） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P4 端口（STC89 等） | P4.0–P4.6 扩展 IO（部分封装） | STC89 有 P4 口但部分封装未引出；查数据手册引脚图 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P0.0–P0.7 | P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO | P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STC89） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STC89C52RC；5V（LE 后缀 3.3V）；P0 开漏需外接上拉；按 STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P2.0–P2.7 | P2 端口 / 高 8 位地址 A8–A15 / 通用 IO | 访问外部存储器时作地址总线；否则可作普通 IO | 按 STC89 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：XTAL1 / XTAL2
}
```

## 使用与核验建议

在 STC89LE52RC (3.3V) 上落实「XTAL1 / XTAL2」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「XTAL1 / XTAL2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「XTAL1 / XTAL2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc89-pinout-005](./r01-stc89-pinout-005.md)

---

**上一篇**：[STC89 引脚映射速查表：P1.0–P1.7（STC90C516RD+）](./r01-stc89-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 引脚映射速查表：电源与去耦（STC89）（STC89C52RC）](./r01-stc89-pinout-009.md)
