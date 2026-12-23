---
title: "STC15 外设/寄存器速查表：UART 串口（STC15W408AS）"
description: "STC15 外设/寄存器速查表：UART 串口；适用 STC15W408AS 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W408AS / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC15 外设/寄存器速查表：UART 串口（STC15W408AS）

> **适用型号/版本**：STC15（代表型号：STC15W408AS）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W408AS（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；配置与用法：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；易错/边界：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
2. **PWM / PCA** 寄存器组：CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；使用要点：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；限制条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPI/I2C** — 配置入口 SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C）；STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟；边界条件：硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **比较器 / LVD / 复位**：关键寄存器/接口比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；配置与用法：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；易错/边界：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
5. **中断系统** 寄存器组：IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；使用要点：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；限制条件：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 0/1/2** — 配置入口 TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2；GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频）；边界条件：STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **STC ISP 下载**：关键寄存器/接口 STC-ISP 串口协议；冷启动握手；配置与用法：P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；易错/边界：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用。
8. **WDT 看门狗** 寄存器组：WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；使用要点：STC 内置看门狗，超时复位；可在空闲/掉电模式保持；限制条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；初始化前先确认外设时钟/引脚复用与复位值。
9. **STC 下载与选项** — 配置入口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；边界条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON；STC15/8：SxCON/SxADDR/SxDADR 等；配置与用法：模式 1（8-bit 可变波特率）常用；模式 0 同步移位；中断向量 0x0023；易错/边界：定时器初值/时钟/ SMOD 计算错误导致乱码；STC 多串口用 S2CON/S3CON/S4CON。
11. **ADC（STC15/8 等）** 寄存器组：ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；使用要点：STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；限制条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；初始化前先确认外设时钟/引脚复用与复位值。
12. **中断系统** — 配置入口 IE（EA/ES/ET1/EX1/ET0/EX0）/ IP / IPH（STC）/ TCON / SCON；5 个基本中断源 + 扩展中断；2 级优先级（STC15/8 4 级）；向量地址固定；边界条件：中断函数需手写中断号；低 RAM 需注意压栈溢出；中断标志需清除；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |
| PWM / PCA | CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8） | PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车 | PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册 |
| SPI/I2C | SPCTL/SPSTAT/SPDAT（STC8 SPI）；I2CCFG/I2CMSCR/I2CMSST/I2CDR（STC8 I2C） | STC8 硬件 SPI/I2C；STC15/STC89 多为软件模拟 | 硬件 I2C 需外部上拉与正确时钟；软件模拟注意延时与中断抢占 |
| 比较器 / LVD / 复位 | 比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器 | STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用） | 复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置 |
| 中断系统 | IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B | 中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量 | 中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小） |
| 定时器 0/1/2 | TMOD / TCON / TH0-TL0 / TH1-TL1 / T2CON / TH2-TL2 / RCAP2 | GATE/C/T/M1/M0 配置；12T 与 1T 时钟不同（STC15/8 有 1T 模式与 AUXR 分频） | STC15/STC8 的定时器时钟源/分频寄存器与经典 8051 不同；波特率计算必须乘除分频 |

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
    // 备注：UART 串口
}
```

## 使用与核验建议

把本表当作 STC15 的「UART 串口」检查单：硬件上先查 STC15W408AS 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
- 边界条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「UART 串口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 串口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc15-periph-010](./r01-stc15-periph-010.md)

---

**上一篇**：[STC15 外设/寄存器速查表：UART 串口（STC15W204S）](./r01-stc15-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 外设/寄存器速查表：中断系统（STC15F2K60S2）](./r01-stc15-periph-006.md)
