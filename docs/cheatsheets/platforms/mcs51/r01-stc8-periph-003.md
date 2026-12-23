---
title: "STC8 外设/寄存器速查表：定时器 0/1（STC8A8K64S4A12）"
description: "STC8 外设/寄存器速查表：定时器 0/1；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64S4A12 / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC8 外设/寄存器速查表：定时器 0/1（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器 0/1**：关键寄存器/接口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；配置与用法：16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；易错/边界：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率。
2. **中断系统** 寄存器组：IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；使用要点：5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；限制条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPI** — 配置入口 SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；边界条件：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PWM / PCA**：关键寄存器/接口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；配置与用法：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；易错/边界：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
5. **硬件 USB（STC8H8K64U 等）** 寄存器组：USB 相关 SFR/中断/端点寄存器；使用要点：STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；限制条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；初始化前先确认外设时钟/引脚复用与复位值。
6. **WDT 看门狗** — 配置入口 WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；STC 内置看门狗，超时复位；可在空闲/掉电模式保持；边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **定时器/串口扩展（STC15/8）**：关键寄存器/接口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；配置与用法：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；易错/边界：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
8. **电源管理 / 时钟** 寄存器组：PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；使用要点：空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；限制条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；初始化前先确认外设时钟/引脚复用与复位值。
9. **EEPROM / IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；边界条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **硬件乘除法 MDU（STC8 等）**：关键寄存器/接口 MD0–MD5 / MDU 控制寄存器；配置与用法：16/32-bit 乘除法硬件加速；用于计量/控制算法；易错/边界：仅部分型号支持；寄存器读写顺序与符号扩展需按手册。
11. **ADC（STC15/STC8）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；限制条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；初始化前先确认外设时钟/引脚复用与复位值。
12. **定时器 2** — 配置入口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；边界条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器 0/1 | TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制） | 16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC） | STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率 |
| 中断系统 | IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON | 5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定 | 中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除 |
| SPI | SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号） | 主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频 | 经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序 |
| PWM / PCA | CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8） | PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车 | PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册 |
| 硬件 USB（STC8H8K64U 等） | USB 相关 SFR/中断/端点寄存器 | STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D- | 仅部分 STC8 型号；固件/驱动/下载工具版本需匹配 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |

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
    // 备注：定时器 0/1
}
```

## 使用与核验建议

把本表当作 STC8 的「定时器 0/1」检查单：硬件上先查 STC8A8K64S4A12 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率。
- 边界条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「定时器 0/1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器 0/1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stc8-periph-011](./r01-stc8-periph-011.md)

---

**上一篇**：[STC8 外设/寄存器速查表：硬件 MDU/乘除法（STC8G1K08A）](./r01-stc8-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：EEPROM/IAP（STC8H4K64TL）](./r01-stc8-periph-004.md)
