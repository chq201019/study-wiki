---
title: "ATtiny 模块接线速查表：SX1278 LoRa（ATtiny1614 (tinyAVR 1-series)）"
description: "ATtiny 模块接线速查表：SX1278 LoRa；适用 ATtiny1614 (tinyAVR 1-series) 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1614 (tinyAVR 1-series) / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATtiny 模块接线速查表：SX1278 LoRa（ATtiny1614 (tinyAVR 1-series)）

> **适用型号/版本**：ATtiny（代表型号：ATtiny1614 (tinyAVR 1-series)）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1614 (tinyAVR 1-series)（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SX1278 LoRa**：推荐接线 VCC→3.3V，GND→GND，NSS→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1，DIO0/RESET→GPIO；电气要求：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；施工提示：发射电流大加电容；频段法规；SPI 电平必须转换。
2. **INA219 / ADS1115（3.3V 模块）** 接线：VCC→3.3V/5V（按模块），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK)；电平/上拉/供电约束：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；注意：先确认模块是否 5V 容忍；地址配置；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **I2C OLED SSD1306** — VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK)；边界条件：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；易错点：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；施工提示：pulseIn 阻塞；超时处理；测量间隔 ≥60ms。
5. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电平/上拉/供电约束：堵转电流大独立供电；5V 信号兼容 AVR；注意：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20** — VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；易错点：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **LED/蜂鸣器/继电器**：推荐接线 GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；电气要求：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；施工提示：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管。
8. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电平/上拉/供电约束：5V 上拉；机械抖动 RC 消抖；注意：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M** — VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；易错点：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **WS2812B 灯带**：推荐接线 VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；电气要求：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；施工提示：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断。
11. **NRF24L01+** 接线：VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；注意：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；上电前用万用表核对 VCC-GND 不短路。
12. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；边界条件：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；易错点：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| I2C OLED SSD1306 | VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK) | UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍 | 5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可 | pulseIn 阻塞；超时处理；测量间隔 ≥60ms |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等） | 堵转电流大独立供电；5V 信号兼容 AVR | Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位 |
| DS18B20 | VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V 供电与 AVR 兼容；1-Wire 上拉到 5V | 寄生供电需强上拉；多传感器地址；长线降速/屏蔽 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：SX1278 LoRa；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATtiny 的「SX1278 LoRa」问题时，先对照本表确认 ATtiny1614 (tinyAVR 1-series) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：发射电流大加电容；频段法规；SPI 电平必须转换。
- 边界条件：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「SX1278 LoRa」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SX1278 LoRa」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-attiny-wiring-003](./r01-attiny-wiring-003.md)

---

**上一篇**：[ATtiny 模块接线速查表：MAX485 RS485（ATtiny2313](./r01-attiny-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 模块接线速查表：NRF24L01+（ATtiny13A）](./r01-attiny-wiring-005.md)
