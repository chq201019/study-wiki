---
title: "ATmega2560 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega2560-16AU）"
description: "ATmega2560 模块接线速查表：INA219 / ADS1115（3.3V 模块）；适用 ATmega2560-16AU 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega2560 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega2560-16AU）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560-16AU）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560-16AU（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 / ADS1115（3.3V 模块）**：推荐接线 VCC→3.3V/5V（按模块），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL)；电气要求：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；施工提示：先确认模块是否 5V 容忍；地址配置；输入量程。
2. **WS2812B 灯带** 接线：VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电平/上拉/供电约束：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；注意：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器/按键** — A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；边界条件：5V 上拉；机械抖动 RC 消抖；易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
5. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电平/上拉/供电约束：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；注意：pulseIn 阻塞；超时处理；测量间隔 ≥60ms；上电前用万用表核对 VCC-GND 不短路。
6. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；边界条件：堵转电流大独立供电；5V 信号兼容 AVR；易错点：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20**：推荐接线 VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；施工提示：寄生供电需强上拉；多传感器地址；长线降速/屏蔽。
8. **HX711 称重** 接线：VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：5V 模块逻辑兼容 AVR；AVDD 滤波；注意：定时器控制 SCK；校准去皮；与电机隔离；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M** — VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；易错点：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3.3V/5V（模块按说明），GND→GND，SCL→D52 (SCK):D51 (MOSI)，CS→D53 (SS)，DC/RST→GPIO；电气要求：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；施工提示：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM。
11. **BME280/BMP280（3.3V）** 接线：VCC→3.3V，GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL)；电平/上拉/供电约束：3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108）；注意：很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压；上电前用万用表核对 VCC-GND 不短路。
12. **NRF24L01+** — VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D53 (SS)，SCK→D52 (SCK)，MOSI→D51 (MOSI)，MISO→D50 (MISO)；边界条件：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；易错点：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω） | 5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA | UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| MPU6050（3.3V 模块） | VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL) | 5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V | 先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可 | pulseIn 阻塞；超时处理；测量间隔 ≥60ms |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等） | 堵转电流大独立供电；5V 信号兼容 AVR | Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位 |

## 命令 / 代码片段

```c
/* ATmega2560 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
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

阅读顺序建议：先看 12 个核心要点建立 ATmega2560「INA219 / ADS1115（3.3V 模块）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega2560-16AU 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：先确认模块是否 5V 容忍；地址配置；输入量程。
- 边界条件：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「INA219 / ADS1115（3.3V 模块）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 / ADS1115（3.3V 模块）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega2560 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-atmega2560-wiring-005](./r01-atmega2560-wiring-005.md)

---

**上一篇**：[ATmega2560 模块接线速查表：MPU6050（3.3V 模块）（ATmega2560 (](./r01-atmega2560-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 模块接线速查表：microSD（SPI）（Arduino Mega 256](./r01-atmega2560-wiring-003.md)
