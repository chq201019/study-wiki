---
title: "STC89 引脚映射速查表：低功耗/唤醒（STC89）（STC89C52RC）"
description: "STC89 引脚映射速查表：低功耗/唤醒（STC89）；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC89 引脚映射速查表：低功耗/唤醒（STC89）（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（STC89）**：复用/功能为 5V（LE 后缀 3.3V）；P0 开漏需外接上拉；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/PWM（型号差异）**（STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有）：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **XTAL1 / XTAL2** 支持外部晶振（11.0592MHz 或 12MHz）；边界条件：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（STC89）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ISP 下载**（P3.0/P3.1 串口 ISP，STC-ISP 冷启动）：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P3.1** 支持 TXD（串口发送）/ P3.1；边界条件：接 USB-TTL RX；下载时 STC 需冷启动重新上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（STC89）**：复用/功能为 8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P3.2**（INT0 / 外部中断 0）：低电平/下降沿触发（IT0 配置）；可作为普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.5** 支持 T1 / 定时器 1 外部输入；边界条件：也常作串口波特率发生器（Timer1）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **VCC / GND**：复用/功能为 5V 电源（STC89C52RC 4.0–5.5V）；电气与使用约束：USB 5V 可直接供；电流可达数十 mA；下载时需断电冷启动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P3.3**（INT1 / 外部中断 1）：低电平/下降沿触发（IT1 配置）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P2.0–P2.7** 支持 P2 端口 / 高 8 位地址 A8–A15 / 通用 IO；边界条件：访问外部存储器时作地址总线；否则可作普通 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（STC89） | 5V（LE 后缀 3.3V）；P0 开漏需外接上拉 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| ADC/PWM（型号差异） | STC89 基础型号无内置 ADC/PWM；STC12/15/8 才有 | 迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| XTAL1 / XTAL2 | 外部晶振（11.0592MHz 或 12MHz） | 11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STC89） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| ISP 下载 | P3.0/P3.1 串口 ISP，STC-ISP 冷启动 | 下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.1 | TXD（串口发送）/ P3.1 | 接 USB-TTL RX；下载时 STC 需冷启动重新上电 | 按 STC89 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（STC89）
}
```

## 使用与核验建议

本页聚焦 STC89 的「低功耗/唤醒（STC89）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC89C52RC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：迁移到 STC15/STC8 时注意新增 ADC/PWM/SPI/I2C 寄存器与引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（STC89）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（STC89）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc89-pinout-003](./r01-stc89-pinout-003.md)

---

**上一篇**：[STC89 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（STC89LE52RC](./r01-stc89-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 引脚映射速查表：引脚分配与 strapping 检查（STC89）（STC89C58](./r01-stc89-pinout-002.md)
