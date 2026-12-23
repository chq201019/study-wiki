---
title: "经典 8051 模块接线速查表：24C02 EEPROM（STC89C52RC）"
description: "经典 8051 模块接线速查表：24C02 EEPROM；适用 STC89C52RC 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STC89C52RC / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 经典 8051 模块接线速查表：24C02 EEPROM（STC89C52RC）

> **适用型号/版本**：经典 8051（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **24C02 EEPROM**：推荐接线 VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；电气要求：I2C 上拉电压与主控一致；地址 0x50–0x57；施工提示：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护。
2. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；注意：AT 串口 115200；供电不足重启；UART 缓冲/中断处理；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器/矩阵键盘** — A/B/按键→GPIO + 上拉，公共端→GND；4×4 键盘行/列→GPIO；边界条件：5V 上拉；机械抖动 RC/软件消抖；易错点：矩阵键盘扫描需防鬼键/上拉；8051 IO 少需规划端口；首次接线先只接电源与地，确认无发热再接入信号线。
4. **红外接收头**：推荐接线 VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；电气要求：5V 逻辑兼容 8051；OUT 低有效脉冲；施工提示：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽。
5. **NRF24L01+** 接线：VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI）；电平/上拉/供电约束：3.3V 逻辑；8051 5V IO 需电平转换/分压；注意：STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF；上电前用万用表核对 VCC-GND 不短路。
6. **有源蜂鸣器/LED 数码管** — GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；边界条件：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；易错点：共阴/共阳选型；三极管驱动；扫描频率避免闪烁；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT11/DHT22**：推荐接线 VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 逻辑与 8051 兼容；施工提示：时序严格；中断会破坏时序；读间隔 ≥1/2s。
8. **ULN2003 步进电机** 接线：VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；电平/上拉/供电约束：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；注意：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算；上电前用万用表核对 VCC-GND 不短路。
9. **ADC0832 / 外部 ADC** — VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入；边界条件：5V 逻辑；模拟输入 0–5V；SPI 类似串行接口；易错点：STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04 超声波**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 逻辑直接兼容 8051；ECHO 5V 输入可；施工提示：用定时器测高电平时间；超时保护；测量间隔。
11. **GPS NEO-6M** 接线：VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；电平/上拉/供电约束：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；注意：UART 波特率匹配；NMEA 解析；室内无定位；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485** — VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin；边界条件：5V 逻辑与 8051 兼容；差分 A/B 双绞线；易错点：UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 24C02 EEPROM | VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC | I2C 上拉电压与主控一致；地址 0x50–0x57 | 软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护 |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V | 3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大 | AT 串口 115200；供电不足重启；UART 缓冲/中断处理 |
| 旋转编码器/矩阵键盘 | A/B/按键→GPIO + 上拉，公共端→GND；4×4 键盘行/列→GPIO | 5V 上拉；机械抖动 RC/软件消抖 | 矩阵键盘扫描需防鬼键/上拉；8051 IO 少需规划端口 |
| 红外接收头 | VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉） | 5V 逻辑兼容 8051；OUT 低有效脉冲 | 定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽 |
| NRF24L01+ | VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI） | 3.3V 逻辑；8051 5V IO 需电平转换/分压 | STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |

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
    // 备注：24C02 EEPROM
}
```

## 使用与核验建议

本页聚焦经典 8051 的「24C02 EEPROM」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC89C52RC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护。
- 边界条件：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「24C02 EEPROM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「24C02 EEPROM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）
- Keil C51 User's Guide & 8051 Instruction Set Manual
- 经典 8051 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-classic51-wiring-002](./r01-classic51-wiring-002.md)

---

**上一篇**：[经典 8051 模块接线速查表：GPS NEO-6M（AT89S52）](./r01-classic51-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 模块接线速查表：ESP8266 ESP-01（AT）（P89V51RD2 · R](./r01-classic51-wiring-004.md)
