---
title: "STC15 模块接线速查表：DS18B20 温度（STC15F2K60S2）"
description: "STC15 模块接线速查表：DS18B20 温度；适用 STC15F2K60S2 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STC15 模块接线速查表：DS18B20 温度（STC15F2K60S2）

> **适用型号/版本**：STC15（代表型号：STC15F2K60S2）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DS18B20 温度**：推荐接线 VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；施工提示：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽。
2. **24C02 EEPROM** 接线：VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；电平/上拉/供电约束：I2C 上拉电压与主控一致；地址 0x50–0x57；注意：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护；上电前用万用表核对 VCC-GND 不短路。
3. **NRF24L01+** — VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI）；边界条件：3.3V 逻辑；8051 5V IO 需电平转换/分压；易错点：STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF；首次接线先只接电源与地，确认无发热再接入信号线。
4. **LCD1602 字符屏（8-bit）**：推荐接线 VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉）；电气要求：5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO；施工提示：STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO。
5. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电平/上拉/供电约束：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；注意：强电隔离；感性负载吸收；上电默认电平防止误吸合；上电前用万用表核对 VCC-GND 不短路。
6. **有源蜂鸣器/LED 数码管** — GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；边界条件：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；易错点：共阴/共阳选型；三极管驱动；扫描频率避免闪烁；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ULN2003 步进电机**：推荐接线 VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；电气要求：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；施工提示：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算。
8. **DHT11/DHT22** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 逻辑与 8051 兼容；注意：时序严格；中断会破坏时序；读间隔 ≥1/2s；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR04 超声波** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 逻辑直接兼容 8051；ECHO 5V 输入可；易错点：用定时器测高电平时间；超时保护；测量间隔；首次接线先只接电源与地，确认无发热再接入信号线。
10. **XPT2046 触摸屏**：推荐接线 VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；电气要求：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；施工提示：SPI 时序；ADC 坐标校准；触摸抖动滤波。
11. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 交叉并经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电；8051 5V TX 需分压/电平转换到 3.3V；电流峰值大；注意：AT 串口 115200；供电不足重启；UART 缓冲/中断处理；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306（软件 I2C）** — VCC→3.3V/5V（确认模块），GND→GND，SDA→P1.4（软件 I2C），SCL→P1.5（软件 I2C）；边界条件：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；易错点：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DS18B20 温度 | VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认 | 微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽 |
| 24C02 EEPROM | VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC | I2C 上拉电压与主控一致；地址 0x50–0x57 | 软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护 |
| NRF24L01+ | VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI） | 3.3V 逻辑；8051 5V IO 需电平转换/分压 | STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF |
| LCD1602 字符屏（8-bit） | VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉） | 5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO | STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容 | 强电隔离；感性负载吸收；上电默认电平防止误吸合 |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |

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
    // 备注：DS18B20 温度
}
```

## 使用与核验建议

在 STC15F2K60S2 上落实「DS18B20 温度」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽。
- 边界条件：I2C 上拉电压与主控一致；地址 0x50–0x57。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「DS18B20 温度」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DS18B20 温度」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stc15-wiring-004](./r01-stc15-wiring-004.md)

---

**上一篇**：[STC15 模块接线速查表：SX1278 LoRa（STC15W408AS）](./r01-stc15-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 模块接线速查表：DS18B20 温度（STC15W4K56S4）](./r01-stc15-wiring-003.md)
