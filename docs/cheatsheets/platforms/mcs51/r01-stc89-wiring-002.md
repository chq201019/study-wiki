---
title: "STC89 模块接线速查表：ESP8266 ESP-01（AT）（STC89C58RD+）"
description: "STC89 模块接线速查表：ESP8266 ESP-01（AT）；适用 STC89C58RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C58RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STC89 模块接线速查表：ESP8266 ESP-01（AT）（STC89C58RD+）

> **适用型号/版本**：STC89（代表型号：STC89C58RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C58RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ESP8266 ESP-01（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电气要求：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；施工提示：AT 串口 115200；供电不足重启；UART 缓冲/中断处理。
2. **有源蜂鸣器/LED 数码管** 接线：GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；电平/上拉/供电约束：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；注意：共阴/共阳选型；三极管驱动；扫描频率避免闪烁；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；边界条件：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；易错点：UART 波特率匹配；NMEA 解析；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；施工提示：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦。
5. **24C02 EEPROM** 接线：VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；电平/上拉/供电约束：I2C 上拉电压与主控一致；地址 0x50–0x57；注意：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI）；边界条件：3.3V 逻辑；8051 5V IO 需电平转换/分压；易错点：STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS1302 RTC**：推荐接线 VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；电气要求：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；施工提示：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持。
8. **HC-SR04 超声波** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电平/上拉/供电约束：5V 逻辑直接兼容 8051；ECHO 5V 输入可；注意：用定时器测高电平时间；超时保护；测量间隔；上电前用万用表核对 VCC-GND 不短路。
9. **LCD1602 字符屏（8-bit）** — VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉）；边界条件：5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO；易错点：STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO；首次接线先只接电源与地，确认无发热再接入信号线。
10. **红外接收头**：推荐接线 VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；电气要求：5V 逻辑兼容 8051；OUT 低有效脉冲；施工提示：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽。
11. **ULN2003 步进电机** 接线：VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；电平/上拉/供电约束：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；注意：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算；上电前用万用表核对 VCC-GND 不短路。
12. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（触发极性确认）；边界条件：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；易错点：强电隔离；感性负载吸收；上电默认电平防止误吸合；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V | 3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大 | AT 串口 115200；供电不足重启；UART 缓冲/中断处理 |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |
| GPS NEO-6M | VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX | 模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压 | UART 波特率匹配；NMEA 解析；室内无定位 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号 | 8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦 |
| 24C02 EEPROM | VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC | I2C 上拉电压与主控一致；地址 0x50–0x57 | 软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护 |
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
    // 备注：ESP8266 ESP-01（AT）
}
```

## 使用与核验建议

排查 STC89 的「ESP8266 ESP-01（AT）」问题时，先对照本表确认 STC89C58RD+ 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：AT 串口 115200；供电不足重启；UART 缓冲/中断处理。
- 边界条件：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从经典 8051 迁到 STC89 时：先核对目标平台 Pin Definitions/设备树中与「ESP8266 ESP-01（AT）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ESP8266 ESP-01（AT）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stc89-wiring-001](./r01-stc89-wiring-001.md)

---

**上一篇**：[STC89 模块接线速查表：L298N/TB6612 电机驱动（STC89C52RC](./r01-stc89-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 模块接线速查表：LCD1602 字符屏（8-bit）（STC90C516RD+](./r01-stc89-wiring-003.md)
