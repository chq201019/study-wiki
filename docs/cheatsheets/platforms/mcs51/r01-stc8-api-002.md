---
title: "STC8 API 对照速查表：硬件 I2C 主机（STC8G1K08A）"
description: "STC8 API 对照速查表：硬件 I2C 主机；适用 STC8G1K08A 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8G1K08A / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 官方 SDK API 参考与例程（2026-12 核验）"
---

# STC8 API 对照速查表：硬件 I2C 主机（STC8G1K08A）

> **适用型号/版本**：STC8（代表型号：STC8G1K08A）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8G1K08A（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **硬件 I2C 主机**：Keil C51：`Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作`；SDCC：`SDCC: 同 SFR 名（STC8 头文件）`；差异/注意：需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异。
2. **PWM 输出** — Keil C51 写法：Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH；SDCC 写法：SDCC: 同 SFR；软件 PWM 用定时器+GPIO；迁移边界：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算；注意初始化顺序/时钟与错误返回。
3. **外部中断配置**：Keil C51 → Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0；SDCC → SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0)；关键差异：INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除；封装时保留统一错误码与超时。
4. **STC8 硬件 USB（部分型号）**：Keil C51：`Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程`；SDCC：`SDCC: 对应头文件/寄存器；需确认支持`；差异/注意：仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配。
5. **编译器差异（Keil vs SDCC）** — Keil C51 写法：Keil: `sfr`/`sbit`/`interrupt n`/`using n`/`_nop_()`/`bit`；`<reg51.h>`；SDCC 写法：SDCC: `__sfr __at`/`__sbit __at`/`__interrupt(n)`/`__using(n)`/`__asm nop __endasm`；`<8051.h>`；迁移边界：代码移植需替换关键字/中断语法/延时/内联汇编；两编译器优化/寄存器分配不同；中断号核对；注意初始化顺序/时钟与错误返回。
6. **端口定义/输出**：Keil C51 → Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;；SDCC → SDCC: __sfr __at(0x90) P1; __sbit __at(0x90) LED; LED = 0; / <8051.h>/<STC8H.H>；关键差异：Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器；封装时保留统一错误码与超时。
7. **ADC 读取**：Keil C51：`Keil (STC8): ADC_CONTR = ...; while(!(ADC_CONTR & 0x20)); result = (ADC_RES<<4)|(ADC_RESL);`；SDCC：`SDCC: 同 SFR 名（使用 STC8 头文件）；STC15 用 P1ASF/ADC_CONTR/10-bit`；差异/注意：STC15 10-bit、STC8 12-bit；通道/速度/输入高阻配置；经典 8051 无内置 ADC，需外接 ADC0832 等。
8. **SDCC 内存空间修饰** — Keil C51 写法：Keil: data/idata/xdata/pdata/code 关键字；指针存储类型；SDCC 写法：SDCC: __data/__idata/__xdata/__pdata/__code；__near/__far 指针；迁移边界：大数组/字库放 code；大缓冲放 xdata；8051 内部 RAM 极小注意 DATA 溢出；SDCC/Keil 语法需转换；注意初始化顺序/时钟与错误返回。
9. **Keil 中断嵌套/优先级**：Keil C51 → Keil: IP/IE；`using 1` 切换寄存器组；void isr interrupt 1 using 1；SDCC → SDCC: __interrupt(1) __using(1)；优先级设置 IP/IPH（STC）；关键差异：8051 默认两级优先级；STC15/8 有 IPH/IP1H 等 4 级；寄存器组切换节省压栈但注意函数调用；封装时保留统一错误码与超时。
10. **8051 与 STC 扩展外设对照**：Keil C51：`经典 8051: 仅 Timer0/1、UART、4 端口；STC15/8: 额外 ADC/PWM/SPI/I2C/UART2–4/LVD/WDT`；SDCC：`对应库/头文件按型号（STC15.H/STC8H.H）`；差异/注意：从 STC89 迁到 STC15/8 时寄存器名/时钟模式/中断号变化；需逐项改初始化与波特率公式。
11. **UART 接收中断** — Keil C51 写法：Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } }；SDCC 写法：SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } }；迁移边界：RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差；注意初始化顺序/时钟与错误返回。
12. **EEPROM/IAP 读写**：Keil C51 → Keil (STC8): IAP_DATA/ADDRH/L/CMD/TRIG/CONTR；触发 0x46→0xB9；SDCC → SDCC: 相同 SFR；查对应 STC 头文件；关键差异：IAP 操作期间关中断/清狗；扇区擦除/字节写；不同型号 EEPROM 大小/寄存器不同；掉电保护；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| 硬件 I2C 主机 | Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作 | SDCC: 同 SFR 名（STC8 头文件） | 需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异 |
| PWM 输出 | Keil (STC8): PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；STC15 PCA CCAPM/CCAPnH | SDCC: 同 SFR；软件 PWM 用定时器+GPIO | STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算 |
| 外部中断配置 | Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0 | SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0) | INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除 |
| STC8 硬件 USB（部分型号） | Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程 | SDCC: 对应头文件/寄存器；需确认支持 | 仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配 |
| 编译器差异（Keil vs SDCC） | Keil: 'sfr'/'sbit'/'interrupt n'/'using n'/'_nop_'/'bit'；'<reg51.h>' | SDCC: '__sfr __at'/'__sbit __at'/'__interrupt(n)'/'__using(n)'/'__asm nop __endasm'；'<8051.h>' | 代码移植需替换关键字/中断语法/延时/内联汇编；两编译器优化/寄存器分配不同；中断号核对 |
| 端口定义/输出 | Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0; | SDCC: __sfr __at(0x90) P1; __sbit __at(0x90) LED; LED = 0; / <8051.h>/<STC8H.H> | Keil 与 SDCC 关键字/头文件不同；8051 P0 开漏；位数/位寻址地址；STC 端口模式寄存器 |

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
    // 备注：硬件 I2C 主机
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC8「硬件 I2C 主机」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC8G1K08A 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异。
- 边界条件：STC8H 增强 PWM 多通道/死区；STC15 PCA；经典无硬件 PWM 需软件模拟；频率/占空比计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「硬件 I2C 主机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「硬件 I2C 主机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-stc8-api-003](./r01-stc8-api-003.md)

---

**上一篇**：[STC8 API 对照速查表：SPI 收发（STC8H8K64U）](./r01-stc8-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 API 对照速查表：端口定义/输出（STC8A8K64S4A12）](./r01-stc8-api-003.md)
