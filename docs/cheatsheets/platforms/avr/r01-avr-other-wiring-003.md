---
title: "其他 AVR 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega4809 (megaAVR 0-series)）"
description: "其他 AVR 模块接线速查表：INA219 / ADS1115（3.3V 模块）；适用 ATmega4809 (megaAVR 0-series) 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809 (megaAVR 0-series) / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega4809 (megaAVR 0-series)）

> **适用型号/版本**：其他 AVR（代表型号：ATmega4809 (megaAVR 0-series)）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega4809 (megaAVR 0-series)（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 / ADS1115（3.3V 模块）**：推荐接线 VCC→3.3V/5V（按模块），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；电气要求：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；施工提示：先确认模块是否 5V 容忍；地址配置；输入量程。
2. **ST7789/ILI9341 SPI TFT** 接线：VCC→3.3V/5V（模块按说明），GND→GND，SCL→PE3 (SPI0_SCK):PE0 (SPI0_MOSI)，CS→PE4 (SPI0_SS)，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；注意：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM；上电前用万用表核对 VCC-GND 不短路。
3. **HX711 称重** — VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；边界条件：5V 模块逻辑兼容 AVR；AVDD 滤波；易错点：定时器控制 SCK；校准去皮；与电机隔离；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；施工提示：pulseIn 阻塞；超时处理；测量间隔 ≥60ms。
5. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；注意：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306** — VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；边界条件：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；易错点：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；首次接线先只接电源与地，确认无发热再接入信号线。
7. **NRF24L01+**：推荐接线 VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)；电气要求：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；施工提示：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET。
8. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电平/上拉/供电约束：堵转电流大独立供电；5V 信号兼容 AVR；注意：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；边界条件：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；易错点：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断；首次接线先只接电源与地，确认无发热再接入信号线。
10. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电气要求：5V 上拉；机械抖动 RC 消抖；施工提示：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280（3.3V）** — VCC→3.3V，GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；边界条件：3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108）；易错点：很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| ST7789/ILI9341 SPI TFT | VCC→3.3V/5V（模块按说明），GND→GND，SCL→PE3 (SPI0_SCK):PE0 (SPI0_MOSI)，CS→PE4 (SPI0_SS)，DC/RST→GPIO | 3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流 | SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM |
| HX711 称重 | VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO | 5V 模块逻辑兼容 AVR；AVDD 滤波 | 定时器控制 SCK；校准去皮；与电机隔离 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可 | pulseIn 阻塞；超时处理；测量间隔 ≥60ms |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V | 3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大 | 供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板 |
| I2C OLED SSD1306 | VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL) | UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍 | 5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：INA219 / ADS1115（3.3V 模块）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦其他 AVR 的「INA219 / ADS1115（3.3V 模块）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega4809 (megaAVR 0-series) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：先确认模块是否 5V 容忍；地址配置；输入量程。
- 边界条件：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「INA219 / ADS1115（3.3V 模块）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 / ADS1115（3.3V 模块）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-avr-other-wiring-001](./r01-avr-other-wiring-001.md)

---

**上一篇**：[其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega1284P · R0](./r01-avr-other-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：SX1278 LoRa（ATmega32A）](./r01-avr-other-wiring-004.md)
