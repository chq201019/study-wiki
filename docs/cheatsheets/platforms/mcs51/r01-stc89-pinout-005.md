---
title: "STC89 引脚映射速查表：RST（STC89C52RC）"
description: "STC89 引脚映射速查表：RST；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C52RC / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC89 引脚映射速查表：RST（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RST**：复用/功能为复位输入（高有效）；电气与使用约束：10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.4**（T0 / 定时器 0 外部输入）：定时/计数模式选择 C/T；外部脉冲计数输入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P3.1** 支持 TXD（串口发送）/ P3.1；边界条件：接 USB-TTL RX；下载时 STC 需冷启动重新上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（STC89）**：复用/功能为 8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **EA / VPP**（程序存储器选择（STC 接高电平使用内部 Flash））：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P4 端口（STC89 等）** 支持 P4.0–P4.6 扩展 IO（部分封装）；边界条件：STC89 有 P4 口但部分封装未引出；查数据手册引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P3.7**：复用/功能为 RD（外部数据存储器读）/ GPIO；电气与使用约束：外部总线控制；不用外部 RAM 时可作 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P1.0–P1.7**（P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号））：准双向口，复位后为高电平；作输入前先写 1 到锁存器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（STC89）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **XTAL1 / XTAL2**：复用/功能为外部晶振（11.0592MHz 或 12MHz）；电气与使用约束：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（STC89）**（UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P2.1（软件 I2C）、SCL=P2.0（软件 I2C）；SPI MOSI=P1.5、SCK=P1.7）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（STC89）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RST | 复位输入（高有效） | 10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.4 | T0 / 定时器 0 外部输入 | 定时/计数模式选择 C/T；外部脉冲计数输入 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.1 | TXD（串口发送）/ P3.1 | 接 USB-TTL RX；下载时 STC 需冷启动重新上电 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（STC89） | 8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| EA / VPP | 程序存储器选择（STC 接高电平使用内部 Flash） | EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P4 端口（STC89 等） | P4.0–P4.6 扩展 IO（部分封装） | STC89 有 P4 口但部分封装未引出；查数据手册引脚图 | 按 STC89 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：RST
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STC89 的「RST」往往牵涉时钟、复用与电平三处约束，STC89C52RC 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电。
- 边界条件：定时/计数模式选择 C/T；外部脉冲计数输入。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「RST」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RST」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc89-pinout-011](./r01-stc89-pinout-011.md)

---

**上一篇**：[STC89 引脚映射速查表：电气与驱动能力（STC89）（STC89LE52RC (3.3V)](./r01-stc89-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 引脚映射速查表：下载与调试接口（STC89）（STC89C58RD+](./r01-stc89-pinout-006.md)
