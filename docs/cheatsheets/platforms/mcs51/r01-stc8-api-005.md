---
title: "STC8 API 对照速查表：低功耗/空闲模式（STC8H8K64U）"
description: "STC8 API 对照速查表：低功耗/空闲模式；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC8 API 对照速查表：低功耗/空闲模式（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：API 对照（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/空闲模式**：Keil C51：`Keil: PCON |= 0x01; // IDL 空闲；PCON |= 0x02; // PD 掉电`；SDCC：`SDCC: 相同；STC8 可能有 PCON2/额外控制`；差异/注意：进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数。
2. **Keil 中断嵌套/优先级** — Keil C51 写法：Keil: IP/IE；`using 1` 切换寄存器组；void isr interrupt 1 using 1；SDCC 写法：SDCC: __interrupt(1) __using(1)；优先级设置 IP/IPH（STC）；迁移边界：8051 默认两级优先级；STC15/8 有 IPH/IP1H 等 4 级；寄存器组切换节省压栈但注意函数调用；注意初始化顺序/时钟与错误返回。
3. **STC8 硬件 USB（部分型号）**：Keil C51 → Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程；SDCC → SDCC: 对应头文件/寄存器；需确认支持；关键差异：仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配；封装时保留统一错误码与超时。
4. **硬件 I2C 主机**：Keil C51：`Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作`；SDCC：`SDCC: 同 SFR 名（STC8 头文件）`；差异/注意：需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异。
5. **外部中断配置** — Keil C51 写法：Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0；SDCC 写法：SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0)；迁移边界：INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除；注意初始化顺序/时钟与错误返回。
6. **看门狗**：Keil C51 → Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR |= 0x10; / 喂狗；SDCC → SDCC: 相同；经典 8051 无内置 WDT；关键差异：STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为；封装时保留统一错误码与超时。
7. **UART 初始化/发送**：Keil C51：`Keil: SCON = 0x50; TMOD |= 0x20; TH1 = 0xFD; TR1 = 1; TI = 1; SBUF = ch; while(!TI); TI = 0;`；SDCC：`SDCC: 相同；STC15/8 多串口 S2CON/SADDR/IE2/ES2 等`；差异/注意：SMOD 波特率加倍位 PCON；11.0592MHz 常用；STC15/8 1T/多串口寄存器不同；中断方式收发。
8. **ADC 读取** — Keil C51 写法：Keil (STC8): ADC_CONTR = ...; while(!(ADC_CONTR & 0x20)); result = (ADC_RES<<4)|(ADC_RESL);；SDCC 写法：SDCC: 同 SFR 名（使用 STC8 头文件）；STC15 用 P1ASF/ADC_CONTR/10-bit；迁移边界：STC15 10-bit、STC8 12-bit；通道/速度/输入高阻配置；经典 8051 无内置 ADC，需外接 ADC0832 等；注意初始化顺序/时钟与错误返回。
9. **增强 PWM**：Keil C51 → Keil C51: PWMCFG/PWMCR/PWMCKS/PWMxT1/PWMxT2/PWMxCR 配置；SDCC → SDCC: 同 SFR；软件 PWM 备选；关键差异：15-bit PWM/多通道/死区/刹车；时钟源/分频；引脚映射按型号；封装时保留统一错误码与超时。
10. **定时器初始化**：Keil C51：`Keil: TMOD = 0x01; TH0 = 0xFC; TL0 = 0x18; TR0 = 1; ET0 = 1;`；SDCC：`SDCC: 相同 SFR 名（REG51.H）；STC: AUXR / T4T3M 等扩展`；差异/注意：12T 与 STC 1T 模式时钟不同；初值重算；中断需 EA=1；STC15/8 需查 AUXR 分频。
11. **UART 接收中断** — Keil C51 写法：Keil: void uart_isr(void) interrupt 4 { if(RI){ RI=0; data=SBUF; } }；SDCC 写法：SDCC: void uart_isr(void) __interrupt(4) { if(RI){ RI=0; data=SBUF; } }；迁移边界：RI/TI 共用中断 4，需分别判断/清除；接收中断中处理/缓冲；波特率误差；注意初始化顺序/时钟与错误返回。
12. **GPIO 输入/上下拉**：Keil C51 → Keil: P1 = 0xFF; if (P1_0 == 0) ... / sbit 定义；SDCC → SDCC: P1 = 0xFF; if (!(P1 & 0x01)) ...；STC: PnM0/PnM1 配置模式；关键差异：经典 8051 准双向口（弱上拉），输入前写 1；P0 开漏；STC15/8 可配推挽/高阻/上下拉；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Keil C51） | API B（SDCC） | 差异/注意 |
| --- | --- | --- | --- |
| 低功耗/空闲模式 | Keil: PCON \|= 0x01; / IDL 空闲；PCON \|= 0x02; / PD 掉电 | SDCC: 相同；STC8 可能有 PCON2/额外控制 | 进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数 |
| Keil 中断嵌套/优先级 | Keil: IP/IE；'using 1' 切换寄存器组；void isr interrupt 1 using 1 | SDCC: __interrupt(1) __using(1)；优先级设置 IP/IPH（STC） | 8051 默认两级优先级；STC15/8 有 IPH/IP1H 等 4 级；寄存器组切换节省压栈但注意函数调用 |
| STC8 硬件 USB（部分型号） | Keil (STC8H8K64U): USB 相关 SFR/中断/端点配置；STC USB 库/例程 | SDCC: 对应头文件/寄存器；需确认支持 | 仅部分型号带 USB；3.3V 供电/D+/D- 走线；下载/CDC 协议与 STC-ISP 版本匹配 |
| 硬件 I2C 主机 | Keil C51: STC8 I2CMSCR/I2CMSST/I2CCFG/I2CDR 寄存器操作 | SDCC: 同 SFR 名（STC8 头文件） | 需上拉 4.7kΩ；启动/发送/接收/停止状态机；硬件 I2C 与软件模拟差异 |
| 外部中断配置 | Keil: IT0=1; EX0=1; EA=1; void int0_isr(void) interrupt 0 | SDCC: IT0=1; EX0=1; EA=1; void int0_isr(void) __interrupt(0) | INT0=P3.2 中断号 0，INT1=P3.3 中断号 2；下降沿 ITx=1/低电平 ITx=0；INT0/1 标志 IE0/IE1 自动清除 |
| 看门狗 | Keil (STC): WDT_CONTR = 0x34; / EN_WDT + 预分频；WDT_CONTR \|= 0x10; / 喂狗 | SDCC: 相同；经典 8051 无内置 WDT | STC WDT 位定义/分频/喂狗序列按手册；下载选项也可能启用 WDT；低功耗下行为 |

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
    // 备注：低功耗/空闲模式
}
```

## 使用与核验建议

把本表当作 STC8 的「低功耗/空闲模式」检查单：硬件上先查 STC8H8K64U 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：进入掉电前配置唤醒中断/复位；晶振/IRC 停止与唤醒时间；WDT 在低功耗可能继续计数。
- 边界条件：8051 默认两级优先级；STC15/8 有 IPH/IP1H 等 4 级；寄存器组切换节省压栈但注意函数调用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/空闲模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/空闲模式」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-stc8-api-002](./r01-stc8-api-002.md)

---

**上一篇**：[STC8 API 对照速查表：Keil 中断嵌套/优先级（STC8H4K64TL](./r01-stc8-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 API 对照速查表：8051 与 STC 扩展外设对照（STC8G1K08A · R0](./r01-stc8-api-006.md)
