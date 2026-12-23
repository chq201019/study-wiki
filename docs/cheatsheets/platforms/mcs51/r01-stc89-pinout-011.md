---
title: "STC89 引脚映射速查表：EA / VPP（STC90C516RD+）"
description: "STC89 引脚映射速查表：EA / VPP；适用 STC90C516RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC90C516RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC89 引脚映射速查表：EA / VPP（STC90C516RD+）

> **适用型号/版本**：STC89（代表型号：STC90C516RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC90C516RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EA / VPP**：复用/功能为程序存储器选择（STC 接高电平使用内部 Flash）；电气与使用约束：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（STC89）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **RST** 支持复位输入（高有效）；边界条件：10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P3.3**：复用/功能为 INT1 / 外部中断 1；电气与使用约束：低电平/下降沿触发（IT1 配置）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P3.6**（WR（外部数据存储器写）/ GPIO）：外部总线控制；不用外部 RAM 时可作 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（STC89）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（STC89）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 STC89C52RC；5V（LE 后缀 3.3V）；P0 开漏需外接上拉；按 STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **VCC / GND**（5V 电源（STC89C52RC 4.0–5.5V））：USB 5V 可直接供；电流可达数十 mA；下载时需断电冷启动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.0–P1.7** 支持 P1 端口 / 通用 IO；P1.0 T2、P1.1 T2EX（部分型号）；边界条件：准双向口，复位后为高电平；作输入前先写 1 到锁存器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ISP 下载**：复用/功能为 P3.0/P3.1 串口 ISP，STC-ISP 冷启动；电气与使用约束：下载失败常见：未冷启动、串口被占用、波特率过高、型号选错、TX/RX 接反。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P3.2**（INT0 / 外部中断 0）：低电平/下降沿触发（IT0 配置）；可作为普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（STC89）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| EA / VPP | 程序存储器选择（STC 接高电平使用内部 Flash） | EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STC89） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| RST | 复位输入（高有效） | 10uF + 10k 上电复位电路；STC 下载需冷启动断电再上电 | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.3 | INT1 / 外部中断 1 | 低电平/下降沿触发（IT1 配置） | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| P3.6 | WR（外部数据存储器写）/ GPIO | 外部总线控制；不用外部 RAM 时可作 IO | 按 STC89 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STC89） | VDD/GND/VDDA/IO 电压域与去耦 | 5V（LE 后缀 3.3V）；P0 开漏需外接上拉；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STC89 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：EA / VPP
}
```

## 使用与核验建议

排查 STC89 的「EA / VPP」问题时，先对照本表确认 STC90C516RD+ 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：EA 接地会执行外部 ROM，多数最小系统需接 VCC/高电平。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「EA / VPP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EA / VPP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc89-pinout-012](./r01-stc89-pinout-012.md)

---

**上一篇**：[STC89 引脚映射速查表：ADC/PWM（型号差异）（STC89C58RD+](./r01-stc89-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 引脚映射速查表：ALE / PSEN（STC89LE52RC (3.3V) · R0](./r01-stc89-pinout-012.md)
