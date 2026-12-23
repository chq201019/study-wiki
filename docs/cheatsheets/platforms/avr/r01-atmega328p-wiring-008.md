---
title: "ATmega328P 模块接线速查表：HX711 称重（ATmega328PB）"
description: "ATmega328P 模块接线速查表：HX711 称重；适用 ATmega328PB 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328PB / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega328P 模块接线速查表：HX711 称重（ATmega328PB）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328PB）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328PB（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HX711 称重**：推荐接线 VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；电气要求：5V 模块逻辑兼容 AVR；AVDD 滤波；施工提示：定时器控制 SCK；校准去皮；与电机隔离。
2. **I2C OLED SSD1306** 接线：VCC→5V（或 3.3V 模块确认），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电平/上拉/供电约束：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；注意：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；易错点：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
4. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电气要求：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；施工提示：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
5. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；电平/上拉/供电约束：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；注意：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20** — VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；易错点：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
8. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；注意：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；上电前用万用表核对 VCC-GND 不短路。
9. **旋转编码器/按键** — A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；边界条件：5V 上拉；机械抖动 RC 消抖；易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；施工提示：pulseIn 阻塞；超时处理；测量间隔 ≥60ms。
11. **DHT22/DHT11** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电平/上拉/供电约束：5V 供电输出 5V 与 AVR 兼容；注意：读间隔；库兼容；长线干扰；上电前用万用表核对 VCC-GND 不短路。
12. **ST7789/ILI9341 SPI TFT** — VCC→3.3V/5V（模块按说明），GND→GND，SCL→D13 (PB5):D11 (PB3)，CS→D10 (PB2)，DC/RST→GPIO；边界条件：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；易错点：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HX711 称重 | VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO | 5V 模块逻辑兼容 AVR；AVDD 滤波 | 定时器控制 SCK；校准去皮；与电机隔离 |
| I2C OLED SSD1306 | VCC→5V（或 3.3V 模块确认），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5) | UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍 | 5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C |
| GPS NEO-6M | VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO | 模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认 | SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位 |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω） | 5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA | UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认高/低触发） | 5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦） | 强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈 |
| DS18B20 | VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V 供电与 AVR 兼容；1-Wire 上拉到 5V | 寄生供电需强上拉；多传感器地址；长线降速/屏蔽 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：HX711 称重；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「HX711 称重」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328PB 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：定时器控制 SCK；校准去皮；与电机隔离。
- 边界条件：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「HX711 称重」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HX711 称重」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-atmega328p-wiring-004](./r01-atmega328p-wiring-004.md)

---

**上一篇**：[ATmega328P 模块接线速查表：BME280/BMP280（3.3V）（Pro Mini](./r01-atmega328p-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 API 对照速查表：PWM 输出（ATmega2560 (Arduino](./r01-atmega2560-api-001.md)
