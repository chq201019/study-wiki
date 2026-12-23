---
title: "STC8 外设/寄存器速查表：定时器 2（STC8H8K64U）"
description: "STC8 外设/寄存器速查表：定时器 2；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC8 外设/寄存器速查表：定时器 2（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器 2**：关键寄存器/接口 T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号）；配置与用法：16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强；易错/边界：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
2. **SFR 寻址与位操作** 寄存器组：SFR 0x80–0xFF、sfr/sbit、直接/间接寻址；使用要点：Keil C51 用 sfr/sbit 定义；SDCC 用 __sfr/__sbit；位寻址寄存器（P0–P3、TCON、SCON 等）；限制条件：访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **硬件乘除法 MDU（STC8 等）** — 配置入口 MD0–MD5 / MDU 控制寄存器；16/32-bit 乘除法硬件加速；用于计量/控制算法；边界条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PCA/PWM**：关键寄存器/接口 CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；配置与用法：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；易错/边界：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率。
5. **电源管理 / 时钟** 寄存器组：PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；使用要点：空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；限制条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；初始化前先确认外设时钟/引脚复用与复位值。
6. **EEPROM/IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；边界条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EEPROM / IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；易错/边界：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞。
8. **比较器 / LVD / 复位** 寄存器组：比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；使用要点：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；限制条件：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **UART 串口** — 配置入口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；边界条件：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **I2C**：关键寄存器/接口 STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；配置与用法：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；易错/边界：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测。
11. **硬件 MDU/乘除法** 寄存器组：MDU 寄存器（STC8 16-bit 乘除/32-bit 运算）；使用要点：硬件乘除法加速；注意操作数/结果寄存器顺序；限制条件：不同 STC8 型号 MDU 支持不同；查具体型号手册；初始化前先确认外设时钟/引脚复用与复位值。
12. **硬件 USB（部分型号）** — 配置入口 USB 相关 SFR/中断（STC8H8K64U 等）；STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与 D+/D- 正确布线；边界条件：仅部分 STC8 型号带 USB；固件/驱动与下载方式按型号手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器 2 | T2CON / TH2 / TL2 / RCAP2H / RCAP2L / T2MOD（部分型号） | 16-bit 自动重装；可作波特率发生器（RCLK/TCLK）；部分 STC 型号增强 | 不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断 |
| SFR 寻址与位操作 | SFR 0x80–0xFF、sfr/sbit、直接/间接寻址 | Keil C51 用 sfr/sbit 定义；SDCC 用 __sfr/__sbit；位寻址寄存器（P0–P3、TCON、SCON 等） | 访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同 |
| 硬件乘除法 MDU（STC8 等） | MD0–MD5 / MDU 控制寄存器 | 16/32-bit 乘除法硬件加速；用于计量/控制算法 | 仅部分型号支持；寄存器读写顺序与符号扩展需按手册 |
| PCA/PWM | CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组 | PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车 | PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率 |
| 电源管理 / 时钟 | PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8） | 空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD | 掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率 |
| EEPROM/IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗 | 型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM |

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
    // 备注：定时器 2
}
```

## 使用与核验建议

本页聚焦 STC8 的「定时器 2」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC8H8K64U 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：不是所有 8051/STC 型号都有 Timer2；T2 作波特率发生器时不能作定时中断。
- 边界条件：访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「定时器 2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器 2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc8-periph-015](./r01-stc8-periph-015.md)

---

**上一篇**：[STC8 外设/寄存器速查表：EEPROM/IAP（STC8H4K64TL）](./r01-stc8-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 外设/寄存器速查表：ADC（STC15/8 等）（STC8G1K08A](./r01-stc8-periph-006.md)
