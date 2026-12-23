---
title: "STC8 引脚映射速查表：低功耗/唤醒（STC8）（STC8A8K64S4A12）"
description: "STC8 引脚映射速查表：低功耗/唤醒（STC8）；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC8 引脚映射速查表：低功耗/唤醒（STC8）（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（STC8）**：复用/功能为 1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SPI**（SPCTL / SPSTAT / SPDAT）：STC8 硬件 SPI 主机/从机；SS 可软件控制，注意 CPOL/CPHA；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P4.0–P4.7** 支持扩展 IO / UART2–UART4 / PWM（按型号）；边界条件：STC8H 有多路串口与 PWM 通道，映射到不同端口；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.4 / P3.5**：复用/功能为 T0/T1 外部输入；电气与使用约束：1T 8051，定时器时钟可选；注意与 12T 兼容计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **USB D-/D+**（STC8H8K64U 硬件 USB（部分型号））：USB 下载/CDC 需 3.3V 稳定供电与正确 D+/D- 走线；并非所有 STC8 都有 USB；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（STC8）** 支持 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4 (I2C_SDA)、SCL=P1.5 (I2C_SCL)；SPI MOSI=P1.5 (SPI_MOSI)、SCK=P1.7 (SPI_SCLK)；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P3.2 / P3.3**：复用/功能为 INT0/INT1 / 下降沿或低电平；电气与使用约束：STC8 支持 4 级中断优先级（IPH/IP）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **看门狗 / 低功耗**（WDT_CONTR / PCON / PCON2）：WDT 溢出复位；空闲/掉电模式唤醒源配置，注意下载时 WDT 影响；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P5.0–P5.5 扩展/复位复用** 支持 GPIO / RESET / 比较器 / 晶振复用（按型号）；边界条件：P5.4 复位复用需选项配置；作 GPIO 后下载/复位电路需注意；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Flash/PSRAM/存储占用（STC8）**：复用/功能为 8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM (15-bit)**（PWMCFG / PWMCR / PWMCKS / PWMxT1/T2 / PWMxCR）：STC8H 增强 PWM 支持多通道、死区、刹车；寄存器组较复杂；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P3.0/P3.1 UART1/ISP** 支持 RXD/TXD / 串口 ISP 下载；边界条件：下载需冷启动；STC8 多串口引脚映射查型号手册；5V TTL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（STC8） | 1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| SPI | SPCTL / SPSTAT / SPDAT | STC8 硬件 SPI 主机/从机；SS 可软件控制，注意 CPOL/CPHA | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P4.0–P4.7 | 扩展 IO / UART2–UART4 / PWM（按型号） | STC8H 有多路串口与 PWM 通道，映射到不同端口 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P3.4 / P3.5 | T0/T1 外部输入 | 1T 8051，定时器时钟可选；注意与 12T 兼容计算 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| USB D-/D+ | STC8H8K64U 硬件 USB（部分型号） | USB 下载/CDC 需 3.3V 稳定供电与正确 D+/D- 走线；并非所有 STC8 都有 USB | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（STC8） | UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4 (I2C_SDA)、SCL=P1.5 (I2C_SCL)；SPI MOSI=P1.5 (SPI_MOSI)、SCK=P1.7 (SPI_SCLK) | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STC8 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（STC8）
}
```

## 使用与核验建议

用于 STC8 项目评审时，可按「低功耗/唤醒（STC8）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STC8A8K64S4A12 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：STC8 硬件 SPI 主机/从机；SS 可软件控制，注意 CPOL/CPHA。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（STC8）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（STC8）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc8-pinout-012](./r01-stc8-pinout-012.md)

---

**上一篇**：[STC8 引脚映射速查表：P4.0–P4.7 扩展口（STC8G1K08A）](./r01-stc8-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：比较器/LVD 引脚（STC8H4K64TL）](./r01-stc8-pinout-004.md)
