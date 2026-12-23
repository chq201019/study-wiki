---
title: "STC8 外设/寄存器速查表：UART 串口（STC8A8K64S4A12）"
description: "STC8 外设/寄存器速查表：UART 串口；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64S4A12 / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC8 外设/寄存器速查表：UART 串口（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；配置与用法：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；易错/边界：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
2. **EEPROM / IAP** 寄存器组：IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；使用要点：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；限制条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞；初始化前先确认外设时钟/引脚复用与复位值。
3. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC（STC15/8 等）**：关键寄存器/接口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；配置与用法：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；易错/边界：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻。
5. **PCA/PWM** 寄存器组：CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；使用要点：PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；限制条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC（STC15/STC8）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号；边界条件：经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
8. **I2C** 寄存器组：STC8：I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSR/I2CDR；其他多软件模拟；使用要点：硬件 I2C 主机/从机（STC8）；软件 I2C 需严格时序与延时；限制条件：硬件 I2C 需外部上拉与时钟配置；软件 I2C 在中断中可能被打断；SCL 拉低检测；初始化前先确认外设时钟/引脚复用与复位值。
9. **EEPROM/IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；边界条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **硬件 USB（STC8H8K64U 等）**：关键寄存器/接口 USB 相关 SFR/中断/端点寄存器；配置与用法：STC8H8K64U 支持 USB 下载/CDC；需 3.3V 稳定供电与正确 D+/D-；易错/边界：仅部分 STC8 型号；固件/驱动/下载工具版本需匹配。
11. **UART 串口** 寄存器组：SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；使用要点：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；限制条件：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON；初始化前先确认外设时钟/引脚复用与复位值。
12. **硬件 MDU/乘除法** — 配置入口 MDU 寄存器（STC8 16-bit 乘除/32-bit 运算）；硬件乘除法加速；注意操作数/结果寄存器顺序；边界条件：不同 STC8 型号 MDU 支持不同；查具体型号手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |
| EEPROM / IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持 | 不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞 |
| 电源管理 / 时钟 | PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8） | 空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD | 掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率 |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |
| PCA/PWM | CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组 | PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车 | PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率 |
| ADC（STC15/STC8） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit，STC8 12-bit；输入 0–VCC；通道映射 P1.x/P0.x 按型号 | 经典 STC89 无内置 ADC；ADC 输入阻抗与采样时间影响精度；不要超 VCC |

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
    // 备注：UART 串口
}
```

## 使用与核验建议

排查 STC8 的「UART 串口」问题时，先对照本表确认 STC8A8K64S4A12 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
- 边界条件：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「UART 串口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 串口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[STC8 外设/寄存器速查表：ADC（STC15/STC8）（STC8G1K08A ·](./r01-stc8-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 引脚映射速查表：USB / 下载 / VCC（STC8H8K64U](./r01-stc8-pinout-001.md)
