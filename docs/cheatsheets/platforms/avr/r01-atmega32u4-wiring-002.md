---
title: "ATmega32U4 模块接线速查表：GPS NEO-6M（Arduino Micro）"
description: "ATmega32U4 模块接线速查表：GPS NEO-6M；适用 Arduino Micro 与 Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC"
  - "Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega32U4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：GPS NEO-6M（Arduino Micro）

> **适用型号/版本**：ATmega32U4（代表型号：Arduino Micro）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Micro（ATmega32U4）
- 芯片/内核：AVR 8-bit RISC，16 MHz，原生 USB 2.0 Full-Speed
- 存储/SDK 版本：32 KB Flash，2.5 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / LUFA / avr-gcc 7.3.0
- 文档版本：Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M**：推荐接线 VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；施工提示：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位。
2. **ST7789/ILI9341 SPI TFT** 接线：VCC→3.3V/5V（模块按说明），GND→GND，SCL→D15 (PB1/SCK):D16 (PB2/MOSI)，CS→D17 (PB0/SS)，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；注意：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器/按键** — A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；边界条件：5V 上拉；机械抖动 RC 消抖；易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D2 (PD1/SDA)，SCL→D3 (PD0/SCL)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
5. **microSD（SPI）** 接线：VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D17 (PB0/SS)，MOSI→D16 (PB2/MOSI)，MISO→D14 (PB3/MISO)，SCK→D15 (PB1/SCK)；电平/上拉/供电约束：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；注意：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20** — VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；易错点：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电气要求：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；施工提示：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
8. **NRF24L01+** 接线：VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D17 (PB0/SS)，SCK→D15 (PB1/SCK)，MOSI→D16 (PB2/MOSI)，MISO→D14 (PB3/MISO)；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；注意：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；上电前用万用表核对 VCC-GND 不短路。
9. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS→D17 (PB0/SS)，SCK→D15 (PB1/SCK)，MOSI→D16 (PB2/MOSI)，MISO→D14 (PB3/MISO)，DIO0/RESET→GPIO；边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；易错点：发射电流大加电容；频段法规；SPI 电平必须转换；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MAX485 RS485**：推荐接线 VCC→5V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：5V 逻辑与 MAX485 直接兼容；差分 A/B 双绞线；施工提示：DE/RE 切换；120Ω 终端；长线浪涌保护/共地。
11. **I2C OLED SSD1306** 接线：VCC→5V（或 3.3V 模块确认），GND→GND，SDA→D2 (PD1/SDA)，SCL→D3 (PD0/SCL)；电平/上拉/供电约束：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；注意：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280（3.3V）** — VCC→3.3V，GND→GND，SDA→D2 (PD1/SDA)，SCL→D3 (PD0/SCL)；边界条件：3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108）；易错点：很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M | VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO | 模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认 | SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位 |
| ST7789/ILI9341 SPI TFT | VCC→3.3V/5V（模块按说明），GND→GND，SCL→D15 (PB1/SCK):D16 (PB2/MOSI)，CS→D17 (PB0/SS)，DC/RST→GPIO | 3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流 | SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| MPU6050（3.3V 模块） | VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D2 (PD1/SDA)，SCL→D3 (PD0/SCL) | 5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V | 先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子 |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D17 (PB0/SS)，MOSI→D16 (PB2/MOSI)，MISO→D14 (PB3/MISO)，SCK→D15 (PB1/SCK) | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |
| DS18B20 | VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V 供电与 AVR 兼容；1-Wire 上拉到 5V | 寄生供电需强上拉；多传感器地址；长线降速/屏蔽 |

## 命令 / 代码片段

```c
/* ATmega32U4 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：GPS NEO-6M；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega32U4 的「GPS NEO-6M」往往牵涉时钟、复用与电平三处约束，Arduino Micro 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位。
- 边界条件：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega32U4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega32U4 Datasheet DS00004752A (2020), I/O Ports / USB / Timers / ADC
- Arduino Leonardo Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega32U4 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-atmega32u4-wiring-003](./r01-atmega32u4-wiring-003.md)

---

**上一篇**：[ATmega32U4 模块接线速查表：ESP8266 ESP-01（AT）（ATmega32U4](./r01-atmega32u4-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 模块接线速查表：HX711 称重（Pro Micro (ATmega32U](./r01-atmega32u4-wiring-003.md)
