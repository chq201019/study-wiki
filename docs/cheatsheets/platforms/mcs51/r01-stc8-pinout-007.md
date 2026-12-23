---
title: "STC8 引脚映射速查表：P3.0/P3.1 UART1/ISP（STC8A8K64S4A12）"
description: "STC8 引脚映射速查表：P3.0/P3.1 UART1/ISP；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64S4A12 / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC8 引脚映射速查表：P3.0/P3.1 UART1/ISP（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P3.0/P3.1 UART1/ISP**：复用/功能为 RXD/TXD / 串口 ISP 下载；电气与使用约束：下载需冷启动；STC8 多串口引脚映射查型号手册；5V TTL。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（STC8）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P4.0–P4.7 扩展口** 支持扩展 GPIO / UART2–4 / PWM / SPI（按封装）；边界条件：不同封装引出不同；以具体型号引脚图为准；复用需配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **比较器/LVD 引脚**：复用/功能为比较器输入/输出、LVD 检测（按型号）；电气与使用约束：模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **硬件 I2C 引脚**（I2C SDA/SCL（P1.4/P1.5 等，按型号））：需外部上拉 4.7kΩ；I2CCFG/I2CMSCR 配置；从机地址/状态处理；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦** 支持 VCC 1.9–5.5V（按型号）/ GND / UCAP（USB 型号）；边界条件：去耦 100nF+10uF；USB 型号需 UCAP 电容；5V 供电时 IO 5V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC 输入引脚**：复用/功能为 ADC0–ADCx（P1/P0 等，按型号）；电气与使用约束：12-bit ADC；0–VCC；高阻/滤波/参考；未用模拟通道配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（STC8）**（UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4 (I2C_SDA)、SCL=P1.5 (I2C_SCL)；SPI MOSI=P1.5 (SPI_MOSI)、SCK=P1.7 (SPI_SCLK)）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **硬件 SPI 引脚** 支持 SPI MOSI/MISO/SCLK/SS（按型号）；边界条件：SPCTL/SPSTAT/SPDAT；CPOL/CPHA；CS 软件/硬件；SPI 速度；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **看门狗 / 低功耗**：复用/功能为 WDT_CONTR / PCON / PCON2；电气与使用约束：WDT 溢出复位；空闲/掉电模式唤醒源配置，注意下载时 WDT 影响。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（STC8）**（1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P1.0–P1.7** 支持 P1 端口 / ADC0–ADC7 / SPI / I2C / PWM；边界条件：STC8H ADC 12-bit；P1.4/P1.5 可作硬件 I2C SDA/SCL（按型号）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P3.0/P3.1 UART1/ISP | RXD/TXD / 串口 ISP 下载 | 下载需冷启动；STC8 多串口引脚映射查型号手册；5V TTL | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STC8） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P4.0–P4.7 扩展口 | 扩展 GPIO / UART2–4 / PWM / SPI（按封装） | 不同封装引出不同；以具体型号引脚图为准；复用需配置 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 比较器/LVD 引脚 | 比较器输入/输出、LVD 检测（按型号） | 模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 硬件 I2C 引脚 | I2C SDA/SCL（P1.4/P1.5 等，按型号） | 需外部上拉 4.7kΩ；I2CCFG/I2CMSCR 配置；从机地址/状态处理 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦 | VCC 1.9–5.5V（按型号）/ GND / UCAP（USB 型号） | 去耦 100nF+10uF；USB 型号需 UCAP 电容；5V 供电时 IO 5V 逻辑 | 按 STC8 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STC8 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：P3.0/P3.1 UART1/ISP
}
```

## 使用与核验建议

本表用于 STC8 的「P3.0/P3.1 UART1/ISP」核对：先确认供电/共地与 STC8A8K64S4A12 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：下载需冷启动；STC8 多串口引脚映射查型号手册；5V TTL。
- 边界条件：适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「P3.0/P3.1 UART1/ISP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P3.0/P3.1 UART1/ISP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stc8-pinout-005](./r01-stc8-pinout-005.md)

---

**上一篇**：[STC8 引脚映射速查表：P3.0 / P3.1（STC8G1K08A）](./r01-stc8-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：P3.4 / P3.5（STC8H4K64TL）](./r01-stc8-pinout-008.md)
