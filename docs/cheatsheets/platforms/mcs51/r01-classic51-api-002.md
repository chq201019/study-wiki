---
title: "经典 8051 API 对照速查表：端口定义/输出（AT89S52）"
description: "经典 8051 API 对照速查表：端口定义/输出；适用 AT89S52 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52 / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 官方 SDK API 参考与例程（2026-12 核验）"
---

# 经典 8051 API 对照速查表：端口定义/输出（AT89S52）

> **适用型号/版本**：经典 8051（代表型号：AT89S52）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **端口定义/输出**：Keil C51：`Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;`；SDCC：`SDCC: __sfr __at(0x90) P1; __sbit __at(0x90) LED; LED = 0; / <8051.h>/<STC8H.H>`；差异/注意：Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器。
2. **PWM 输出** — Keil C51 写法：Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH；SDCC 写法：SDCC: 同 SFR；软件 PWM 用定时器+GPIO；迁移边界：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算；注意初始化顺序/时钟与错误返回。
3. **定时器中断 ISR**：Keil C51 → Keil: void t0_isr(void) interrupt 1 { TH0=..; TL0=..; }；SDCC → SDCC: void t0_isr(void) __interrupt(1)；关键差异：中断号/向量：T0=1、T1=3、T2=5；需重装初值（模式 0/1）；ISR 简短；STC15/8 更多定时器中断号查头文件；封装时保留统一错误码与超时。
4. **ADC 读取**：Keil C51：`Keil (STC8): ADC_CONTR = ...; while(!(ADC_CONTR & 0x20)); result = (ADC_RES<<4)|(ADC_RESL);`；SDCC：`SDCC: 同 SFR 名（使用 STC8 头文件）；STC15 用 P1ASF/ADC_CONTR/10-bit`；差异/注意：STC15 10-bit、STC8 12-bit；通道/速度/输入高阻配置；经典 8051 无内置 ADC，需外接 ADC0832 等。
5. **看门狗** — Keil C51 写法：Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR |= 0x10; / 喂狗；SDCC 写法：SDCC: 相同；经典 8051 无内置 WDT；迁移边界：STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为；注意初始化顺序/时钟与错误返回。
6. **I2C 主机（软件模拟）**：Keil C51 → Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序；SDCC → SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...）；关键差异：需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU；封装时保留统一错误码与超时。
7. **低功耗/空闲模式**：Keil C51：`Keil: PCON |= 0x01; // IDL 空闲；PCON |= 0x02; // PD 掉电`；SDCC：`SDCC: 相同；STC8 可能有 PCON2/额外控制`；差异/注意：进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数。
8. **8051 与 STC 扩展外设对照** — Keil C51 写法：经典 8051: 仅 Timer0/1、UART、4 端口；STC15/8: 额外 ADC/PWM/SPI/I2C/UART2–4/LVD/WDT；SDCC 写法：对应库/头文件按型号（STC15.H/STC8H.H）；迁移边界：从 STC89 迁到 STC15/8 时寄存器名/时钟模式/中断号变化；需逐项改初始化与波特率公式；注意初始化顺序/时钟与错误返回。
9. **SPI 收发**：Keil C51 → Keil (STC8): SPCTL/SPSTAT/SPDAT 配置与读写；经典用软件 SPI；SDCC → SDCC: 同 SFR 名；软件 SPI GPIO 模拟；关键差异：STC8 硬件 SPI 主机/从机；CPOL/CPHA/SSIG；CS 软件控制；软件 SPI 注意 SCK 相位；封装时保留统一错误码与超时。
10. **UART 初始化/发送**：Keil C51：`Keil: SCON = 0x50; TMOD |= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0;`；SDCC：`SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等`；差异/注意：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发。
11. **定时器初始化** — Keil C51 写法：Keil: TMOD = 0x01; TH0 = 0xFC; TL0 = 0x18; TR0 = 1; ET0 = 1;；SDCC 写法：SDCC: 相同 SFR 名（REG51.H）；STC: AUXR / T4T3M 等扩展；迁移边界：12T 与 STC 1T 模式时钟不同；初值重算；中断需 EA=1；STC15/8 需查 AUXR 分频；注意初始化顺序/时钟与错误返回。
12. **UART 接收中断**：Keil C51 → Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } }；SDCC → SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } }；关键差异：RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| 端口定义/输出 | Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0; | SDCC: __sfr __at(0x90) P1; __sbit __at(0x90) LED; LED = 0; / <8051.h>/<STC8H.H> | Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器 |
| PWM 输出 | Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH | SDCC: 同 SFR；软件 PWM 用定时器+GPIO | STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算 |
| 定时器中断 ISR | Keil: void t0_isr(void) interrupt 1 { TH0=..; TL0=..; } | SDCC: void t0_isr(void) __interrupt(1) | 中断号/向量：T0=1、T1=3、T2=5；需重装初值（模式 0/1）；ISR 简短；STC15/8 更多定时器中断号查头文件 |
| ADC 读取 | Keil (STC8): ADC_CONTR = ...; while(!(ADC_CONTR & 0x20)); result = (ADC_RES<<4)\|(ADC_RESL); | SDCC: 同 SFR 名（使用 STC8 头文件）；STC15 用 P1ASF/ADC_CONTR/10-bit | STC15 10-bit、STC8 12-bit；通道/速度/输入高阻配置；经典 8051 无内置 ADC，需外接 ADC0832 等 |
| 看门狗 | Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR \|= 0x10; / 喂狗 | SDCC: 相同；经典 8051 无内置 WDT | STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为 |
| I2C 主机（软件模拟） | Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序 | SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...） | 需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU |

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
    // 备注：端口定义/输出
}
```

## 使用与核验建议

用于经典 8051 项目评审时，可按「端口定义/输出」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 AT89S52 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器。
- 边界条件：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「端口定义/输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「端口定义/输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）
- Keil C51 User's Guide & 8051 Instruction Set Manual
- 经典 8051 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-classic51-api-001](./r01-classic51-api-001.md)

---

**上一篇**：[经典 8051 API 对照速查表：UART 初始化/发送（AT89C51）](./r01-classic51-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 API 对照速查表：UART 接收中断（STC89C52RC](./r01-classic51-api-003.md)
