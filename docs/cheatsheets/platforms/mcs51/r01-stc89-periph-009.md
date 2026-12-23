---
title: "STC89 外设/寄存器速查表：EEPROM/IAP（STC89C52RC）"
description: "STC89 外设/寄存器速查表：EEPROM/IAP；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC89 外设/寄存器速查表：EEPROM/IAP（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EEPROM/IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；易错/边界：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM。
2. **STC ISP 下载** 寄存器组：STC-ISP 串口协议；冷启动握手；使用要点：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；限制条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；初始化前先确认外设时钟/引脚复用与复位值。
3. **EEPROM / IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；边界条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **定时器/串口扩展（STC15/8）**：关键寄存器/接口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；配置与用法：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；易错/边界：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
5. **比较器 / LVD / 复位** 寄存器组：比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；使用要点：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；限制条件：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口 P0–P3** — 配置入口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；边界条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **定时器 2**：关键寄存器/接口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；配置与用法：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；易错/边界：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
8. **ADC（STC15/STC8）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；限制条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；初始化前先确认外设时钟/引脚复用与复位值。
9. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **STC 下载与选项**：关键寄存器/接口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；配置与用法：STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；易错/边界：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1。
11. **中断系统** 寄存器组：IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；使用要点：5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；限制条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除；初始化前先确认外设时钟/引脚复用与复位值。
12. **UART 串口** — 配置入口 SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；边界条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| EEPROM/IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗 | 型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM |
| STC ISP 下载 | STC-ISP 串口协议；冷启动握手 | P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率 | 下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用 |
| EEPROM / IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持 | 不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞 |
| 定时器/串口扩展（STC15/8） | AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4 | STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多 | 寄存器名/位定义随型号不同；需用对应型号头文件与手册 |
| 比较器 / LVD / 复位 | 比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器 | STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用） | 复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置 |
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
    // 备注：EEPROM/IAP
}
```

## 使用与核验建议

本表用于 STC89 的「EEPROM/IAP」核对：先确认供电/共地与 STC89C52RC 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM。
- 边界条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「EEPROM/IAP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EEPROM/IAP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc89-periph-006](./r01-stc89-periph-006.md)

---

**上一篇**：[STC89 外设/寄存器速查表：硬件 USB（STC8H8K64U 等）（STC89LE52RC](./r01-stc89-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：ADC（STC15/8 等）（STC89C58RD+](./r01-stc89-periph-010.md)
