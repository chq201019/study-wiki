---
title: "STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15F2K60S2）"
description: "STC15 引脚映射速查表：串口/总线默认引脚（STC15）；适用 STC15F2K60S2 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15F2K60S2）

> **适用型号/版本**：STC15（代表型号：STC15F2K60S2）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（STC15）**：复用/功能为 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4（软件 I2C）、SCL=P1.5（软件 I2C）；SPI MOSI=P1.5、SCK=P1.7；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.0 / P3.1**（RXD / TXD（UART1）；下载接口）：STC15 串口下载需冷启动（P3.2/P3.3 组合或 P3.0/P3.1 按型号）；5V TTL；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（STC15）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：2.5–5.5V（按型号）；多数 5V 逻辑，P0 可配置推挽/开漏；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **VCC / GND**：复用/功能为 2.5–5.5V（按型号）；电气与使用约束：5V 供电时 GPIO 5V；3.3V 供电时注意外设电平与 ADC 参考。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC_CONTR / ADC_RES**（STC15 10-bit ADC 控制寄存器）：ADC 转换需配置通道、速度与触发；输入电压 0–VCC；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **IRC 时钟 / XTAL** 支持内部 IRC 5–35MHz 可配，或外部晶振；边界条件：STC-ISP 可设置 IRC 频率；串口波特率依赖时钟精度，建议选已校准频率；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（STC15）**：复用/功能为 P3.2/P3.3 ISP 下载 / UART ISP；电气与使用约束：记录 STC15 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM/定时器资源（STC15）**（8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（STC15）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P5.4 / P5.5**：复用/功能为 P5 端口 / RESET 复用（部分型号）；电气与使用约束：P5.4 可作 RESET 或 GPIO，需配置选项；复位脚作 IO 后下载需冷启动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P3.4 / P3.5**（T0 / T1 外部输入或定时器）：1T 模式定时器速度更快；波特率计算与 12T 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P2.0–P2.7** 支持 P2 端口 / 外部总线 / GPIO；边界条件：STC15 可用 XDATA 扩展；注意总线引脚占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（STC15） | UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4（软件 I2C）、SCL=P1.5（软件 I2C）；SPI MOSI=P1.5、SCK=P1.7 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| P3.0 / P3.1 | RXD / TXD（UART1）；下载接口 | STC15 串口下载需冷启动（P3.2/P3.3 组合或 P3.0/P3.1 按型号）；5V TTL | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（STC15） | VDD/GND/VDDA/IO 电压域与去耦 | 2.5–5.5V（按型号）；多数 5V 逻辑，P0 可配置推挽/开漏；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| VCC / GND | 2.5–5.5V（按型号） | 5V 供电时 GPIO 5V；3.3V 供电时注意外设电平与 ADC 参考 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| ADC_CONTR / ADC_RES | STC15 10-bit ADC 控制寄存器 | ADC 转换需配置通道、速度与触发；输入电压 0–VCC | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| IRC 时钟 / XTAL | 内部 IRC 5–35MHz 可配，或外部晶振 | STC-ISP 可设置 IRC 频率；串口波特率依赖时钟精度，建议选已校准频率 | 按 STC15 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* STC15 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：串口/总线默认引脚（STC15）
}
```

## 使用与核验建议

排查 STC15 的「串口/总线默认引脚（STC15）」问题时，先对照本表确认 STC15F2K60S2 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：STC15 串口下载需冷启动（P3.2/P3.3 组合或 P3.0/P3.1 按型号）；5V TTL。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（STC15）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（STC15）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- STC15 用户手册与 STC-ISP v6.92（2026-12 核验）
- Keil C51 v9.61 User's Guide（STC15 器件支持包）
- STC15 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-stc15-pinout-001](./r01-stc15-pinout-001.md)

---

**上一篇**：[STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15W408AS](./r01-stc15-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 引脚映射速查表：P5.4 / P5.5（STC15W4K56S4](./r01-stc15-pinout-007.md)
