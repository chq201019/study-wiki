---
title: "STC15 模块接线速查表：SX1278 LoRa（STC15F2K60S2）"
description: "STC15 模块接线速查表：SX1278 LoRa；适用 STC15F2K60S2 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STC15 模块接线速查表：SX1278 LoRa（STC15F2K60S2）

> **适用型号/版本**：STC15（代表型号：STC15F2K60S2）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SX1278 LoRa**：推荐接线 VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO；电气要求：3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大；施工提示：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V。
2. **I2C OLED SSD1306（软件 I2C）** 接线：VCC→3.3V/5V（确认模块），GND→GND，SDA→P1.4（软件 I2C），SCL→P1.5（软件 I2C）；电平/上拉/供电约束：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；注意：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查；上电前用万用表核对 VCC-GND 不短路。
3. **XPT2046 触摸屏** — VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；边界条件：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；易错点：SPI 时序；ADC 坐标校准；触摸抖动滤波；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ESP8266 ESP-01（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电气要求：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；施工提示：AT 串口 115200；供电不足重启；UART 缓冲/中断处理。
5. **DS1302 RTC** 接线：VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；电平/上拉/供电约束：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；注意：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持；上电前用万用表核对 VCC-GND 不短路。
6. **L298N/TB6612 电机驱动** — 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；易错点：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦；首次接线先只接电源与地，确认无发热再接入信号线。
7. **24C02 EEPROM**：推荐接线 VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；电气要求：I2C 上拉电压与主控一致；地址 0x50–0x57；施工提示：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；注意：强电隔离；感性负载吸收；上电默认电平防止误吸合；上电前用万用表核对 VCC-GND 不短路。
9. **有源蜂鸣器/LED 数码管** — GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；边界条件：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；易错点：共阴/共阳选型；三极管驱动；扫描频率避免闪烁；首次接线先只接电源与地，确认无发热再接入信号线。
10. **红外接收头**：推荐接线 VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；电气要求：5V 逻辑兼容 8051；OUT 低有效脉冲；施工提示：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽。
11. **DS18B20 温度** 接线：VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；注意：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **HC-SR04 超声波** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 逻辑直接兼容 8051；ECHO 5V 输入可；易错点：用定时器测高电平时间；超时保护；测量间隔；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO | 3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大 | STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V |
| I2C OLED SSD1306（软件 I2C） | VCC→3.3V/5V（确认模块），GND→GND，SDA→P1.4（软件 I2C），SCL→P1.5（软件 I2C） | 3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块 | 8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查 |
| XPT2046 触摸屏 | VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO | SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认 | SPI 时序；ADC 坐标校准；触摸抖动滤波 |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V | 3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大 | AT 串口 115200；供电不足重启；UART 缓冲/中断处理 |
| DS1302 RTC | VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT | 3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持 | 晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号 | 8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦 |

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
    // 备注：SX1278 LoRa
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC15「SX1278 LoRa」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC15F2K60S2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V。
- 边界条件：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「SX1278 LoRa」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SX1278 LoRa」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- STC15 用户手册与 STC-ISP v6.92（2026-12 核验）
- Keil C51 v9.61 User's Guide（STC15 器件支持包）
- STC15 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stc15-wiring-001](./r01-stc15-wiring-001.md)

---

**上一篇**：[STC15 模块接线速查表：ULN2003 步进电机（STC15W408AS](./r01-stc15-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 API 对照速查表：I2C 主机（软件模拟）（STC89C52RC](./r01-stc89-api-001.md)
