---
title: "8051 工具链与下载外设/寄存器速查表：定时器 2（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）"
description: "8051 工具链与下载外设/寄存器速查表：定时器 2；适用 AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6"
sources:
  - "Keil C51 User's Guide (v9.61)"
  - "SDCC 4.4.0 Compiler Manual & MCS51 Port"
  - "STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation"
  - "8051 工具链与下载 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 8051 工具链与下载外设/寄存器速查表：定时器 2（AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）

> **适用型号/版本**：8051 工具链与下载（代表型号：AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U（8051 工具链与下载）
- 芯片/内核：8051 8-bit（多型号统一工具链）
- 存储/SDK 版本：按目标型号（CODE/XDATA/DATA 空间限制不同）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6
- 文档版本：Keil C51 User's Guide (v9.61)
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器 2**：关键寄存器/接口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；配置与用法：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；易错/边界：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
2. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；使用要点：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；限制条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；初始化前先确认外设时钟/引脚复用与复位值。
3. **STC 下载与选项** — 配置入口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；边界条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 端口 P0–P3**：关键寄存器/接口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；配置与用法：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；易错/边界：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉。
5. **SPI** 寄存器组：SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；使用要点：主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；限制条件：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 0/1/2** — 配置入口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；边界条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **硬件乘除法 MDU（STC8 等）**：关键寄存器/接口 MD0–MD5 / MDU 控制寄存器；配置与用法：16/32-bit 乘除法硬件加速；用于计量/控制算法；易错/边界：仅部分型号支持；寄存器读写顺序与符号扩展需按手册。
8. **ADC（STC15/8 等）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；限制条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；初始化前先确认外设时钟/引脚复用与复位值。
9. **中断系统** — 配置入口 IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；边界条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **PWM / PCA**：关键寄存器/接口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；配置与用法：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；易错/边界：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
11. **I2C** 寄存器组：STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；使用要点：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；限制条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；初始化前先确认外设时钟/引脚复用与复位值。
12. **EEPROM/IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；边界条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等 | 模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023 | 定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON |
| STC 下载与选项 | STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测 | STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置 | 误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1 |
| GPIO 端口 P0–P3 | P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器） | 经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向 | 复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉 |
| SPI | SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号） | 主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频 | 经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序 |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |

## 命令 / 代码片段

```c
/* 8051 工具链与下载 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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

用于 8051 工具链与下载项目评审时，可按「定时器 2」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 AT89S52 / STC89C52RC / STC15W408AS / STC8H8K64U 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
- 边界条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 8051 工具链与下载对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「定时器 2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器 2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Keil C51 User's Guide (v9.61)
- SDCC 4.4.0 Compiler Manual & MCS51 Port
- STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation
- 8051 工具链与下载 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-mcs51-toolchain-periph-005](./r01-mcs51-toolchain-periph-005.md)

---

**上一篇**：[8051 工具链与下载错误码速查表：中断不触发/程序跑飞（Keil C51 / SDCC /](./r01-mcs51-toolchain-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载外设/寄存器速查表：定时器 0/1/2（Keil C51 / SDCC](./r01-mcs51-toolchain-periph-002.md)
