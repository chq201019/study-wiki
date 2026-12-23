---
title: "STC8 API 对照速查表：定时器/计数器外部计数（STC8A8K64S4A12）"
description: "STC8 API 对照速查表：定时器/计数器外部计数；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64S4A12 / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 官方 SDK API 参考与例程（2026-12 核验）"
---

# STC8 API 对照速查表：定时器/计数器外部计数（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/计数器外部计数**：Keil C51：`Keil: TMOD 设置 C/T 位；T0/T1 引脚 P3.4/P3.5 输入计数`；SDCC：`SDCC: 相同；STC 扩展定时器/T 引脚映射按型号`；差异/注意：外部脉冲频率上限/最小脉宽；GATE 门控；计数溢出中断；施密特/电平兼容。
2. **UART 初始化/发送** — Keil C51 写法：Keil: SCON = 0x50; TMOD |= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0;；SDCC 写法：SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等；迁移边界：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发；注意初始化顺序/时钟与错误返回。
3. **外部中断配置**：Keil C51 → Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0；SDCC → SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0)；关键差异：INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除；封装时保留统一错误码与超时。
4. **定时器初始化**：Keil C51：`Keil: TMOD = 0x01; TH0 = 0xFC; TL0 = 0x18; TR0 = 1; ET0 = 1;`；SDCC：`SDCC: 相同 SFR 名（REG51.H）；STC: AUXR / T4T3M 等扩展`；差异/注意：12T 与 STC 1T 模式时钟不同；初值重算；中断需 EA=1；STC15/8 需查 AUXR 分频。
5. **看门狗** — Keil C51 写法：Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR |= 0x10; / 喂狗；SDCC 写法：SDCC: 相同；经典 8051 无内置 WDT；迁移边界：STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为；注意初始化顺序/时钟与错误返回。
6. **低功耗/空闲模式**：Keil C51 → Keil: PCON |= 0x01; / IDL 空闲；PCON |= 0x02; / PD 掉电；SDCC → SDCC: 相同；STC8 可能有 PCON2/额外控制；关键差异：进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数；封装时保留统一错误码与超时。
7. **UART 接收中断**：Keil C51：`Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } }`；SDCC：`SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } }`；差异/注意：RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差。
8. **I2C 主机（软件模拟）** — Keil C51 写法：Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序；SDCC 写法：SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...）；迁移边界：需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU；注意初始化顺序/时钟与错误返回。
9. **EEPROM/IAP 读写**：Keil C51 → Keil (STC8): IAP_DATA/ADDRH/L/CMD/TRIG/CONTR；触发 0x46→0xB9；SDCC → SDCC: 相同 SFR；查对应 STC 头文件；关键差异：IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护；封装时保留统一错误码与超时。
10. **STC8 硬件 USB（部分型号）**：Keil C51：`Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程`；SDCC：`SDCC: 对应头文件/寄存器；需确认支持`；差异/注意：仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配。
11. **8051 与 STC 扩展外设对照** — Keil C51 写法：经典 8051: 仅 Timer0/1、UART、4 端口；STC15/8: 额外 ADC/PWM/SPI/I2C/UART2–4/LVD/WDT；SDCC 写法：对应库/头文件按型号（STC15.H/STC8H.H）；迁移边界：从 STC89 迁到 STC15/8 时寄存器名/时钟模式/中断号变化；需逐项改初始化与波特率公式；注意初始化顺序/时钟与错误返回。
12. **定时器中断 ISR**：Keil C51 → Keil: void t0_isr(void) interrupt 1 { TH0=..; TL0=..; }；SDCC → SDCC: void t0_isr(void) __interrupt(1)；关键差异：中断号/向量：T0=1、T1=3、T2=5；需重装初值（模式 0/1）；ISR 简短；STC15/8 更多定时器中断号查头文件；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| 定时器/计数器外部计数 | Keil: TMOD 设置 C/T 位；T0/T1 引脚 P3.4/P3.5 输入计数 | SDCC: 相同；STC 扩展定时器/T 引脚映射按型号 | 外部脉冲频率上限/最小脉宽；GATE 门控；计数溢出中断；施密特/电平兼容 |
| UART 初始化/发送 | Keil: SCON = 0x50; TMOD \|= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0; | SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等 | SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发 |
| 外部中断配置 | Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0 | SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0) | INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除 |
| 定时器初始化 | Keil: TMOD = 0x01; TH0 = 0xFC; TL0 = 0x18; TR0 = 1; ET0 = 1; | SDCC: 相同 SFR 名（REG51.H）；STC: AUXR / T4T3M 等扩展 | 12T 与 STC 1T 模式时钟不同；初值重算；中断需 EA=1；STC15/8 需查 AUXR 分频 |
| 看门狗 | Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR \|= 0x10; / 喂狗 | SDCC: 相同；经典 8051 无内置 WDT | STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为 |
| 低功耗/空闲模式 | Keil: PCON \|= 0x01; / IDL 空闲；PCON \|= 0x02; / PD 掉电 | SDCC: 相同；STC8 可能有 PCON2/额外控制 | 进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数 |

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
    // 备注：定时器/计数器外部计数
}
```

## 使用与核验建议

本页聚焦 STC8 的「定时器/计数器外部计数」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC8A8K64S4A12 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：外部脉冲频率上限/最小脉宽；GATE 门控；计数溢出中断；施密特/电平兼容。
- 边界条件：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「定时器/计数器外部计数」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器/计数器外部计数」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-stc8-api-006](./r01-stc8-api-006.md)

---

**上一篇**：[STC8 API 对照速查表：8051 与 STC 扩展外设对照（STC8G1K08A · R0](./r01-stc8-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 错误码速查表：STC89/经典 8051 程序超 64KB 或 XDATA 溢出（ST](./r01-stc8-error-001.md)
