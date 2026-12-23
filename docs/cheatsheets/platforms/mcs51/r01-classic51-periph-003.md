---
title: "经典 8051 外设/寄存器速查表：ADC（STC15/8 等）（STC89C52RC）"
description: "经典 8051 外设/寄存器速查表：ADC（STC15/8 等）；适用 STC89C52RC 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 经典 8051 外设/寄存器速查表：ADC（STC15/8 等）（STC89C52RC）

> **适用型号/版本**：经典 8051（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC（STC15/8 等）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；易错/边界：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
2. **PCA/PWM** 寄存器组：CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；使用要点：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；限制条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；初始化前先确认外设时钟/引脚复用与复位值。
3. **STC ISP 下载** — 配置入口 STC-ISP 串口协议；冷启动握手；P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；边界条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **硬件乘除法 MDU（STC8 等）**：关键寄存器/接口 MD0–MD5 / MDU 控制寄存器；配置与用法：16/32-bit 乘除法硬件加速；用于计量/控制算法；易错/边界：仅部分型号支持；寄存器读写顺序与符号扩展需按手册。
5. **STC 下载与选项** 寄存器组：STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；使用要点：STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；限制条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；边界条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **WDT 与低功耗**：关键寄存器/接口 WDT_CONTR / PCON(IDL/PD) / STC8 PCON2；配置与用法：看门狗溢出复位；空闲/掉电模式由中断/复位唤醒；易错/边界：进入掉电前配置唤醒源；WDT 在低功耗下可能继续计数（按型号）。
8. **定时器/串口扩展（STC15/8）** 寄存器组：AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；使用要点：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；限制条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册；初始化前先确认外设时钟/引脚复用与复位值。
9. **定时器 2** — 配置入口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；边界条件：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **比较器 / LVD / 复位**：关键寄存器/接口比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；配置与用法：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；易错/边界：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
11. **定时器 0/1/2** 寄存器组：TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；使用要点：GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；限制条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 端口 P0–P3** — 配置入口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；边界条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |
| PCA/PWM | CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组 | PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车 | PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率 |
| STC ISP 下载 | STC-ISP 串口协议；冷启动握手 | P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率 | 下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用 |
| 硬件乘除法 MDU（STC8 等） | MD0–MD5 / MDU 控制寄存器 | 16/32-bit 乘除法硬件加速；用于计量/控制算法 | 仅部分型号支持；寄存器读写顺序与符号扩展需按手册 |
| STC 下载与选项 | STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测 | STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置 | 误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1 |
| I2C | STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟 | 硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时 | 硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测 |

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
    // 备注：ADC（STC15/8 等）
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：经典 8051 的「ADC（STC15/8 等）」往往牵涉时钟、复用与电平三处约束，STC89C52RC 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
- 边界条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ADC（STC15/8 等）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC（STC15/8 等）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-classic51-periph-007](./r01-classic51-periph-007.md)

---

**上一篇**：[经典 8051 外设/寄存器速查表：电源管理 / 时钟（AT89S52）](./r01-classic51-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 外设/寄存器速查表：UART 串口（P89V51RD2）](./r01-classic51-periph-004.md)
