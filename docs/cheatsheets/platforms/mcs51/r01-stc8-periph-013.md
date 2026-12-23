---
title: "STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8H8K64U）"
description: "STC8 外设/寄存器速查表：ADC（STC15/STC8）；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC（STC15/STC8）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；易错/边界：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
2. **定时器 2** 寄存器组：T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；使用要点：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；限制条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；初始化前先确认外设时钟/引脚复用与复位值。
3. **WDT 看门狗** — 配置入口 WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；STC 内置看门狗，超时复位；可在空闲/掉电模式保持；边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
5. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；使用要点：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；限制条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；初始化前先确认外设时钟/引脚复用与复位值。
6. **硬件 USB（部分型号）** — 配置入口 USB 相关 SFR/中断（STC8H8K64U 等）；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与 D+/D- 正确布线；边界条件：仅部分 STC8 型号带 USB；固件/驱动与下载方式按型号手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；配置与用法：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；易错/边界：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
8. **STC ISP 下载** 寄存器组：STC-ISP 串口协议；冷启动握手；使用要点：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；限制条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC（STC15/8 等）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；边界条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 端口 P0–P3**：关键寄存器/接口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；配置与用法：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；易错/边界：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉。
11. **WDT 与低功耗** 寄存器组：WDT_CONTR / PCON(IDL/PD) / STC8 PCON2；使用要点：看门狗溢出复位；空闲/掉电模式由中断/复位唤醒；限制条件：进入掉电前配置唤醒源；WDT 在低功耗下可能继续计数（按型号）；初始化前先确认外设时钟/引脚复用与复位值。
12. **I2C** — 配置入口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；边界条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC（STC15/STC8） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号 | 经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |
| 中断系统 | IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B | 中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量 | 中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小） |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等 | 模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023 | 定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON |
| 硬件 USB（部分型号） | USB 相关 SFR/中断（STC8H8K64U 等） | STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与 D+/D- 正确布线 | 仅部分 STC8 型号带 USB；固件/驱动与下载方式按型号手册 |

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
    // 备注：ADC（STC15/STC8）
}
```

## 使用与核验建议

本页聚焦 STC8 的「ADC（STC15/STC8）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC8H8K64U 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC。
- 边界条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「ADC（STC15/STC8）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC（STC15/STC8）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc8-periph-002](./r01-stc8-periph-002.md)

---

**上一篇**：[STC8 外设/寄存器速查表：定时器 0/1（STC8H4K64TL）](./r01-stc8-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8G1K08A ·](./r01-stc8-periph-014.md)
