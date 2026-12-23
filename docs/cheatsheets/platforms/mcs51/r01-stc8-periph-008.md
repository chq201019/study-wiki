---
title: "STC8 外设/寄存器速查表：ADC（STC15/8 等）（STC8H4K64TL）"
description: "STC8 外设/寄存器速查表：ADC（STC15/8 等）；适用 STC8H4K64TL 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H4K64TL / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC8 外设/寄存器速查表：ADC（STC15/8 等）（STC8H4K64TL）

> **适用型号/版本**：STC8（代表型号：STC8H4K64TL）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H4K64TL（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC（STC15/8 等）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；易错/边界：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
2. **WDT 看门狗** 寄存器组：WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；使用要点：STC 内置看门狗，超时复位；可在空闲/掉电模式保持；限制条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；初始化前先确认外设时钟/引脚复用与复位值。
3. **定时器 0/1** — 配置入口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；边界条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **STC ISP 下载**：关键寄存器/接口 STC-ISP 串口协议；冷启动握手；配置与用法：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；易错/边界：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用。
5. **PCA/PWM** 寄存器组：CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；使用要点：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；限制条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；初始化前先确认外设时钟/引脚复用与复位值。
6. **EEPROM / IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；边界条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **STC 下载与选项**：关键寄存器/接口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；配置与用法：STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；易错/边界：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1。
8. **定时器 2** 寄存器组：T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；使用要点：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；限制条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **GPIO 端口 P0–P3** — 配置入口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；边界条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；配置与用法：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；易错/边界：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
11. **PWM / PCA** 寄存器组：CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；使用要点：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；限制条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；初始化前先确认外设时钟/引脚复用与复位值。
12. **硬件 USB（STC8H8K64U 等）** — 配置入口 USB 相关 SFR/中断/端点寄存器；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；边界条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |
| 定时器 0/1 | TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制） | 16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC） | STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率 |
| STC ISP 下载 | STC-ISP 串口协议；冷启动握手 | P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率 | 下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用 |
| PCA/PWM | CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组 | PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车 | PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率 |
| EEPROM / IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持 | 不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞 |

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
    // 备注：ADC（STC15/8 等）
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC8「ADC（STC15/8 等）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC8H4K64TL 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
- 边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC（STC15/8 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC（STC15/8 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc8-periph-006](./r01-stc8-periph-006.md)

---

**上一篇**：[STC8 外设/寄存器速查表：SFR 寻址与位操作（STC8A8K64S4A12](./r01-stc8-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：EEPROM / IAP（STC8H8K64U](./r01-stc8-periph-009.md)
