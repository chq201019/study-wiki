---
title: "8051 工具链与下载模块接线速查表：HC-SR04 超声波（Keil C51 / SDCC / STC-ISP）"
description: "8051 工具链与下载模块接线速查表：HC-SR04 超声波；适用 Keil C51 / SDCC / STC-ISP 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / Keil C51 / SDCC / STC-ISP / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6"
sources:
  - "Keil C51 User's Guide (v9.61)"
  - "SDCC 4.4.0 Compiler Manual & MCS51 Port"
  - "STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation"
  - "8051 工具链与下载 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 8051 工具链与下载模块接线速查表：HC-SR04 超声波（Keil C51 / SDCC / STC-ISP）

> **适用型号/版本**：8051 工具链与下载（代表型号：Keil C51 / SDCC / STC-ISP）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Keil C51 / SDCC / STC-ISP（8051 工具链与下载）
- 芯片/内核：8051 8-bit（多型号统一工具链）
- 存储/SDK 版本：按目标型号（CODE/XDATA/DATA 空间限制不同）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 / stcgal 1.6
- 文档版本：Keil C51 User's Guide (v9.61)
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04 超声波**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 逻辑直接兼容 8051；ECHO 5V 输入可；施工提示：用定时器测高电平时间；超时保护；测量间隔。
2. **DHT11/DHT22** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 逻辑与 8051 兼容；注意：时序严格；中断会破坏时序；读间隔 ≥1/2s；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；边界条件：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；易错点：UART 波特率匹配；NMEA 解析；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
4. **有源蜂鸣器/LED 数码管**：推荐接线 GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；电气要求：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；施工提示：共阴/共阳选型；三极管驱动；扫描频率避免闪烁。
5. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；注意：AT 串口 115200；供电不足重启；UART 缓冲/中断处理；上电前用万用表核对 VCC-GND 不短路。
6. **XPT2046 触摸屏** — VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；边界条件：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；易错点：SPI 时序；ADC 坐标校准；触摸抖动滤波；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电气要求：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；施工提示：强电隔离；感性负载吸收；上电默认电平防止误吸合。
8. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；注意：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦；上电前用万用表核对 VCC-GND 不短路。
9. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO；边界条件：3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大；易错点：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DS18B20 温度**：推荐接线 VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；施工提示：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽。
11. **LCD1602 字符屏（8-bit）** 接线：VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉）；电平/上拉/供电约束：5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO；注意：STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO；上电前用万用表核对 VCC-GND 不短路。
12. **DS1302 RTC** — VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；边界条件：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；易错点：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04 超声波 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 逻辑直接兼容 8051；ECHO 5V 输入可 | 用定时器测高电平时间；超时保护；测量间隔 |
| DHT11/DHT22 | VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 逻辑与 8051 兼容 | 时序严格；中断会破坏时序；读间隔 ≥1/2s |
| GPS NEO-6M | VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX | 模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压 | UART 波特率匹配；NMEA 解析；室内无定位 |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V | 3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大 | AT 串口 115200；供电不足重启；UART 缓冲/中断处理 |
| XPT2046 触摸屏 | VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO | SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认 | SPI 时序；ADC 坐标校准；触摸抖动滤波 |

## 命令 / 代码片段

```c
/* 8051 工具链与下载 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：HC-SR04 超声波
}
```

## 使用与核验建议

把本表当作 8051 工具链与下载的「HC-SR04 超声波」检查单：硬件上先查 Keil C51 / SDCC / STC-ISP 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：用定时器测高电平时间；超时保护；测量间隔。
- 边界条件：5V 逻辑与 8051 兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 8051 工具链与下载对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04 超声波」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR04 超声波」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Keil C51 User's Guide (v9.61)
- SDCC 4.4.0 Compiler Manual & MCS51 Port
- STC-ISP v6.92 用户手册与 stcgal 1.6 Documentation
- 8051 工具链与下载硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-mcs51-toolchain-wiring-003](./r01-mcs51-toolchain-wiring-003.md)

---

**上一篇**：[8051 工具链与下载模块接线速查表：ADC0832 / 外部 ADC（AT89S52 / S](./r01-mcs51-toolchain-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载模块接线速查表：I2C OLED SSD1306（软件 I2C）（AT8](./r01-mcs51-toolchain-wiring-003.md)
