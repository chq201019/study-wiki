---
title: "STC15 引脚映射速查表：RST / 下载（STC15W204S）"
description: "STC15 引脚映射速查表：RST / 下载；适用 STC15W204S 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W204S / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# STC15 引脚映射速查表：RST / 下载（STC15W204S）

> **适用型号/版本**：STC15（代表型号：STC15W204S）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W204S（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：引脚映射（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RST / 下载**：复用/功能为上电复位 / 串口冷启动下载；电气与使用约束：下载失败检查：P3.0/P3.1 反接、未断电冷启动、STC-ISP 型号/波特率、CH340 驱动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.2 / P1.3**（CCP2 / CCP3 按型号；通用 IO）：具体 CCP 引脚按封装与型号查数据手册；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（STC15）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PCA / PWM**：复用/功能为 CCON、CMOD、CCAPMn、CL/CH、CCAPnL/H；电气与使用约束：PWM 频率由 PCA 时钟与 8/10 位模式决定；注意引脚映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P4 端口**（P4.0–P4.7 扩展 IO（部分封装））：不同封装引出不同；画板前核对 LQFP/DIP/SOP 引脚图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **中断** 支持 IE/IP/IPH、INT0/INT1/T0/T1/UART/PCA/ADC；边界条件：STC15 中断向量与优先级寄存器 IPH 扩展；Keil 中断号查头文件；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（STC15）**：复用/功能为 P3.2/P3.3 ISP 下载 / UART ISP；电气与使用约束：记录 STC15 下载/调试引脚、电平与工具链（Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P1.0–P1.7**（P1 端口 / ADC0–ADC7（部分封装）/ CCP / 通用 IO）：STC15 10-bit ADC 通道；可用 P1ASF 配置模拟功能；5V 逻辑；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P3.2 / P3.3** 支持 INT0/INT1 / 串口 ISP 触发（部分型号）；边界条件：STC15 下载检测脚与 STC89 不同，按型号手册接线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P1.0 / P1.1**：复用/功能为 CCP0 / CCP1（PCA/PWM 捕获比较）；电气与使用约束：PCA 可输出 PWM；时钟源与分频配置见 CCON/CMOD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（STC15）**（2.5–5.5V（按型号）；多数 5V 逻辑，P0 可配置推挽/开漏）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P3.4 / P3.5** 支持 T0 / T1 外部输入或定时器；边界条件：1T 模式定时器速度更快；波特率计算与 12T 不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RST / 下载 | 上电复位 / 串口冷启动下载 | 下载失败检查：P3.0/P3.1 反接、未断电冷启动、STC-ISP 型号/波特率、CH340 驱动 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| P1.2 / P1.3 | CCP2 / CCP3 按型号；通用 IO | 具体 CCP 引脚按封装与型号查数据手册 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（STC15） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| PCA / PWM | CCON、CMOD、CCAPMn、CL/CH、CCAPnL/H | PWM 频率由 PCA 时钟与 8/10 位模式决定；注意引脚映射 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| P4 端口 | P4.0–P4.7 扩展 IO（部分封装） | 不同封装引出不同；画板前核对 LQFP/DIP/SOP 引脚图 | 按 STC15 数据手册确认默认功能/上下拉后使用 |
| 中断 | IE/IP/IPH、INT0/INT1/T0/T1/UART/PCA/ADC | STC15 中断向量与优先级寄存器 IPH 扩展；Keil 中断号查头文件 | 按 STC15 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：RST / 下载
}
```

## 使用与核验建议

本页聚焦 STC15 的「RST / 下载」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC15W204S 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：下载失败检查：P3.0/P3.1 反接、未断电冷启动、STC-ISP 型号/波特率、CH340 驱动。
- 边界条件：具体 CCP 引脚按封装与型号查数据手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「RST / 下载」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RST / 下载」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-stc15-pinout-009](./r01-stc15-pinout-009.md)

---

**上一篇**：[STC15 引脚映射速查表：P3.2 / P3.3（STC15W4K56S4](./r01-stc15-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 引脚映射速查表：串口/总线默认引脚（STC15）（STC15W408AS](./r01-stc15-pinout-005.md)
