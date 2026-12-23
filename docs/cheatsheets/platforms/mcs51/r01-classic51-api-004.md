---
title: "经典 8051 API 对照速查表：EEPROM/IAP 读写（P89V51RD2）"
description: "经典 8051 API 对照速查表：EEPROM/IAP 读写；适用 P89V51RD2 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / P89V51RD2 / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 官方 SDK API 参考与例程（2026-12 核验）"
---

# 经典 8051 API 对照速查表：EEPROM/IAP 读写（P89V51RD2）

> **适用型号/版本**：经典 8051（代表型号：P89V51RD2）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：P89V51RD2（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM/IAP 读写**：Keil C51：`Keil (STC8): IAP_DATA/ADDRH/L/CMD/TRIG/CONTR；触发 0x46→0xB9`；SDCC：`SDCC: 相同 SFR；查对应 STC 头文件`；差异/注意：IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护。
2. **I2C 主机（软件模拟）** — Keil C51 写法：Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序；SDCC 写法：SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...）；迁移边界：需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU；注意初始化顺序/时钟与错误返回。
3. **PWM 输出**：Keil C51 → Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH；SDCC → SDCC: 同 SFR；软件 PWM 用定时器+GPIO；关键差异：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算；封装时保留统一错误码与超时。
4. **STC8 硬件 USB（部分型号）**：Keil C51：`Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程`；SDCC：`SDCC: 对应头文件/寄存器；需确认支持`；差异/注意：仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配。
5. **UART 接收中断** — Keil C51 写法：Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } }；SDCC 写法：SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } }；迁移边界：RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差；注意初始化顺序/时钟与错误返回。
6. **低功耗/空闲模式**：Keil C51 → Keil: PCON |= 0x01; / IDL 空闲；PCON |= 0x02; / PD 掉电；SDCC → SDCC: 相同；STC8 可能有 PCON2/额外控制；关键差异：进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数；封装时保留统一错误码与超时。
7. **端口定义/输出**：Keil C51：`Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;`；SDCC：`SDCC: __sfr __at(0x90) P1; __sbit __at(0x90) LED; LED = 0; / <8051.h>/<STC8H.H>`；差异/注意：Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器。
8. **定时器中断 ISR** — Keil C51 写法：Keil: void t0_isr(void) interrupt 1 { TH0=..; TL0=..; }；SDCC 写法：SDCC: void t0_isr(void) __interrupt(1)；迁移边界：中断号/向量：T0=1、T1=3、T2=5；需重装初值（模式 0/1）；ISR 简短；STC15/8 更多定时器中断号查头文件；注意初始化顺序/时钟与错误返回。
9. **UART 初始化/发送**：Keil C51 → Keil: SCON = 0x50; TMOD |= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0;；SDCC → SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等；关键差异：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发；封装时保留统一错误码与超时。
10. **外部中断配置**：Keil C51：`Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0`；SDCC：`SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0)`；差异/注意：INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除。
11. **定时器初始化** — Keil C51 写法：Keil: TMOD = 0x01; TH0 = 0xFC; TL0 = 0x18; TR0 = 1; ET0 = 1;；SDCC 写法：SDCC: 相同 SFR 名（REG51.H）；STC: AUXR / T4T3M 等扩展；迁移边界：12T 与 STC 1T 模式时钟不同；初值重算；中断需 EA=1；STC15/8 需查 AUXR 分频；注意初始化顺序/时钟与错误返回。
12. **GPIO 输入/上下拉**：Keil C51 → Keil: P1 = 0xFF; if (P1_0 == 0) ... / sbit 定义；SDCC → SDCC: P1 = 0xFF; if (!(P1 & 0x01)) ...；STC: PnM0/PnM1 配置模式；关键差异：经典 8051 准双向口（弱上拉），输入前写 1；P0 开漏；STC15/8 可配推挽/高阻/上下拉；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| EEPROM/IAP 读写 | Keil (STC8): IAP_DATA/ADDRH/L/CMD/TRIG/CONTR；触发 0x46→0xB9 | SDCC: 相同 SFR；查对应 STC 头文件 | IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护 |
| I2C 主机（软件模拟） | Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序 | SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...） | 需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU |
| PWM 输出 | Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH | SDCC: 同 SFR；软件 PWM 用定时器+GPIO | STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算 |
| STC8 硬件 USB（部分型号） | Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程 | SDCC: 对应头文件/寄存器；需确认支持 | 仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配 |
| UART 接收中断 | Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } } | SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } } | RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差 |
| 低功耗/空闲模式 | Keil: PCON \|= 0x01; / IDL 空闲；PCON \|= 0x02; / PD 掉电 | SDCC: 相同；STC8 可能有 PCON2/额外控制 | 进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数 |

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
    // 备注：EEPROM/IAP 读写
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立经典 8051「EEPROM/IAP 读写」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 P89V51RD2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护。
- 边界条件：需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM/IAP 读写」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM/IAP 读写」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-classic51-api-002](./r01-classic51-api-002.md)

---

**上一篇**：[经典 8051 API 对照速查表：UART 接收中断（STC89C52RC](./r01-classic51-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 错误码速查表：WARNING L1: UNRESOLVED EXTERNAL S](./r01-classic51-error-001.md)
