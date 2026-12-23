---
title: "STC89 外设/寄存器速查表：EEPROM / IAP（STC89C58RD+）"
description: "STC89 外设/寄存器速查表：EEPROM / IAP；适用 STC89C58RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C58RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC89 外设/寄存器速查表：EEPROM / IAP（STC89C58RD+）

> **适用型号/版本**：STC89（代表型号：STC89C58RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C58RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM / IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；易错/边界：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞。
2. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；使用要点：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；限制条件：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **中断系统** — 配置入口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；边界条件：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC（STC15/8 等）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；易错/边界：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
5. **定时器 0/1** 寄存器组：TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；使用要点：16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；限制条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；初始化前先确认外设时钟/引脚复用与复位值。
6. **PWM / PCA** — 配置入口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；边界条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SPI/I2C**：关键寄存器/接口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；配置与用法：STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；易错/边界：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占。
8. **定时器 2** 寄存器组：T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；使用要点：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；限制条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC（STC15/STC8）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；边界条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；配置与用法：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；易错/边界：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON。
11. **中断系统** 寄存器组：IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；使用要点：5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；限制条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除；初始化前先确认外设时钟/引脚复用与复位值。
12. **定时器/串口扩展（STC15/8）** — 配置入口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；边界条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| EEPROM / IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持 | 不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |
| 中断系统 | IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B | 中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量 | 中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小） |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |
| 定时器 0/1 | TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制） | 16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC） | STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率 |
| PWM / PCA | CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8） | PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车 | PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册 |

## 命令 / 代码片段

```c
/* STC89 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：EEPROM / IAP
}
```

## 使用与核验建议

把本表当作 STC89 的「EEPROM / IAP」检查单：硬件上先查 STC89C58RD+ 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞。
- 边界条件：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM / IAP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM / IAP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- STC-ISP v6.92 用户手册（冷启动下载与选项）
- Keil C51 v9.61 User's Guide
- STC89 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stc89-periph-004](./r01-stc89-periph-004.md)

---

**上一篇**：[STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC89C52RC · R](./r01-stc89-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：中断系统（STC90C516RD+）](./r01-stc89-periph-003.md)
