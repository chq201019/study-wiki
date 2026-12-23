---
title: "8051 工具链与下载引脚映射速查表：EA / VPP（Keil C51 / SDCC / STC-ISP）"
description: "8051 工具链与下载引脚映射速查表：EA / VPP；适用 Keil C51 / SDCC / STC-ISP 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / Keil C51 / SDCC / STC-ISP / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6"
sources:
  - "Keil C51 User's Guide (v9.61)"
  - "SDCC 4.4.0 Compiler Manual & MCS51 Port"
  - "STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation"
  - "8051 工具链与下载 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 8051 工具链与下载引脚映射速查表：EA / VPP（Keil C51 / SDCC / STC-ISP）

> **适用型号/版本**：8051 工具链与下载（代表型号：Keil C51 / SDCC / STC-ISP）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Keil C51 / SDCC / STC-ISP（8051 工具链与下载）
- 芯片/内核：8051 8-bit（多型号统一工具链）
- 存储/SDK 版本：按目标型号（CODE/XDATA/DATA 空间限制不同）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6
- 文档版本：Keil C51 User's Guide (v9.61)
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EA / VPP**：复用/功能为程序存储器选择（STC 接高电平使用内部 Flash）；电气与使用约束：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Flash/PSRAM/存储占用（8051 工具链与下载）**（按目标型号（CODE/XDATA/DATA 空间限制不同））：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P3.0** 支持 RXD（串口接收）/ P3.0；边界条件：UART 下载与通信共用；接 USB-TTL TX 并共地；5V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.5**：复用/功能为 T1 / 定时器 1 外部输入；电气与使用约束：也常作串口波特率发生器（Timer1）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **XTAL1 / XTAL2**（外部晶振（11.0592MHz 或 12MHz））：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P0.0–P0.7** 支持 P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO；边界条件：P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（8051 工具链与下载）**：复用/功能为 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P2.1、SCL=P2.0；SPI MOSI=P1.5、SCK=P1.7；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P2.0–P2.7**（P2 端口 / 高 8 位地址 A8–A15 / 通用 IO）：访问外部存储器时作地址总线；否则可作普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（8051 工具链与下载）** 支持 8051 8-bit（多型号统一工具链） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P4 端口（STC89 等）**：复用/功能为 P4.0–P4.6 扩展 IO（部分封装）；电气与使用约束：STC89 有 P4 口但部分封装未引出；查数据手册引脚图。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ISP 下载**（P3.0/P3.1 串口 ISP，STC-ISP 冷启动）：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（8051 工具链与下载）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| EA / VPP | 程序存储器选择（STC 接高电平使用内部 Flash） | EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平 | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（8051 工具链与下载） | 按目标型号（CODE/XDATA/DATA 空间限制不同） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |
| P3.0 | RXD（串口接收）/ P3.0 | UART 下载与通信共用；接 USB-TTL TX 并共地；5V TTL | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |
| P3.5 | T1 / 定时器 1 外部输入 | 也常作串口波特率发生器（Timer1） | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |
| XTAL1 / XTAL2 | 外部晶振（11.0592MHz 或 12MHz） | 11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12 | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |
| P0.0–P0.7 | P0 端口 / 外部总线 A0–A7/D0–D7 / 通用 IO | P0 为开漏输出，作普通 GPIO 高电平必须外接 10kΩ 上拉；驱动 LED 低电平点亮 | 按 8051 工具链与下载数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* 8051 工具链与下载 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：EA / VPP
}
```

## 使用与核验建议

用于 8051 工具链与下载项目评审时，可按「EA / VPP」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Keil C51 / SDCC / STC-ISP 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平。
- 边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 8051 工具链与下载对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「EA / VPP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EA / VPP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Keil C51 User's Guide (v9.61)
- SDCC 4.4.0 Compiler Manual & MCS51 Port
- STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation
- 8051 工具链与下载 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-mcs51-toolchain-pinout-005](./r01-mcs51-toolchain-pinout-005.md)

---

**上一篇**：[8051 工具链与下载引脚映射速查表：P4 端口（STC89 等）（AT89S52 / STC](./r01-mcs51-toolchain-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载移植/验证速查表：从 STC15 迁到 STC8：GPIO 与引脚映射（](./r01-mcs51-toolchain-porting-001.md)
