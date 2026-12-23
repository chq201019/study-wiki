---
title: "STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC89C52RC）"
description: "STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C52RC / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC89 外设/寄存器速查表：定时器/串口扩展（STC15/8）（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/串口扩展（STC15/8）**：关键寄存器/接口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；配置与用法：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；易错/边界：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
2. **硬件 USB（STC8H8K64U 等）** 寄存器组：USB 相关 SFR/中断/端点寄存器；使用要点：STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；限制条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；初始化前先确认外设时钟/引脚复用与复位值。
3. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI/I2C**：关键寄存器/接口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；配置与用法：STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；易错/边界：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占。
5. **中断系统** 寄存器组：IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；使用要点：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；限制条件：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口 P0–P3** — 配置入口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；边界条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / LVD / 复位**：关键寄存器/接口比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；配置与用法：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；易错/边界：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
8. **I2C** 寄存器组：STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；使用要点：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；限制条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；初始化前先确认外设时钟/引脚复用与复位值。
9. **SFR 寻址与位操作** — 配置入口 SFR 0x80–0xFF、sfr/sbit、直接/间接寻址；Keil C51 用 sfr/sbit 定义；SDCC 用 __sfr/__sbit；位寻址寄存器（P0–P3、TCON、SCON 等）；边界条件：访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC（STC15/STC8）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；易错/边界：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
11. **STC 下载与选项** 寄存器组：STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；使用要点：STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；限制条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；初始化前先确认外设时钟/引脚复用与复位值。
12. **定时器 0/1/2** — 配置入口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；边界条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器/串口扩展（STC15/8） | AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4 | STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多 | 寄存器名/位定义随型号不同；需用对应型号头文件与手册 |
| 硬件 USB（STC8H8K64U 等） | USB 相关 SFR/中断/端点寄存器 | STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D- | 仅部分 STC8 型号；固件/驱动/下载工具版本需匹配 |
| 电源管理 / 时钟 | PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8） | 空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD | 掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率 |
| SPI/I2C | SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C） | STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟 | 硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占 |
| 中断系统 | IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B | 中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量 | 中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小） |
| GPIO 端口 P0–P3 | P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器） | 经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向 | 复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉 |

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
    // 备注：定时器/串口扩展（STC15/8）
}
```

## 使用与核验建议

本表用于 STC89 的「定时器/串口扩展（STC15/8）」核对：先确认供电/共地与 STC89C52RC 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
- 边界条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「定时器/串口扩展（STC15/8）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器/串口扩展（STC15/8）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc89-periph-002](./r01-stc89-periph-002.md)

---

**上一篇**：[STC89 错误码速查表：STC89/经典 8051 程序超 64KB 或 XDATA 溢出（S](./r01-stc89-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：EEPROM / IAP（STC89C58RD+](./r01-stc89-periph-002.md)
