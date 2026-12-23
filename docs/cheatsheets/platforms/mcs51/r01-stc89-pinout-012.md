---
title: "STC89 引脚映射速查表：ALE / PSEN（STC89LE52RC (3.3V)）"
description: "STC89 引脚映射速查表：ALE / PSEN；适用 STC89LE52RC (3.3V) 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC89 引脚映射速查表：ALE / PSEN（STC89LE52RC (3.3V)）

> **适用型号/版本**：STC89（代表型号：STC89LE52RC (3.3V)）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89LE52RC (3.3V)（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ALE / PSEN**：复用/功能为地址锁存 / 外部程序存储器读选通；电气与使用约束：不用外部总线时悬空或按数据手册处理。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ISP 下载**（P3.0/P3.1 串口 ISP，STC-ISP 冷启动）：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P4 端口（STC89 等）** 支持 P4.0–P4.6 扩展 IO（部分封装）；边界条件：STC89 有 P4 口但部分封装未引出；查数据手册引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.1**：复用/功能为 TXD（串口发送）/ P3.1；电气与使用约束：接 USB-TTL RX；下载时 STC 需冷启动重新上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P1.0–P1.7**（P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号））：准双向口，复位后为高电平；作输入前先写 1 到锁存器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P3.0** 支持 RXD（串口接收）/ P3.0；边界条件：UART 下载与通信共用；接 USB-TTL TX 并共地；5V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（STC89）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P0.0–P0.7**（P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO）：P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（STC89）** 支持 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P2.1（软件 I2C）、SCL=P2.0（软件 I2C）；SPI MOSI=P1.5、SCK=P1.7；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P2.0–P2.7**：复用/功能为 P2 端口 / 高 8 位地址 A8–A15 / 通用 IO；电气与使用约束：访问外部存储器时作地址总线；否则可作普通 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（STC89）**（8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RST** 支持复位输入（高有效）；边界条件：10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ALE / PSEN | 地址锁存 / 外部程序存储器读选通 | 不用外部总线时悬空或按数据手册处理 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| ISP 下载 | P3.0/P3.1 串口 ISP，STC-ISP 冷启动 | 下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P4 端口（STC89 等） | P4.0–P4.6 扩展 IO（部分封装） | STC89 有 P4 口但部分封装未引出；查数据手册引脚图 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.1 | TXD（串口发送）/ P3.1 | 接 USB-TTL RX；下载时 STC 需冷启动重新上电 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号） | 准双向口，复位后为高电平；作输入前先写 1 到锁存器 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.0 | RXD（串口接收）/ P3.0 | UART 下载与通信共用；接 USB-TTL TX 并共地；5V TTL | 按 STC89 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ALE / PSEN
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC89「ALE / PSEN」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC89LE52RC (3.3V) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：不用外部总线时悬空或按数据手册处理。
- 边界条件：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「ALE / PSEN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ALE / PSEN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc89-pinout-002](./r01-stc89-pinout-002.md)

---

**上一篇**：[STC89 引脚映射速查表：EA / VPP（STC90C516RD+）](./r01-stc89-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 移植/验证速查表：从 STC89 迁到 STC8：GPIO 与引脚映射（STC89C](./r01-stc89-porting-001.md)
