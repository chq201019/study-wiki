---
title: "STC8 模块接线速查表：ULN2003 步进电机（STC8A8K64S4A12）"
description: "STC8 模块接线速查表：ULN2003 步进电机；适用 STC8A8K64S4A12 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64S4A12 / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STC8 模块接线速查表：ULN2003 步进电机（STC8A8K64S4A12）

> **适用型号/版本**：STC8（代表型号：STC8A8K64S4A12）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8A8K64S4A12（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：模块接线（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ULN2003 步进电机**：推荐接线 VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机；电气要求：ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电；施工提示：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算。
2. **DS1302 RTC** 接线：VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT；电平/上拉/供电约束：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持；注意：晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持；上电前用万用表核对 VCC-GND 不短路。
3. **红外接收头** — VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉）；边界条件：5V 逻辑兼容 8051；OUT 低有效脉冲；易错点：定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器/矩阵键盘**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；4×4 键盘行/列→GPIO；电气要求：5V 上拉；机械抖动 RC/软件消抖；施工提示：矩阵键盘扫描需防鬼键/上拉；8051 IO 少需规划端口。
5. **MAX485 RS485** 接线：VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin；电平/上拉/供电约束：5V 逻辑与 8051 兼容；差分 A/B 双绞线；注意：UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20 温度** — VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认；易错点：微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（触发极性确认）；电气要求：继电器线圈由模块三极管/光耦驱动；8051 5V IO 兼容；施工提示：强电隔离；感性负载吸收；上电默认电平防止误吸合。
8. **ADC0832 / 外部 ADC** 接线：VCC→5V，GND→GND，CS/CLK/DI/DO→GPIO；CH0/CH1→模拟输入；电平/上拉/供电约束：5V 逻辑；模拟输入 0–5V；SPI 类似串行接口；注意：STC15/8 内置 ADC 可省外部芯片；经典 8051 需外部 ADC；参考电压稳定；上电前用万用表核对 VCC-GND 不短路。
9. **DHT11/DHT22** — VCC→5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 逻辑与 8051 兼容；易错点：时序严格；中断会破坏时序；读间隔 ≥1/2s；首次接线先只接电源与地，确认无发热再接入信号线。
10. **XPT2046 触摸屏**：推荐接线 VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→GPIO；电气要求：SPI 逻辑电平按模块（3.3V 常见）；8051 5V 需分压/确认；施工提示：SPI 时序；ADC 坐标校准；触摸抖动滤波。
11. **SX1278 LoRa** 接线：VCC→3.3V，GND→GND，NSS/SCK/MOSI/MISO/DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V 逻辑；5V 8051 需电平转换；发射峰值电流大；注意：STC8 硬件 SPI 可用；天线/频段；SPI 电平必须 3.3V；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306（软件 I2C）** — VCC→3.3V/5V（确认模块），GND→GND，SDA→P1.4 (I2C_SDA)，SCL→P1.5 (I2C_SCL)；边界条件：3.3V 逻辑模块接 5V 8051 需注意 I2C 上拉电平；建议电平转换或选 5V 兼容模块；易错点：8051 常软件模拟 I2C；上拉 4.7kΩ 到 3.3V；延时/应答检查；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ULN2003 步进电机 | VCC→5V，GND→GND，IN1–IN4→GPIO；OUT→五线步进电机 | ULN2003 内部达林顿+续流二极管；5V 电机电流大独立供电 | 按相序激励（四相八拍）；断电保持力矩与温升；步进角换算 |
| DS1302 RTC | VCC→3.3/5V，GND→GND，RST/SCLK/IO→GPIO；备用电池→VBAT | 3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持 | 晶振 32.768kHz；读写时序/寄存器 BCD 转换；掉电时间保持 |
| 红外接收头 | VCC→5V，GND→GND，OUT→GPIO（带 10k 上拉） | 5V 逻辑兼容 8051；OUT 低有效脉冲 | 定时器测量脉宽解码 NEC；环境光/电源干扰；长线屏蔽 |
| 旋转编码器/矩阵键盘 | A/B/按键→GPIO + 上拉，公共端→GND；4×4 键盘行/列→GPIO | 5V 上拉；机械抖动 RC/软件消抖 | 矩阵键盘扫描需防鬼键/上拉；8051 IO 少需规划端口 |
| MAX485 RS485 | VCC→5V，GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO/pin | 5V 逻辑与 8051 兼容；差分 A/B 双绞线 | UART 波特率与晶振/定时器匹配；DE 切换；120Ω 终端 |
| DS18B20 温度 | VCC→5V/3.3V，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V/3.3V 按模块；1-Wire 上拉；STC 5V IO 可读 3.3V 传感器通常可（VIH）但需确认 | 微秒延时需按晶振/1T 模式校准；单总线读取间隔；长线屏蔽 |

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
    // 备注：ULN2003 步进电机
}
```

## 使用与核验建议

排查 STC8 的「ULN2003 步进电机」问题时，先对照本表确认 STC8A8K64S4A12 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：按相序激励（四相八拍）；断电保持力矩与温升；步进角换算。
- 边界条件：3.3V/5V 按模块；三线接口；主电源断电由纽扣电池维持。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「ULN2003 步进电机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ULN2003 步进电机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stc8-wiring-006](./r01-stc8-wiring-006.md)

---

**上一篇**：[STC8 模块接线速查表：DHT11/DHT22（STC8G1K08A）](./r01-stc8-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 模块接线速查表：HC-SR04 超声波（STC8H4K64TL）](./r01-stc8-wiring-004.md)
