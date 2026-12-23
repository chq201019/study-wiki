---
title: "经典 8051 引脚映射速查表：ALE / PSEN（AT89C51）"
description: "经典 8051 引脚映射速查表：ALE / PSEN；适用 AT89C51 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 经典 8051 引脚映射速查表：ALE / PSEN（AT89C51）

> **适用型号/版本**：经典 8051（代表型号：AT89C51）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89C51（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ALE / PSEN**：复用/功能为地址锁存 / 外部程序存储器读选通；电气与使用约束：不用外部总线时悬空或按数据手册处理。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（经典 8051）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（经典 8051）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.4**：复用/功能为 T0 / 定时器 0 外部输入；电气与使用约束：定时/计数模式选择 C/T；外部脉冲计数输入。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **XTAL1 / XTAL2**（外部晶振（11.0592MHz 或 12MHz））：11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **下载与调试接口（经典 8051）** 支持冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1)；边界条件：记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P3.6**：复用/功能为 WR（外部数据存储器写）/ GPIO；电气与使用约束：外部总线控制；不用外部 RAM 时可作 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P3.5**（T1 / 定时器 1 外部输入）：也常作串口波特率发生器（Timer1）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.7** 支持 RD（外部数据存储器读）/ GPIO；边界条件：外部总线控制；不用外部 RAM 时可作 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P3.3**：复用/功能为 INT1 / 外部中断 1；电气与使用约束：低电平/下降沿触发（IT1 配置）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P3.1**（TXD（串口发送）/ P3.1）：接 USB-TTL RX；下载时 STC 需冷启动重新上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（经典 8051）** 支持 8051 8-bit，12T 架构，11.0592/12 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ALE / PSEN | 地址锁存 / 外部程序存储器读选通 | 不用外部总线时悬空或按数据手册处理 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（经典 8051） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（经典 8051） | VDD/GND/VDDA/IO 电压域与去耦 | 5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| P3.4 | T0 / 定时器 0 外部输入 | 定时/计数模式选择 C/T；外部脉冲计数输入 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| XTAL1 / XTAL2 | 外部晶振（11.0592MHz 或 12MHz） | 11.0592MHz 可得到精确标准波特率；12T 模式定时器计数 = Fosc/12 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（经典 8051） | 冷启动 ISP / RST 高有效 / UART ISP (P3.0/P3.1) | 记录经典 8051 下载/调试引脚、电平与工具链（Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按经典 8051 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ALE / PSEN
}
```

## 使用与核验建议

用于经典 8051 项目评审时，可按「ALE / PSEN」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 AT89C51 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：不用外部总线时悬空或按数据手册处理。
- 边界条件：适用 AT89C51；5V（STC89C52 4.0–5.5V）；TTL 5V 逻辑，3.3V 外设需电平匹配；按 Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「ALE / PSEN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ALE / PSEN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-classic51-pinout-002](./r01-classic51-pinout-002.md)

---

**上一篇**：[经典 8051 引脚映射速查表：P3.1（P89V51RD2）](./r01-classic51-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 引脚映射速查表：P3.2（AT89S52）](./r01-classic51-pinout-006.md)
