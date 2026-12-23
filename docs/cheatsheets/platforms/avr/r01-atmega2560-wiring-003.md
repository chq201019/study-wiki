---
title: "ATmega2560 模块接线速查表：microSD（SPI）（Arduino Mega 2560 PRO）"
description: "ATmega2560 模块接线速查表：microSD（SPI）；适用 Arduino Mega 2560 PRO 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 PRO / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0"
sources:
  - "Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC"
  - "Arduino Mega 2560 Rev3 Schematic & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega2560 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega2560 模块接线速查表：microSD（SPI）（Arduino Mega 2560 PRO）

> **适用型号/版本**：ATmega2560（代表型号：Arduino Mega 2560 PRO）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino Mega 2560 PRO（ATmega2560）
- 芯片/内核：AVR 8-bit RISC，16 MHz
- 存储/SDK 版本：256 KB Flash，8 KB SRAM，4 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0
- 文档版本：Microchip ATmega2560 Datasheet DS40002211A (2020), I/O Ports / Timers / USART / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD（SPI）**：推荐接线 VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D53 (SS)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，SCK→D52 (SCK)；电气要求：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；施工提示：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速。
2. **HX711 称重** 接线：VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：5V 模块逻辑兼容 AVR；AVDD 滤波；注意：定时器控制 SCK；校准去皮；与电机隔离；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；边界条件：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；易错点：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
5. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电平/上拉/供电约束：5V 上拉；机械抖动 RC 消抖；注意：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；上电前用万用表核对 VCC-GND 不短路。
6. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；边界条件：堵转电流大独立供电；5V 信号兼容 AVR；易错点：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；施工提示：pulseIn 阻塞；超时处理；测量间隔 ≥60ms。
8. **I2C OLED SSD1306** 接线：VCC→5V（或 3.3V 模块确认），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL)；电平/上拉/供电约束：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；注意：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
9. **DS18B20** — VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；易错点：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+**：推荐接线 VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D53 (SS)，SCK→D52 (SCK)，MOSI→D51 (MOSI)，MISO→D50 (MISO)；电气要求：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；施工提示：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET。
11. **SX1278 LoRa** 接线：VCC→3.3V，GND→GND，NSS→D53 (SS)，SCK→D52 (SCK)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；注意：发射电流大加电容；频段法规；SPI 电平必须转换；上电前用万用表核对 VCC-GND 不短路。
12. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；边界条件：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；易错点：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D53 (SS)，MOSI→D51 (MOSI)，MISO→D50 (MISO)，SCK→D52 (SCK) | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |
| HX711 称重 | VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO | 5V 模块逻辑兼容 AVR；AVDD 滤波 | 定时器控制 SCK；校准去皮；与电机隔离 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认高/低触发） | 5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦） | 强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈 |
| MPU6050（3.3V 模块） | VCC→3.3V（或模块 5V 输入），GND→GND，SDA→D20 (SDA)，SCL→D21 (SCL) | 5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V | 先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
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
    // 备注：microSD（SPI）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATmega2560 的「microSD（SPI）」往往牵涉时钟、复用与电平三处约束，Arduino Mega 2560 PRO 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速。
- 边界条件：5V 模块逻辑兼容 AVR；AVDD 滤波。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega2560 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「microSD（SPI）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「microSD（SPI）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-atmega2560-wiring-002](./r01-atmega2560-wiring-002.md)

---

**上一篇**：[ATmega2560 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATm](./r01-atmega2560-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega2560 模块接线速查表：旋转编码器/按键（ATmega2560 (Arduino](./r01-atmega2560-wiring-004.md)
