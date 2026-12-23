---
title: "经典 8051 模块接线速查表：ESP8266 ESP-01（AT）（AT89C51）"
description: "经典 8051 模块接线速查表：ESP8266 ESP-01（AT）；适用 AT89C51 与 Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92"
sources:
  - "Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts"
  - "STC89C52RC/RD+ Series Datasheet（STC 官方，2021 修订）"
  - "Keil C51 User's Guide & 8051 Instruction Set Manual"
  - "经典 8051 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 经典 8051 模块接线速查表：ESP8266 ESP-01（AT）（AT89C51）

> **适用型号/版本**：经典 8051（代表型号：AT89C51）｜ **SDK/工具链**：Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89C51（经典 8051）
- 芯片/内核：8051 8-bit，12T 架构，11.0592/12 MHz
- 存储/SDK 版本：4–64 KB Flash，128–1024 B RAM，2 KB EEPROM（按型号）；Keil C51 v9.61 / SDCC 4.4.0 / STC-ISP v6.92
- 文档版本：Atmel AT89S52 Datasheet（1919D）, I/O Ports / Timers / UART / Interrupts
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ESP8266 ESP-01（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电气要求：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；施工提示：AT 串口 115200；供电不足重启；UART 缓冲/中断处理。
2. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；注意：强电隔离；感性负载吸收；上电默认电平防止误吸合；上电前用万用表核对 VCC-GND 不短路。
3. **ULN2003 步进电机** — VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；边界条件：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；易错点：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MAX485 RS485**：推荐接线 VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin；电气要求：5V 逻辑与 8051 兼容；差分 A/B 双绞线；施工提示：UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端。
5. **XPT2046 触摸屏** 接线：VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；电平/上拉/供电约束：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；注意：SPI 时序；ADC 坐标校准；触摸抖动滤波；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；边界条件：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；易错点：UART 波特率匹配；NMEA 解析；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C OLED SSD1306（软件 I2C）**：推荐接线 VCC→3.3V/5V（确认模块），GND→GND，SDA→P2.1（软件 I2C），SCL→P2.0（软件 I2C）；电气要求：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；施工提示：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查。
8. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；注意：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦；上电前用万用表核对 VCC-GND 不短路。
9. **DS1302 RTC** — VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；边界条件：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；易错点：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DHT11/DHT22**：推荐接线 VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 逻辑与 8051 兼容；施工提示：时序严格；中断会破坏时序；读间隔 ≥1/2s。
11. **SX1278 LoRa** 接线：VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大；注意：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V；上电前用万用表核对 VCC-GND 不短路。
12. **红外接收头** — VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；边界条件：5V 逻辑兼容 8051；OUT 低有效脉冲；易错点：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V | 3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大 | AT 串口 115200；供电不足重启；UART 缓冲/中断处理 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容 | 强电隔离；感性负载吸收；上电默认电平防止误吸合 |
| ULN2003 步进电机 | VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机 | ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电 | 按相序激励（四相八拍）；断电保持力矩与温升；步进角换算 |
| MAX485 RS485 | VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin | 5V 逻辑与 8051 兼容；差分 A/B 双绞线 | UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端 |
| XPT2046 触摸屏 | VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO | SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认 | SPI 时序；ADC 坐标校准；触摸抖动滤波 |
| GPS NEO-6M | VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX | 模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压 | UART 波特率匹配；NMEA 解析；室内无定位 |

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
    // 备注：ESP8266 ESP-01（AT）
}
```

## 使用与核验建议

把本表当作经典 8051 的「ESP8266 ESP-01（AT）」检查单：硬件上先查 AT89C51 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：AT 串口 115200；供电不足重启；UART 缓冲/中断处理。
- 边界条件：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以经典 8051 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「ESP8266 ESP-01（AT）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ESP8266 ESP-01（AT）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-classic51-wiring-003](./r01-classic51-wiring-003.md)

---

**上一篇**：[经典 8051 工具链命令速查表：选项字节/熔丝（STC89C52RC）](./r01-classic51-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 模块接线速查表：GPS NEO-6M（AT89S52）](./r01-classic51-wiring-002.md)
