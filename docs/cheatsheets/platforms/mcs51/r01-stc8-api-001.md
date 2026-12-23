---
title: "STC8 API 对照速查表：SPI 收发（STC8H8K64U）"
description: "STC8 API 对照速查表：SPI 收发；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 官方 SDK API 参考与例程（2026-12 核验）"
---

# STC8 API 对照速查表：SPI 收发（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 收发**：Keil C51：`Keil (STC8): SPCTL/SPSTAT/SPDAT 配置与读写；经典用软件 SPI`；SDCC：`SDCC: 同 SFR 名；软件 SPI GPIO 模拟`；差异/注意：STC8 硬件 SPI 主机/从机；CPOL/CPHA/SSIG；CS 软件控制；软件 SPI 注意 SCK 相位。
2. **增强 PWM** — Keil C51 写法：Keil C51: PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；SDCC 写法：SDCC: 同 SFR；软件 PWM 备选；迁移边界：15-bit PWM/多通道/死区/刹车；时钟源/分频；引脚映射按型号；注意初始化顺序/时钟与错误返回。
3. **I2C 主机（软件模拟）**：Keil C51 → Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序；SDCC → SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...）；关键差异：需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU；封装时保留统一错误码与超时。
4. **8051 与 STC 扩展外设对照**：Keil C51：`经典 8051: 仅 Timer0/1、UART、4 端口；STC15/8: 额外 ADC/PWM/SPI/I2C/UART2–4/LVD/WDT`；SDCC：`对应库/头文件按型号（STC15.H/STC8H.H）`；差异/注意：从 STC89 迁到 STC15/8 时寄存器名/时钟模式/中断号变化；需逐项改初始化与波特率公式。
5. **硬件 I2C 主机** — Keil C51 写法：Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作；SDCC 写法：SDCC: 同 SFR 名（STC8 头文件）；迁移边界：需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异；注意初始化顺序/时钟与错误返回。
6. **SDCC 内存空间修饰**：Keil C51 → Keil: data/idata/xdata/pdata/code 关键字；指针存储类型；SDCC → SDCC: __data/__idata/__xdata/__pdata/__code；__near/__far 指针；关键差异：大数组/字库放 code；大缓冲放 xdata；8051 内部 RAM 极小注意 DATA 溢出；SDCC/Keil 语法需转换；封装时保留统一错误码与超时。
7. **UART 初始化/发送**：Keil C51：`Keil: SCON = 0x50; TMOD |= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0;`；SDCC：`SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等`；差异/注意：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发。
8. **定时器/计数器外部计数** — Keil C51 写法：Keil: TMOD 设置 C/T 位；T0/T1 引脚 P3.4/P3.5 输入计数；SDCC 写法：SDCC: 相同；STC 扩展定时器/T 引脚映射按型号；迁移边界：外部脉冲频率上限/最小脉宽；GATE 门控；计数溢出中断；施密特/电平兼容；注意初始化顺序/时钟与错误返回。
9. **PWM 输出**：Keil C51 → Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH；SDCC → SDCC: 同 SFR；软件 PWM 用定时器+GPIO；关键差异：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算；封装时保留统一错误码与超时。
10. **定时器中断 ISR**：Keil C51：`Keil: void t0_isr(void) interrupt 1 { TH0=..; TL0=..; }`；SDCC：`SDCC: void t0_isr(void) __interrupt(1)`；差异/注意：中断号/向量：T0=1、T1=3、T2=5；需重装初值（模式 0/1）；ISR 简短；STC15/8 更多定时器中断号查头文件。
11. **ADC 读取** — Keil C51 写法：Keil (STC8): ADC_CONTR = ...; while(!(ADC_CONTR & 0x20)); result = (ADC_RES<<4)|(ADC_RESL);；SDCC 写法：SDCC: 同 SFR 名（使用 STC8 头文件）；STC15 用 P1ASF/ADC_CONTR/10-bit；迁移边界：STC15 10-bit、STC8 12-bit；通道/速度/输入高阻配置；经典 8051 无内置 ADC，需外接 ADC0832 等；注意初始化顺序/时钟与错误返回。
12. **EEPROM/IAP 读写**：Keil C51 → Keil (STC8): IAP_DATA/ADDRH/L/CMD/TRIG/CONTR；触发 0x46→0xB9；SDCC → SDCC: 相同 SFR；查对应 STC 头文件；关键差异：IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| SPI 收发 | Keil (STC8): SPCTL/SPSTAT/SPDAT 配置与读写；经典用软件 SPI | SDCC: 同 SFR 名；软件 SPI GPIO 模拟 | STC8 硬件 SPI 主机/从机；CPOL/CPHA/SSIG；CS 软件控制；软件 SPI 注意 SCK 相位 |
| 增强 PWM | Keil C51: PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置 | SDCC: 同 SFR；软件 PWM 备选 | 15-bit PWM/多通道/死区/刹车；时钟源/分频；引脚映射按型号 |
| I2C 主机（软件模拟） | Keil: sbit SDA=P2^1; sbit SCL=P2^0; 延时+SDA/SCL 时序 | SDCC: __sbit 定义；或 STC8 硬件 I2C（I2CCFG/I2CMSCR/...） | 需上拉 4.7kΩ；软件 I2C 需准确延时/应答；STC8 硬件 I2C 寄存器复杂但省 CPU |
| 8051 与 STC 扩展外设对照 | 经典 8051: 仅 Timer0/1、UART、4 端口；STC15/8: 额外 ADC/PWM/SPI/I2C/UART2–4/LVD/WDT | 对应库/头文件按型号（STC15.H/STC8H.H） | 从 STC89 迁到 STC15/8 时寄存器名/时钟模式/中断号变化；需逐项改初始化与波特率公式 |
| 硬件 I2C 主机 | Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作 | SDCC: 同 SFR 名（STC8 头文件） | 需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异 |
| SDCC 内存空间修饰 | Keil: data/idata/xdata/pdata/code 关键字；指针存储类型 | SDCC: __data/__idata/__xdata/__pdata/__code；__near/__far 指针 | 大数组/字库放 code；大缓冲放 xdata；8051 内部 RAM 极小注意 DATA 溢出；SDCC/Keil 语法需转换 |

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
    // 备注：SPI 收发
}
```

## 使用与核验建议

排查 STC8 的「SPI 收发」问题时，先对照本表确认 STC8H8K64U 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：STC8 硬件 SPI 主机/从机；CPOL/CPHA/SSIG；CS 软件控制；软件 SPI 注意 SCK 相位。
- 边界条件：15-bit PWM/多通道/死区/刹车；时钟源/分频；引脚映射按型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「SPI 收发」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 收发」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-stc8-api-007](./r01-stc8-api-007.md)

---

**上一篇**：[8051 工具链与下载模块接线速查表：I2C OLED SSD1306（软件 I2C）（AT8](./r01-mcs51-toolchain-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 API 对照速查表：硬件 I2C 主机（STC8G1K08A）](./r01-stc8-api-002.md)
