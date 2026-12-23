---
title: "STC15 引脚映射速查表：ADC/模拟输入（STC15）（STC15W408AS）"
description: "STC15 引脚映射速查表：ADC/模拟输入（STC15）；适用 STC15W408AS 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W408AS / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC15 引脚映射速查表：ADC/模拟输入（STC15）（STC15W408AS）

> **适用型号/版本**：STC15（代表型号：STC15W408AS）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W408AS（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入（STC15）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.0–P1.7**（P1 端口 / ADC0–ADC7（部分封装）/ CCP / 通用 IO）：STC15 10-bit ADC 通道；可用 P1ASF 配置模拟功能；5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **IRC 时钟 / XTAL** 支持内部 IRC 5–35MHz 可配，或外部晶振；边界条件：STC-ISP 可设置 IRC 频率；串口波特率依赖时钟精度，建议选已校准频率；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P5 端口**：复用/功能为 P5.0–P5.5 扩展 IO / 比较器输出等；电气与使用约束：部分引脚为晶振脚或复位复用；核对型号引脚表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电气与驱动能力（STC15）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（STC15）** 支持 2.5–5.5V（按型号）；多数 5V 逻辑，P0 可配置推挽/开漏；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P3.4 / P3.5**：复用/功能为 T0 / T1 外部输入或定时器；电气与使用约束：1T 模式定时器速度更快；波特率计算与 12T 不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PCA / PWM**（CCON、CMOD、CCAPMn、CL/CH、CCAPnL/H）：PWM 频率由 PCA 时钟与 8/10 位模式决定；注意引脚映射；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **VCC / GND** 支持 2.5–5.5V（按型号）；边界条件：5V 供电时 GPIO 5V；3.3V 供电时注意外设电平与 ADC 参考；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC_CONTR / ADC_RES**：复用/功能为 STC15 10-bit ADC 控制寄存器；电气与使用约束：ADC 转换需配置通道、速度与触发；输入电压 0–VCC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（STC15）**（2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/总线默认引脚（STC15）** 支持 UART TX=P3.1 (TXD)、RX=P3.0 (RXD)；I2C SDA=P1.4（软件 I2C）、SCL=P1.5（软件 I2C）；SPI MOSI=P1.5、SCK=P1.7；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/模拟输入（STC15） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | P1 端口 / ADC0–ADC7（部分封装）/ CCP / 通用 IO | STC15 10-bit ADC 通道；可用 P1ASF 配置模拟功能；5V 逻辑 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| IRC 时钟 / XTAL | 内部 IRC 5–35MHz 可配，或外部晶振 | STC-ISP 可设置 IRC 频率；串口波特率依赖时钟精度，建议选已校准频率 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| P5 端口 | P5.0–P5.5 扩展 IO / 比较器输出等 | 部分引脚为晶振脚或复位复用；核对型号引脚表 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（STC15） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（STC15） | 2.5–5.5V（按型号）；多数 5V 逻辑，P0 可配置推挽/开漏 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 STC15 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：ADC/模拟输入（STC15）
}
```

## 使用与核验建议

本表用于 STC15 的「ADC/模拟输入（STC15）」核对：先确认供电/共地与 STC15W408AS 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：STC15 10-bit ADC 通道；可用 P1ASF 配置模拟功能；5V 逻辑。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「ADC/模拟输入（STC15）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/模拟输入（STC15）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc15-pinout-003](./r01-stc15-pinout-003.md)

---

**上一篇**：[STC15 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC15W204S · R](./r01-stc15-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 引脚映射速查表：VCC / GND（STC15F2K60S2）](./r01-stc15-pinout-002.md)
