---
title: "8051 工具链与下载外设/寄存器速查表：ADC（STC15/STC8）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）"
description: "8051 工具链与下载外设/寄存器速查表：ADC（STC15/STC8）；适用 AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6"
sources:
  - "Keil C51 User's Guide (v9.61)"
  - "SDCC 4.4.0 Compiler Manual & MCS51 Port"
  - "STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation"
  - "8051 工具链与下载 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 8051 工具链与下载外设/寄存器速查表：ADC（STC15/STC8）（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）

> **适用型号/版本**：8051 工具链与下载（代表型号：AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U（8051 工具链与下载）
- 芯片/内核：8051 8-bit（多型号统一工具链）
- 存储/SDK 版本：按目标型号（CODE/XDATA/DATA 空间限制不同）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6
- 文档版本：Keil C51 User's Guide (v9.61)
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC（STC15/STC8）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；易错/边界：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
2. **定时器/串口扩展（STC15/8）** 寄存器组：AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；使用要点：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；限制条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册；初始化前先确认外设时钟/引脚复用与复位值。
3. **WDT 看门狗** — 配置入口 WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；STC 内置看门狗，超时复位；可在空闲/掉电模式保持；边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **定时器 0/1/2**：关键寄存器/接口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；配置与用法：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；易错/边界：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
5. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；使用要点：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；限制条件：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **硬件 USB（STC8H8K64U 等）** — 配置入口 USB 相关 SFR/中断/端点寄存器；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；边界条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **STC ISP 下载**：关键寄存器/接口 STC-ISP 串口协议；冷启动握手；配置与用法：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；易错/边界：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用。
8. **定时器 2** 寄存器组：T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；使用要点：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；限制条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM / PCA** — 配置入口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；边界条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **定时器 0/1**：关键寄存器/接口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；配置与用法：16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；易错/边界：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率。
11. **电源管理 / 时钟** 寄存器组：PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；使用要点：空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；限制条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；初始化前先确认外设时钟/引脚复用与复位值。
12. **PCA/PWM** — 配置入口 CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；边界条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC（STC15/STC8） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号 | 经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC |
| 定时器/串口扩展（STC15/8） | AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4 | STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多 | 寄存器名/位定义随型号不同；需用对应型号头文件与手册 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |
| 硬件 USB（STC8H8K64U 等） | USB 相关 SFR/中断/端点寄存器 | STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D- | 仅部分 STC8 型号；固件/驱动/下载工具版本需匹配 |

## 命令 / 代码片段

```c
/* 8051 工具链与下载 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：ADC（STC15/STC8）
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 8051 工具链与下载「ADC（STC15/STC8）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
- 边界条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 8051 工具链与下载对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC（STC15/STC8）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC（STC15/STC8）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Keil C51 User's Guide (v9.61)
- SDCC 4.4.0 Compiler Manual & MCS51 Port
- STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation
- 8051 工具链与下载 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-mcs51-toolchain-periph-004](./r01-mcs51-toolchain-periph-004.md)

---

**上一篇**：[8051 工具链与下载外设/寄存器速查表：定时器 0/1/2（Keil C51 / SDCC](./r01-mcs51-toolchain-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载外设/寄存器速查表：电源管理 / 时钟（Keil C51 / SDCC](./r01-mcs51-toolchain-periph-004.md)
