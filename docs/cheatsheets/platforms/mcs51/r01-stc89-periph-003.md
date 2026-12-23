---
title: "STC89 外设/寄存器速查表：中断系统（STC90C516RD+）"
description: "STC89 外设/寄存器速查表：中断系统；适用 STC90C516RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC90C516RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC89 外设/寄存器速查表：中断系统（STC90C516RD+）

> **适用型号/版本**：STC89（代表型号：STC90C516RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC90C516RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断系统**：关键寄存器/接口 IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；配置与用法：5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；易错/边界：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除。
2. **ADC（STC15/8 等）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；限制条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；初始化前先确认外设时钟/引脚复用与复位值。
3. **定时器 2** — 配置入口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；边界条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **定时器 0/1/2**：关键寄存器/接口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；配置与用法：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；易错/边界：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
5. **STC ISP 下载** 寄存器组：STC-ISP 串口协议；冷启动握手；使用要点：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；限制条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；初始化前先确认外设时钟/引脚复用与复位值。
6. **WDT 看门狗** — 配置入口 WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；STC 内置看门狗，超时复位；可在空闲/掉电模式保持；边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
8. **电源管理 / 时钟** 寄存器组：PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；使用要点：空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；限制条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPI/I2C** — 配置入口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；边界条件：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **定时器/串口扩展（STC15/8）**：关键寄存器/接口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；配置与用法：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；易错/边界：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
11. **比较器 / LVD / 复位** 寄存器组：比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；使用要点：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；限制条件：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **I2C** — 配置入口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；边界条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 中断系统 | IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON | 5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定 | 中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除 |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |
| STC ISP 下载 | STC-ISP 串口协议；冷启动握手 | P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率 | 下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |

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
    // 备注：中断系统
}
```

## 使用与核验建议

在 STC90C516RD+ 上落实「中断系统」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除。
- 边界条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「中断系统」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「中断系统」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[STC89 外设/寄存器速查表：EEPROM / IAP（STC89C58RD+](./r01-stc89-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：UART 串口（STC89LE52RC (3.3V)](./r01-stc89-periph-004.md)
