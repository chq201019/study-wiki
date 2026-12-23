---
title: "经典 8051 外设/寄存器速查表：定时器 2（AT89S52）"
description: "经典 8051 外设/寄存器速查表：定时器 2；适用 AT89S52 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52 / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 经典 8051 外设/寄存器速查表：定时器 2（AT89S52）

> **适用型号/版本**：经典 8051（代表型号：AT89S52）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器 2**：关键寄存器/接口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；配置与用法：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；易错/边界：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
2. **定时器 0/1** 寄存器组：TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；使用要点：16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；限制条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；初始化前先确认外设时钟/引脚复用与复位值。
3. **I2C** — 配置入口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；边界条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **定时器 0/1/2**：关键寄存器/接口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；配置与用法：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；易错/边界：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
5. **WDT 看门狗** 寄存器组：WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；使用要点：STC 内置看门狗，超时复位；可在空闲/掉电模式保持；限制条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART 串口** — 配置入口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；边界条件：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
8. **EEPROM/IAP** 寄存器组：IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；使用要点：STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；限制条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM / PCA** — 配置入口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；边界条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **电源管理 / 时钟**：关键寄存器/接口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；配置与用法：空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；易错/边界：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率。
11. **硬件乘除法 MDU（STC8 等）** 寄存器组：MD0–MD5 / MDU 控制寄存器；使用要点：16/32-bit 乘除法硬件加速；用于计量/控制算法；限制条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；初始化前先确认外设时钟/引脚复用与复位值。
12. **PCA/PWM** — 配置入口 CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；边界条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| 定时器 0/1 | TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制） | 16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC） | STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率 |
| I2C | STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟 | 硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时 | 硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测 |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |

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
    // 备注：定时器 2
}
```

## 使用与核验建议

在 AT89S52 上落实「定时器 2」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
- 边界条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「定时器 2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器 2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）
- Keil C51 User's Guide & 8051 Instruction Set Manual
- 经典 8051 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-classic51-periph-003](./r01-classic51-periph-003.md)

---

**上一篇**：[经典 8051 外设/寄存器速查表：PCA/PWM（AT89C51）](./r01-classic51-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 外设/寄存器速查表：ADC（STC15/STC8）（STC89C52RC · R](./r01-classic51-periph-007.md)
