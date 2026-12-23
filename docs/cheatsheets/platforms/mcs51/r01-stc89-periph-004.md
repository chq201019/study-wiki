---
title: "STC89 外设/寄存器速查表：UART 串口（STC89LE52RC (3.3V)）"
description: "STC89 外设/寄存器速查表：UART 串口；适用 STC89LE52RC (3.3V) 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89LE52RC (3.3V) / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC89 外设/寄存器速查表：UART 串口（STC89LE52RC (3.3V)）

> **适用型号/版本**：STC89（代表型号：STC89LE52RC (3.3V)）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89LE52RC (3.3V)（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 串口**：关键寄存器/接口 SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR；配置与用法：模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等；易错/边界：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
2. **WDT 看门狗** 寄存器组：WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频）；使用要点：STC 内置看门狗，超时复位；可在空闲/掉电模式保持；限制条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT；初始化前先确认外设时钟/引脚复用与复位值。
3. **STC 下载与选项** — 配置入口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；边界条件：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EEPROM/IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；易错/边界：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM。
5. **SPI** 寄存器组：SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号）；使用要点：主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频；限制条件：经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC（STC15/8 等）** — 配置入口 ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8）；STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置；边界条件：经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **定时器/串口扩展（STC15/8）**：关键寄存器/接口 AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；配置与用法：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；易错/边界：寄存器名/位定义随型号不同；需用对应型号头文件与手册。
8. **GPIO 端口 P0–P3** 寄存器组：P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；使用要点：经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；限制条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；初始化前先确认外设时钟/引脚复用与复位值。
9. **STC ISP 下载** — 配置入口 STC-ISP 串口协议；冷启动握手；P3.0/P3.1 UART 下载；先点下载再上电；可选波特率与 IRC 频率；边界条件：下载失败：冷启动时机、TX/RX 反接、CH340 驱动、型号/波特率错误、复位脚被占用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
11. **硬件乘除法 MDU（STC8 等）** 寄存器组：MD0–MD5 / MDU 控制寄存器；使用要点：16/32-bit 乘除法硬件加速；用于计量/控制算法；限制条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；初始化前先确认外设时钟/引脚复用与复位值。
12. **定时器 0/1** — 配置入口 TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）；16-bit/8-bit 自动重装/13-bit 模式；GATE 门控；12T/1T 时钟可选（STC）；边界条件：STC15/8 默认 1T 或 IRC 分频与经典 12T 不同；重算初值与波特率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| UART 串口 | SCON / SBUF / PCON(SMOD) / T2CON(RCLK/TCLK)；STC15/8 额外 SxCON/SxADDR/AUXR | 模式 1（8-bit UART，可变波特率）常用；12T 波特率 = Fosc/(12*32*(256-TH1)) 等 | SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同 |
| WDT 看门狗 | WDT_CONTR（STC 系列：EN_WDT/CLR_WDT/IDLE_WDT/分频） | STC 内置看门狗，超时复位；可在空闲/掉电模式保持 | 经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT |
| STC 下载与选项 | STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测 | STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置 | 误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1 |
| EEPROM/IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗 | 型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM |
| SPI | SPCTL / SPSTAT / SPDAT（STC8/STC12/STC15 部分型号） | 主机/从机；CPOL/CPHA；SSIG 软件/硬件片选；SPR 分频 | 经典 8051 无硬件 SPI；STC 型号差异需查手册；SPDAT 读写与 SPIF 清除顺序 |
| ADC（STC15/8 等） | ADC_CONTR / ADC_RES / ADC_RESL / P1ASF（STC15）/ ADCCFG（STC8） | STC15 10-bit、STC8 12-bit；8/15 通道按型号；软件触发/速度配置 | 经典 8051/STC89 无内置 ADC；模拟输入 0–VCC，不可超限；未用引脚可设高阻 |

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
    // 备注：UART 串口
}
```

## 使用与核验建议

本页聚焦 STC89 的「UART 串口」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC89LE52RC (3.3V) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：SMOD/定时器初值/时钟频率不匹配导致乱码；STC8 多串口寄存器名不同。
- 边界条件：经典 8051 无内建 WDT；STC 喂狗序列/分频错误会复位；下载时选项可能启用 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「UART 串口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 串口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stc89-periph-008](./r01-stc89-periph-008.md)

---

**上一篇**：[STC89 外设/寄存器速查表：中断系统（STC90C516RD+）](./r01-stc89-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 外设/寄存器速查表：WDT 与低功耗（STC89C52RC）](./r01-stc89-periph-005.md)
