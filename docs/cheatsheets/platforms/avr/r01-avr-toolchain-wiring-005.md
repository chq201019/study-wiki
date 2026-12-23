---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：WS2812B 灯带（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：WS2812B 灯带；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 硬件设计指南与模块数据手册（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：WS2812B 灯带（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电气要求：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；施工提示：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
2. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；电平/上拉/供电约束：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；注意：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；上电前用万用表核对 VCC-GND 不短路。
3. **LED/蜂鸣器/继电器** — GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；边界条件：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；易错点：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管；首次接线先只接电源与地，确认无发热再接入信号线。
4. **I2C OLED SSD1306**：推荐接线 VCC→5V（或 3.3V 模块确认），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电气要求：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；施工提示：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C。
5. **INA219 / ADS1115（3.3V 模块）** 接线：VCC→3.3V/5V（按模块），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电平/上拉/供电约束：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；注意：先确认模块是否 5V 容忍；地址配置；输入量程；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789/ILI9341 SPI TFT** — VCC→3.3V/5V（模块按说明），GND→GND，SCL→D13 (PB5):D11 (PB3)，CS→D10 (PB2)，DC/RST→GPIO；边界条件：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；易错点：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
8. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；注意：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+** — VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)；边界条件：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；易错点：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；首次接线先只接电源与地，确认无发热再接入信号线。
10. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机大电流；L298N 5V 逻辑兼容 AVR；施工提示：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280（3.3V）** — VCC→3.3V，GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；边界条件：3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108）；易错点：很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| WS2812B 灯带 | VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω） | 5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA | UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认高/低触发） | 5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦） | 强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈 |
| LED/蜂鸣器/继电器 | GPIO→限流电阻/MOSFET/三极管→负载，GND→GND | 5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET | UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管 |
| I2C OLED SSD1306 | VCC→5V（或 3.3V 模块确认），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5) | UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍 | 5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| ST7789/ILI9341 SPI TFT | VCC→3.3V/5V（模块按说明），GND→GND，SCL→D13 (PB5):D11 (PB3)，CS→D10 (PB2)，DC/RST→GPIO | 3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流 | SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM |

## 命令 / 代码片段

```c
/* AVR 工具链/熔丝/ISP 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：WS2812B 灯带；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 AVR 工具链/熔丝/ISP 项目评审时，可按「WS2812B 灯带」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
- 边界条件：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「WS2812B 灯带」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「WS2812B 灯带」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-avr-toolchain-wiring-001](./r01-avr-toolchain-wiring-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器/按键（Arduino UNO / Na](./r01-avr-toolchain-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega32U4 API 对照速查表：低功耗进入与唤醒 API（Arduino Leonar](./r02-atmega32u4-api-001.md)
