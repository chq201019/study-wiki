---
title: "STC15 外设/寄存器速查表：PCA/PWM（STC15W4K56S4）"
description: "STC15 外设/寄存器速查表：PCA/PWM；适用 STC15W4K56S4 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W4K56S4 / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC15 外设/寄存器速查表：PCA/PWM（STC15W4K56S4）

> **适用型号/版本**：STC15（代表型号：STC15W4K56S4）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W4K56S4（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PCA/PWM**：关键寄存器/接口 CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；配置与用法：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；易错/边界：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率。
2. **定时器 0/1/2** 寄存器组：TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；使用要点：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；限制条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC（STC15/STC8）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；边界条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EEPROM/IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；易错/边界：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM。
5. **WDT 与低功耗** 寄存器组：WDT_CONTR / PCON(IDL/PD) / STC8 PCON2；使用要点：看门狗溢出复位；空闲/掉电模式由中断/复位唤醒；限制条件：进入掉电前配置唤醒源；WDT 在低功耗下可能继续计数（按型号）；初始化前先确认外设时钟/引脚复用与复位值。
6. **硬件 USB（STC8H8K64U 等）** — 配置入口 USB 相关 SFR/中断/端点寄存器；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；边界条件：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **定时器 2**：关键寄存器/接口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；配置与用法：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；易错/边界：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
8. **ADC（STC15/8 等）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；限制条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；初始化前先确认外设时钟/引脚复用与复位值。
9. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 端口 P0–P3**：关键寄存器/接口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；配置与用法：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；易错/边界：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉。
11. **SFR 寻址与位操作** 寄存器组：SFR 0x80–0xFF、sfr/sbit、直接/间接寻址；使用要点：Keil C51 用 sfr/sbit 定义；SDCC 用 __sfr/__sbit；位寻址寄存器（P0–P3、TCON、SCON 等）；限制条件：访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **SPI** — 配置入口 SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；边界条件：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PCA/PWM | CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组 | PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车 | PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率 |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |
| ADC（STC15/STC8） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号 | 经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC |
| EEPROM/IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗 | 型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM |
| WDT 与低功耗 | WDT_CONTR / PCON(IDL/PD) / STC8 PCON2 | 看门狗溢出复位；空闲/掉电模式由中断/复位唤醒 | 进入掉电前配置唤醒源；WDT 在低功耗下可能继续计数（按型号） |
| 硬件 USB（STC8H8K64U 等） | USB 相关 SFR/中断/端点寄存器 | STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D- | 仅部分 STC8 型号；固件/驱动/下载工具版本需匹配 |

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
    // 备注：PCA/PWM
}
```

## 使用与核验建议

本页聚焦 STC15 的「PCA/PWM」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC15W4K56S4 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率。
- 边界条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「PCA/PWM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PCA/PWM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc15-periph-002](./r01-stc15-periph-002.md)

---

**上一篇**：[STC15 外设/寄存器速查表：中断系统（STC15F2K60S2）](./r01-stc15-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 外设/寄存器速查表：GPIO 端口 P0–P3（STC15W204S](./r01-stc15-periph-008.md)
