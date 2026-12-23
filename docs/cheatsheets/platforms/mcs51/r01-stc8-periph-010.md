---
title: "STC8 外设/寄存器速查表：SPI（STC8G1K08A）"
description: "STC8 外设/寄存器速查表：SPI；适用 STC8G1K08A 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8G1K08A / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC8 外设/寄存器速查表：SPI（STC8G1K08A）

> **适用型号/版本**：STC8（代表型号：STC8G1K08A）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8G1K08A（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI**：关键寄存器/接口 SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；配置与用法：主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；易错/边界：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序。
2. **比较器 / LVD / 复位** 寄存器组：比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；使用要点：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；限制条件：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置；初始化前先确认外设时钟/引脚复用与复位值。
3. **定时器 0/1** — 配置入口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；边界条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **I2C**：关键寄存器/接口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；配置与用法：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；易错/边界：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测。
5. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；使用要点：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；限制条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 2** — 配置入口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；边界条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SPI/I2C**：关键寄存器/接口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；配置与用法：STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；易错/边界：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占。
8. **WDT 与低功耗** 寄存器组：WDT_CONTR / PCON(IDL/PD) / STC8 PCON2；使用要点：看门狗溢出复位；空闲/掉电模式由中断/复位唤醒；限制条件：进入掉电前配置唤醒源；WDT 在低功耗下可能继续计数（按型号）；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC（STC15/STC8）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；边界条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC（STC15/8 等）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；易错/边界：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
11. **EEPROM / IAP** 寄存器组：IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；使用要点：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；限制条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；初始化前先确认外设时钟/引脚复用与复位值。
12. **EEPROM/IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；边界条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI | SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号） | 主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频 | 经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序 |
| 比较器 / LVD / 复位 | 比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器 | STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用） | 复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置 |
| 定时器 0/1 | TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制） | 16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC） | STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率 |
| I2C | STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟 | 硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时 | 硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等 | 模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023 | 定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |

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
    // 备注：SPI
}
```

## 使用与核验建议

本表用于 STC8 的「SPI」核对：先确认供电/共地与 STC8G1K08A 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序。
- 边界条件：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「SPI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stc8-periph-011](./r01-stc8-periph-011.md)

---

**上一篇**：[STC8 外设/寄存器速查表：EEPROM / IAP（STC8H8K64U](./r01-stc8-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：硬件 MDU/乘除法（STC8A8K64S4A12](./r01-stc8-periph-011.md)
