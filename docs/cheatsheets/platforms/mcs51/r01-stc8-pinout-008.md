---
title: "STC8 引脚映射速查表：P3.4 / P3.5（STC8H4K64TL）"
description: "STC8 引脚映射速查表：P3.4 / P3.5；适用 STC8H4K64TL 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H4K64TL / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC8 引脚映射速查表：P3.4 / P3.5（STC8H4K64TL）

> **适用型号/版本**：STC8（代表型号：STC8H4K64TL）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H4K64TL（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P3.4 / P3.5**：复用/功能为 T0/T1 外部输入；电气与使用约束：1T 8051，定时器时钟可选；注意与 12T 兼容计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P6/P7 端口（大封装）**（STC8H8K64U 等 LQFP/PDIP 大封装扩展 GPIO）：封装引脚数不同；PCB 封装/引脚分配前核对 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P4.0–P4.7 扩展口** 支持扩展 GPIO / UART2–4 / PWM / SPI（按封装）；边界条件：不同封装引出不同；以具体型号引脚图为准；复用需配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P1.0–P1.7**：复用/功能为 P1 端口 / ADC0–ADC7 / SPI / I2C / PWM；电气与使用约束：STC8H ADC 12-bit；P1.4/P1.5 可作硬件 I2C SDA/SCL（按型号）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源与去耦（STC8）**（VDD/GND/VDDA/IO 电压域与去耦）：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P5.0–P5.5 扩展/复位复用** 支持 GPIO / RESET / 比较器 / 晶振复用（按型号）；边界条件：P5.4 复位复用需选项配置；作 GPIO 后下载/复位电路需注意；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P1.0–P1.7 模拟/数字复用**：复用/功能为 P1 口 / ADC0–ADC7 / 硬件 I2C / SPI / PWM（按型号）；电气与使用约束：模拟输入需配置高阻/ADC 通道；P1.4/P1.5 可作 I2C；外接 5V 设备电平匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（STC8）**（P3.2/P3.3 ISP / USB UCAP / UART ISP / 硬件 USB）：记录 STC8 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.6 / P3.7** 支持 WR/RD 或 GPIO / PWM（按型号）；边界条件：具体复用查 STC8H 数据手册引脚表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（STC8）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **复位/下载触发脚**（RST、P3.2/P3.3 或 USB 下载检测（按型号））：冷启动下载需断电再上电；选项配置不要禁用下载脚/误开 WDT；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **晶振/IRC 引脚** 支持 XTAL1/XTAL2 或内部 IRC 时钟输出；边界条件：IRC 可省晶振但串口精度需选校准频率；外部晶振负载电容；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P3.4 / P3.5 | T0/T1 外部输入 | 1T 8051，定时器时钟可选；注意与 12T 兼容计算 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P6/P7 端口（大封装） | STC8H8K64U 等 LQFP/PDIP 大封装扩展 GPIO | 封装引脚数不同；PCB 封装/引脚分配前核对 datasheet | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P4.0–P4.7 扩展口 | 扩展 GPIO / UART2–4 / PWM / SPI（按封装） | 不同封装引出不同；以具体型号引脚图为准；复用需配置 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | P1 端口 / ADC0–ADC7 / SPI / I2C / PWM | STC8H ADC 12-bit；P1.4/P1.5 可作硬件 I2C SDA/SCL（按型号） | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STC8） | VDD/GND/VDDA/IO 电压域与去耦 | 1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P5.0–P5.5 扩展/复位复用 | GPIO / RESET / 比较器 / 晶振复用（按型号） | P5.4 复位复用需选项配置；作 GPIO 后下载/复位电路需注意 | 按 STC8 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P3.4 / P3.5
}
```

## 使用与核验建议

把本表当作 STC8 的「P3.4 / P3.5」检查单：硬件上先查 STC8H4K64TL 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：1T 8051，定时器时钟可选；注意与 12T 兼容计算。
- 边界条件：封装引脚数不同；PCB 封装/引脚分配前核对 datasheet。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「P3.4 / P3.5」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P3.4 / P3.5」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc8-pinout-007](./r01-stc8-pinout-007.md)

---

**上一篇**：[STC8 引脚映射速查表：P3.0/P3.1 UART1/ISP（STC8A8K64S4A12](./r01-stc8-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：USB D-/D+（STC8H8K64U）](./r01-stc8-pinout-009.md)
