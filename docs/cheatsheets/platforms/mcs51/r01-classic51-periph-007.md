---
title: "经典 8051 外设/寄存器速查表：ADC（STC15/STC8）（STC89C52RC）"
description: "经典 8051 外设/寄存器速查表：ADC（STC15/STC8）；适用 STC89C52RC 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STC89C52RC / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 经典 8051 外设/寄存器速查表：ADC（STC15/STC8）（STC89C52RC）

> **适用型号/版本**：经典 8051（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC（STC15/STC8）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；易错/边界：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
2. **硬件乘除法 MDU（STC8 等）** 寄存器组：MD0–MD5 / MDU 控制寄存器；使用要点：16/32-bit 乘除法硬件加速；用于计量/控制算法；限制条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；初始化前先确认外设时钟/引脚复用与复位值。
3. **定时器/串口扩展（STC15/8）** — 配置入口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；边界条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **定时器 0/1/2**：关键寄存器/接口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；配置与用法：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；易错/边界：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
5. **SPI** 寄存器组：SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；使用要点：主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；限制条件：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART 串口** — 配置入口 SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；边界条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 端口 P0–P3**：关键寄存器/接口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；配置与用法：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；易错/边界：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉。
8. **STC ISP 下载** 寄存器组：STC-ISP 串口协议；冷启动握手；使用要点：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；限制条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；初始化前先确认外设时钟/引脚复用与复位值。
9. **定时器 0/1** — 配置入口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；边界条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SPI/I2C**：关键寄存器/接口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；配置与用法：STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；易错/边界：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占。
11. **PCA/PWM** 寄存器组：CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；使用要点：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；限制条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；初始化前先确认外设时钟/引脚复用与复位值。
12. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC（STC15/STC8） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号 | 经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC |
| 硬件乘除法 MDU（STC8 等） | MD0–MD5 / MDU 控制寄存器 | 16/32-bit 乘除法硬件加速；用于计量/控制算法 | 仅部分型号支持；寄存器读写顺序与符号扩展需按手册 |
| 定时器/串口扩展（STC15/8） | AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4 | STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多 | 寄存器名/位定义随型号不同；需用对应型号头文件与手册 |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |
| SPI | SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号） | 主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频 | 经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等 | 模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023 | 定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON |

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
    // 备注：ADC（STC15/STC8）
}
```

## 使用与核验建议

本页聚焦经典 8051 的「ADC（STC15/STC8）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC89C52RC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
- 边界条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC（STC15/STC8）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC（STC15/STC8）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-classic51-periph-005](./r01-classic51-periph-005.md)

---

**上一篇**：[经典 8051 外设/寄存器速查表：定时器 2（AT89S52）](./r01-classic51-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 外设/寄存器速查表：PCA/PWM（P89V51RD2）](./r01-classic51-periph-008.md)
