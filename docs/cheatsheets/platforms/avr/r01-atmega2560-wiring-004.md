---
title: "ATmega2560 模块接线速查表：旋转编码器/按键（ATmega2560 (Arduino Mega 2560 R3)）"
description: "ATmega2560 模块接线速查表：旋转编码器/按键；适用 ATmega2560 (Arduino Mega 2560 R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560 (Arduino Mega 2560 R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega2560 模块接线速查表：旋转编码器/按键（ATmega2560 (Arduino Mega 2560 R3)）

> **适用型号/版本**：ATmega2560（代表型号：ATmega2560 (Arduino Mega 2560 R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega2560 (Arduino Mega 2560 R3)（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电气要求：5V 上拉；机械抖动 RC 消抖；施工提示：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
2. **GPS NEO-6M** 接线：VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；注意：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；易错点：pulseIn 阻塞；超时处理；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（SPI）**：推荐接线 VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D53 (SS)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，SCK→D52 (SCK)；电气要求：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；施工提示：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速。
5. **HX711 称重** 接线：VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：5V 模块逻辑兼容 AVR；AVDD 滤波；注意：定时器控制 SCK；校准去皮；与电机隔离；上电前用万用表核对 VCC-GND 不短路。
6. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS→D53 (SS)，SCK→D52 (SCK)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，DIO0/RESET→GPIO；边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；易错点：发射电流大加电容；频段法规；SPI 电平必须转换；首次接线先只接电源与地，确认无发热再接入信号线。
7. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电气要求：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；施工提示：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
8. **MAX485 RS485** 接线：VCC→5V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：5V 逻辑与 MAX485 直接兼容；差分 A/B 双绞线；注意：DE/RE 切换；120Ω 终端；长线浪涌保护/共地；上电前用万用表核对 VCC-GND 不短路。
9. **ST7789/ILI9341 SPI TFT** — VCC→3.3V/5V（模块按说明），GND→GND，SCL→D52 (SCK):D51 (MOSI)，CS→D53 (SS)，DC/RST→GPIO；边界条件：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；易错点：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电气要求：堵转电流大独立供电；5V 信号兼容 AVR；施工提示：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **LED/蜂鸣器/继电器** — GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；边界条件：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；易错点：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| GPS NEO-6M | VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO | 模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认 | SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可 | pulseIn 阻塞；超时处理；测量间隔 ≥60ms |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D53 (SS)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，SCK→D52 (SCK) | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |
| HX711 称重 | VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO | 5V 模块逻辑兼容 AVR；AVDD 滤波 | 定时器控制 SCK；校准去皮；与电机隔离 |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→D53 (SS)，SCK→D52 (SCK)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |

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
    // 备注：旋转编码器/按键；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本表用于 ATmega2560 的「旋转编码器/按键」核对：先确认供电/共地与 ATmega2560 (Arduino Mega 2560 R3) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
- 边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ATmega2560 模块接线速查表：microSD（SPI）（Arduino Mega 256](./r01-atmega2560-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 模块接线速查表：ESP8266 ESP-01（AT）（ATmega2560](./r01-atmega2560-wiring-005.md)
