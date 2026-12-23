---
title: "STC89 模块接线速查表：红外接收头（STC89C52RC）"
description: "STC89 模块接线速查表：红外接收头；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C52RC / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STC89 模块接线速查表：红外接收头（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **红外接收头**：推荐接线 VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；电气要求：5V 逻辑兼容 8051；OUT 低有效脉冲；施工提示：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽。
2. **I2C OLED SSD1306（软件 I2C）** 接线：VCC→3.3V/5V（确认模块），GND→GND，SDA→P2.1（软件 I2C），SCL→P2.0（软件 I2C）；电平/上拉/供电约束：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；注意：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查；上电前用万用表核对 VCC-GND 不短路。
3. **ADC0832 / 外部 ADC** — VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入；边界条件：5V 逻辑；模拟输入 0–5V；SPI 类似串行接口；易错点：STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定；首次接线先只接电源与地，确认无发热再接入信号线。
4. **有源蜂鸣器/LED 数码管**：推荐接线 GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；电气要求：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；施工提示：共阴/共阳选型；三极管驱动；扫描频率避免闪烁。
5. **HC-SR04 超声波** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电平/上拉/供电约束：5V 逻辑直接兼容 8051；ECHO 5V 输入可；注意：用定时器测高电平时间；超时保护；测量间隔；上电前用万用表核对 VCC-GND 不短路。
6. **ULN2003 步进电机** — VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；边界条件：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；易错点：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SX1278 LoRa**：推荐接线 VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO；电气要求：3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大；施工提示：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V。
8. **24C02 EEPROM** 接线：VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；电平/上拉/供电约束：I2C 上拉电压与主控一致；地址 0x50–0x57；注意：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护；上电前用万用表核对 VCC-GND 不短路。
9. **MAX485 RS485** — VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin；边界条件：5V 逻辑与 8051 兼容；差分 A/B 双绞线；易错点：UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M**：推荐接线 VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；电气要求：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；施工提示：UART 波特率匹配；NMEA 解析；室内无定位。
11. **XPT2046 触摸屏** 接线：VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；电平/上拉/供电约束：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；注意：SPI 时序；ADC 坐标校准；触摸抖动滤波；上电前用万用表核对 VCC-GND 不短路。
12. **DHT11/DHT22** — VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 逻辑与 8051 兼容；易错点：时序严格；中断会破坏时序；读间隔 ≥1/2s；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 红外接收头 | VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉） | 5V 逻辑兼容 8051；OUT 低有效脉冲 | 定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽 |
| I2C OLED SSD1306（软件 I2C） | VCC→3.3V/5V（确认模块），GND→GND，SDA→P2.1（软件 I2C），SCL→P2.0（软件 I2C） | 3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块 | 8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查 |
| ADC0832 / 外部 ADC | VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入 | 5V 逻辑；模拟输入 0–5V；SPI 类似串行接口 | STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定 |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |
| HC-SR04 超声波 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 逻辑直接兼容 8051；ECHO 5V 输入可 | 用定时器测高电平时间；超时保护；测量间隔 |
| ULN2003 步进电机 | VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机 | ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电 | 按相序激励（四相八拍）；断电保持力矩与温升；步进角换算 |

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
    // 备注：红外接收头
}
```

## 使用与核验建议

本表用于 STC89 的「红外接收头」核对：先确认供电/共地与 STC89C52RC 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽。
- 边界条件：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「红外接收头」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「红外接收头」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- STC-ISP v6.92 用户手册（冷启动下载与选项）
- Keil C51 v9.61 User's Guide
- STC89 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stc89-wiring-003](./r01-stc89-wiring-003.md)

---

**上一篇**：[STC89 模块接线速查表：XPT2046 触摸屏（STC89LE52RC (3.3V) · R](./r01-stc89-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 API 对照速查表：低功耗进入与唤醒 API（AT89S51](./r02-classic51-api-001.md)
