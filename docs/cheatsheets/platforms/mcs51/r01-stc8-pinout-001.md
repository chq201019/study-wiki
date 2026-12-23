---
title: "STC8 引脚映射速查表：USB / 下载 / VCC（STC8H8K64U）"
description: "STC8 引脚映射速查表：USB / 下载 / VCC；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC8 引脚映射速查表：USB / 下载 / VCC（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB / 下载 / VCC**：复用/功能为 STC8H 部分支持 USB 下载；UART ISP 需冷启动；电气与使用约束：STC8 头文件需包含正确型号的 .H；Keil C51 与 STC8 器件包更新；供电 1.9–5.5V 按型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（STC8）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **看门狗 / 低功耗** 支持 WDT_CONTR / PCON / PCON2；边界条件：WDT 溢出复位；空闲/掉电模式唤醒源配置，注意下载时 WDT 影响；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（STC8）**：复用/功能为 8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（STC8）**（P3.2/P3.3 ISP / USB UCAP / UART ISP / 硬件 USB）：记录 STC8 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电气与驱动能力（STC8）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（STC8）**：复用/功能为 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4 (I2C_SDA)、SCL=P1.5 (I2C_SCL)；SPI MOSI=P1.5 (SPI_MOSI)、SCK=P1.7 (SPI_SCLK)；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **比较器/LVD 引脚**（比较器输入/输出、LVD 检测（按型号））：模拟阈值/中断配置；低功耗唤醒；查具体型号数据手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.0–P1.7** 支持 P1 端口 / ADC0–ADC7 / SPI / I2C / PWM；边界条件：STC8H ADC 12-bit；P1.4/P1.5 可作硬件 I2C SDA/SCL（按型号）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC/模拟输入（STC8）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC 输入引脚**（ADC0–ADCx（P1/P0 等，按型号））：12-bit ADC；0–VCC；高阻/滤波/参考；未用模拟通道配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P4.0–P4.7** 支持扩展 IO / UART2–UART4 / PWM（按型号）；边界条件：STC8H 有多路串口与 PWM 通道，映射到不同端口；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| USB / 下载 / VCC | STC8H 部分支持 USB 下载；UART ISP 需冷启动 | STC8 头文件需包含正确型号的 .H；Keil C51 与 STC8 器件包更新；供电 1.9–5.5V 按型号 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（STC8） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 看门狗 / 低功耗 | WDT_CONTR / PCON / PCON2 | WDT 溢出复位；空闲/掉电模式唤醒源配置，注意下载时 WDT 影响 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（STC8） | 8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（STC8） | P3.2/P3.3 ISP / USB UCAP / UART ISP / 硬件 USB | 记录 STC8 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 STC8 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STC8） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STC8 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：USB / 下载 / VCC
}
```

## 使用与核验建议

在 STC8H8K64U 上落实「USB / 下载 / VCC」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：STC8 头文件需包含正确型号的 .H；Keil C51 与 STC8 器件包更新；供电 1.9–5.5V 按型号。
- 边界条件：适用 STC8H8K64U；1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；按 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「USB / 下载 / VCC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB / 下载 / VCC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc8-pinout-008](./r01-stc8-pinout-008.md)

---

**上一篇**：[STC8 外设/寄存器速查表：UART 串口（STC8A8K64S4A12）](./r01-stc8-periph-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：P4.0–P4.7 扩展口（STC8G1K08A）](./r01-stc8-pinout-002.md)
