---
title: "STC8 模块接线速查表：继电器模块（STC8H8K64U）"
description: "STC8 模块接线速查表：继电器模块；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STC8 模块接线速查表：继电器模块（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电气要求：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；施工提示：强电隔离；感性负载吸收；上电默认电平防止误吸合。
2. **XPT2046 触摸屏** 接线：VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；电平/上拉/供电约束：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；注意：SPI 时序；ADC 坐标校准；触摸抖动滤波；上电前用万用表核对 VCC-GND 不短路。
3. **L298N/TB6612 电机驱动** — 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号；易错点：8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦；首次接线先只接电源与地，确认无发热再接入信号线。
4. **LCD1602 字符屏（8-bit）**：推荐接线 VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉）；电气要求：5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO；施工提示：STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO。
5. **GPS NEO-6M** 接线：VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX；电平/上拉/供电约束：模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压；注意：UART 波特率匹配；NMEA 解析；室内无定位；上电前用万用表核对 VCC-GND 不短路。
6. **有源蜂鸣器/LED 数码管** — GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片；边界条件：8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动；易错点：共阴/共阳选型；三极管驱动；扫描频率避免闪烁；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20 温度**：推荐接线 VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；施工提示：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽。
8. **红外接收头** 接线：VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；电平/上拉/供电约束：5V 逻辑兼容 8051；OUT 低有效脉冲；注意：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+** — VCC→3.3V，GND→GND，CE→GPIO，CSN/SCK/MOSI/MISO→GPIO（SPI 模拟/STC8 硬件 SPI）；边界条件：3.3V 逻辑；8051 5V IO 需电平转换/分压；易错点：STC8 硬件 SPI 更快；软件 SPI 注意时序与延时；VCC 加 10uF+100nF；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2C OLED SSD1306（软件 I2C）**：推荐接线 VCC→3.3V/5V（确认模块），GND→GND，SDA→P1.4 (I2C_SDA)，SCL→P1.5 (I2C_SCL)；电气要求：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；施工提示：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查。
11. **ULN2003 步进电机** 接线：VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；电平/上拉/供电约束：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；注意：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算；上电前用万用表核对 VCC-GND 不短路。
12. **24C02 EEPROM** — VCC→5V/3.3V，GND→GND，SDA/SCL→GPIO + 4.7k 上拉；A0–A2→GND/VCC；边界条件：I2C 上拉电压与主控一致；地址 0x50–0x57；易错点：软件 I2C 写周期约 5ms 需等待；页写边界；掉电保护；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（触发极性确认） | 继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容 | 强电隔离；感性负载吸收；上电默认电平防止误吸合 |
| XPT2046 触摸屏 | VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO | SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认 | SPI 时序；ADC 坐标校准；触摸抖动滤波 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；8051 5V GPIO 兼容 L298N；TB6612 逻辑 3.3V/5V 按型号 | 8051 无硬件 PWM 时用软件 PWM/定时器；电机噪声与电源去耦 |
| LCD1602 字符屏（8-bit） | VSS→GND，VDD→5V，VO→10k 电位器，RS/RW/E→GPIO，D0–D7→P0（需 10k 排阻上拉） | 5V 逻辑；P0 开漏必须上拉；对比度电位器调 VO | STC89 5V 直接兼容；吐泡/乱码先查初始化时序与忙标志；4-bit 模式省 IO |
| GPS NEO-6M | VCC→5V/3.3V（模块），GND→GND，TX→RX，RX→TX | 模块 UART 3.3V TTL；接 5V 8051 RX 通常可，5V TX 到模块 RX 需分压 | UART 波特率匹配；NMEA 解析；室内无定位 |
| 有源蜂鸣器/LED 数码管 | GPIO→限流电阻/三极管/MOSFET→负载；数码管段选经限流电阻/驱动芯片 | 8051 端口灌/拉电流有限；P0 开漏需上拉；多位数码管需动态扫描驱动 | 共阴/共阳选型；三极管驱动；扫描频率避免闪烁 |

## 命令 / 代码片段

```c
/* STC8 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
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
    // 备注：继电器模块
}
```

## 使用与核验建议

本页聚焦 STC8 的「继电器模块」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STC8H8K64U 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：强电隔离；感性负载吸收；上电默认电平防止误吸合。
- 边界条件：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stc8-wiring-002](./r01-stc8-wiring-002.md)

---

**上一篇**：[STC8 工具链命令速查表：烧录失败排查（STC8G1K08A）](./r01-stc8-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 模块接线速查表：DHT11/DHT22（STC8G1K08A）](./r01-stc8-wiring-002.md)
