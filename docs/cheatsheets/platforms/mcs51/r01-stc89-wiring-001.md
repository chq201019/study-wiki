---
title: "STC89 模块接线速查表：L298N/TB6612 电机驱动（STC89C52RC）"
description: "STC89 模块接线速查表：L298N/TB6612 电机驱动；适用 STC89C52RC 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC89 模块接线速查表：L298N/TB6612 电机驱动（STC89C52RC）

> **适用型号/版本**：STC89（代表型号：STC89C52RC）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；施工提示：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦。
2. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；注意：强电隔离；感性负载吸收；上电默认电平防止误吸合；上电前用万用表核对 VCC-GND 不短路。
3. **红外接收头** — VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；边界条件：5V 逻辑兼容 8051；OUT 低有效脉冲；易错点：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DS1302 RTC**：推荐接线 VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；电气要求：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；施工提示：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持。
5. **ADC0832 / 外部 ADC** 接线：VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入；电平/上拉/供电约束：5V 逻辑；模拟输入 0–5V；SPI 类似串行接口；注意：STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI）；边界条件：3.3V 逻辑；8051 5V IO 需电平转换/分压；易错点：STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin；电气要求：5V 逻辑与 8051 兼容；差分 A/B 双绞线；施工提示：UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端。
8. **GPS NEO-6M** 接线：VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；电平/上拉/供电约束：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；注意：UART 波特率匹配；NMEA 解析；室内无定位；上电前用万用表核对 VCC-GND 不短路。
9. **DHT11/DHT22** — VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 逻辑与 8051 兼容；易错点：时序严格；中断会破坏时序；读间隔 ≥1/2s；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2C OLED SSD1306（软件 I2C）**：推荐接线 VCC→3.3V/5V（确认模块），GND→GND，SDA→P2.1（软件 I2C），SCL→P2.0（软件 I2C）；电气要求：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；施工提示：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查。
11. **HC-SR04 超声波** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电平/上拉/供电约束：5V 逻辑直接兼容 8051；ECHO 5V 输入可；注意：用定时器测高电平时间；超时保护；测量间隔；上电前用万用表核对 VCC-GND 不短路。
12. **DS18B20 温度** — VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；易错点：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号 | 8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容 | 强电隔离；感性负载吸收；上电默认电平防止误吸合 |
| 红外接收头 | VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉） | 5V 逻辑兼容 8051；OUT 低有效脉冲 | 定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽 |
| DS1302 RTC | VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT | 3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持 | 晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持 |
| ADC0832 / 外部 ADC | VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入 | 5V 逻辑；模拟输入 0–5V；SPI 类似串行接口 | STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定 |
| NRF24L01+ | VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI） | 3.3V 逻辑；8051 5V IO 需电平转换/分压 | STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF |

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
    // 备注：L298N/TB6612 电机驱动
}
```

## 使用与核验建议

用于 STC89 项目评审时，可按「L298N/TB6612 电机驱动」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STC89C52RC 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦。
- 边界条件：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「L298N/TB6612 电机驱动」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「L298N/TB6612 电机驱动」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stc89-wiring-004](./r01-stc89-wiring-004.md)

---

**上一篇**：[STC89 工具链命令速查表：反汇编/列表（STC89C52RC）](./r01-stc89-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 模块接线速查表：ESP8266 ESP-01（AT）（STC89C58RD+ · R](./r01-stc89-wiring-002.md)
