---
title: "STC15 外设/寄存器速查表：PWM / PCA（STC15F2K60S2）"
description: "STC15 外设/寄存器速查表：PWM / PCA；适用 STC15F2K60S2 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC15 外设/寄存器速查表：PWM / PCA（STC15F2K60S2）

> **适用型号/版本**：STC15（代表型号：STC15F2K60S2）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM / PCA**：关键寄存器/接口 CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；配置与用法：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；易错/边界：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
2. **I2C** 寄存器组：STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；使用要点：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；限制条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；初始化前先确认外设时钟/引脚复用与复位值。
3. **STC 下载与选项** — 配置入口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；边界条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **比较器 / LVD / 复位**：关键寄存器/接口比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；配置与用法：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；易错/边界：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
5. **定时器 2** 寄存器组：T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；使用要点：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；限制条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART 串口** — 配置入口 SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；边界条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 端口 P0–P3**：关键寄存器/接口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；配置与用法：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；易错/边界：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉。
8. **EEPROM / IAP** 寄存器组：IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；使用要点：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；限制条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；初始化前先确认外设时钟/引脚复用与复位值。
9. **硬件乘除法 MDU（STC8 等）** — 配置入口 MD0–MD5 / MDU 控制寄存器；16/32-bit 乘除法硬件加速；用于计量/控制算法；边界条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **定时器 0/1/2**：关键寄存器/接口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；配置与用法：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；易错/边界：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
11. **定时器 0/1** 寄存器组：TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；使用要点：16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；限制条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；初始化前先确认外设时钟/引脚复用与复位值。
12. **硬件 USB（STC8H8K64U 等）** — 配置入口 USB 相关 SFR/中断/端点寄存器；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；边界条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PWM / PCA | CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8） | PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车 | PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册 |
| I2C | STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟 | 硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时 | 硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测 |
| STC 下载与选项 | STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测 | STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置 | 误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1 |
| 比较器 / LVD / 复位 | 比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器 | STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用） | 复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置 |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等 | 模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023 | 定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON |

## 命令 / 代码片段

```c
/* STC15 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：PWM / PCA
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC15「PWM / PCA」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC15F2K60S2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
- 边界条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「PWM / PCA」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM / PCA」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- STC15 用户手册与 STC-ISP v6.92（2026-12 核验）
- Keil C51 v9.61 User's Guide（STC15 器件支持包）
- STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stc15-periph-004](./r01-stc15-periph-004.md)

---

**上一篇**：[STC15 外设/寄存器速查表：UART 串口（STC15W408AS）](./r01-stc15-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 外设/寄存器速查表：中断系统（STC15W4K56S4）](./r01-stc15-periph-003.md)
