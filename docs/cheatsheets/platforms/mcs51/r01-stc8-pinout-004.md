---
title: "STC8 引脚映射速查表：比较器/LVD 引脚（STC8H4K64TL）"
description: "STC8 引脚映射速查表：比较器/LVD 引脚；适用 STC8H4K64TL 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC8 引脚映射速查表：比较器/LVD 引脚（STC8H4K64TL）

> **适用型号/版本**：STC8（代表型号：STC8H4K64TL）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H4K64TL（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **比较器/LVD 引脚**：复用/功能为比较器输入/输出、LVD 检测（按型号）；电气与使用约束：模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.0 / P3.1**（RXD / TXD（UART1）/ ISP 下载）：STC8 支持多路 UART；下载需冷启动或按型号 USB 下载；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P3.2 / P3.3** 支持 INT0/INT1 / 下降沿或低电平；边界条件：STC8 支持 4 级中断优先级（IPH/IP）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（STC8）**：复用/功能为 8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P0.0–P0.7**（P0 端口 / 推挽、准双向、开漏、高阻可配）：通过 PnM1/PnM0 配置模式；5V/3.3V 按供电；复位默认准双向；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（STC8）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **看门狗 / 低功耗**：复用/功能为 WDT_CONTR / PCON / PCON2；电气与使用约束：WDT 溢出复位；空闲/掉电模式唤醒源配置，注意下载时 WDT 影响。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **EEPROM/IAP**（IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR）：IAP 操作需先使能 IAPEN、设置等待时间；擦写期间注意中断与看门狗；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **下载与调试接口（STC8）** 支持 P3.2/P3.3 ISP / USB UCAP / UART ISP / 硬件 USB；边界条件：记录 STC8 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB D+/D-（STC8H8K64U 等）**：复用/功能为硬件 USB 下载/CDC；电气与使用约束：仅部分型号；3.3V 稳定供电与去耦；D+/D- 走线；STC-ISP/驱动版本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源与去耦**（VCC 1.9–5.5V（按型号）/ GND / UCAP（USB 型号））：去耦 100nF+10uF；USB 型号需 UCAP 电容；5V 供电时 IO 5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P5.0–P5.5** 支持扩展 IO / 比较器 / 晶振 / 复位复用；边界条件：P5.4 可能为 RESET；作 GPIO 需配置选项并注意下载；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 比较器/LVD 引脚 | 比较器输入/输出、LVD 检测（按型号） | 模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P3.0 / P3.1 | RXD / TXD（UART1）/ ISP 下载 | STC8 支持多路 UART；下载需冷启动或按型号 USB 下载 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P3.2 / P3.3 | INT0/INT1 / 下降沿或低电平 | STC8 支持 4 级中断优先级（IPH/IP） | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STC8） | 8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| P0.0–P0.7 | P0 端口 / 推挽、准双向、开漏、高阻可配 | 通过 PnM1/PnM0 配置模式；5V/3.3V 按供电；复位默认准双向 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STC8） | VDD/GND/VDDA/IO 电压域与去耦 | 1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STC8 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：比较器/LVD 引脚
}
```

## 使用与核验建议

排查 STC8 的「比较器/LVD 引脚」问题时，先对照本表确认 STC8H4K64TL 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册。
- 边界条件：STC8 支持多路 UART；下载需冷启动或按型号 USB 下载。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「比较器/LVD 引脚」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「比较器/LVD 引脚」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc8-pinout-014](./r01-stc8-pinout-014.md)

---

**上一篇**：[STC8 引脚映射速查表：低功耗/唤醒（STC8）（STC8A8K64S4A12](./r01-stc8-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：P1.0–P1.7 模拟/数字复用（STC8H8K64U ·](./r01-stc8-pinout-005.md)
