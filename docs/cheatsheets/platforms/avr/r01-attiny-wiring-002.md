---
title: "ATtiny 模块接线速查表：LED/蜂鸣器/继电器（ATtiny84）"
description: "ATtiny 模块接线速查表：LED/蜂鸣器/继电器；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATtiny 模块接线速查表：LED/蜂鸣器/继电器（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **LED/蜂鸣器/继电器**：推荐接线 GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；电气要求：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；施工提示：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管。
2. **HX711 称重** 接线：VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：5V 模块逻辑兼容 AVR；AVDD 滤波；注意：定时器控制 SCK；校准去皮；与电机隔离；上电前用万用表核对 VCC-GND 不短路。
3. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1，DIO0/RESET→GPIO；边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；易错点：发射电流大加电容；频段法规；SPI 电平必须转换；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电气要求：堵转电流大独立供电；5V 信号兼容 AVR；施工提示：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位。
5. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电平/上拉/供电约束：5V 上拉；机械抖动 RC 消抖；注意：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；上电前用万用表核对 VCC-GND 不短路。
6. **L298N/TB6612 电机驱动** — 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机大电流；L298N 5V 逻辑兼容 AVR；易错点：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20**：推荐接线 VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；施工提示：寄生供电需强上拉；多传感器地址；长线降速/屏蔽。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；电平/上拉/供电约束：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；注意：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M** — VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；易错点：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **INA219 / ADS1115（3.3V 模块）**：推荐接线 VCC→3.3V/5V（按模块），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK)；电气要求：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；施工提示：先确认模块是否 5V 容忍；地址配置；输入量程。
11. **DHT22/DHT11** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电平/上拉/供电约束：5V 供电输出 5V 与 AVR 兼容；注意：读间隔；库兼容；长线干扰；上电前用万用表核对 VCC-GND 不短路。
12. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；边界条件：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；易错点：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| LED/蜂鸣器/继电器 | GPIO→限流电阻/MOSFET/三极管→负载，GND→GND | 5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET | UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管 |
| HX711 称重 | VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO | 5V 模块逻辑兼容 AVR；AVDD 滤波 | 定时器控制 SCK；校准去皮；与电机隔离 |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等） | 堵转电流大独立供电；5V 信号兼容 AVR | Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机大电流；L298N 5V 逻辑兼容 AVR | PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护 |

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
    // 备注：LED/蜂鸣器/继电器；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 ATtiny 的「LED/蜂鸣器/继电器」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATtiny84 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管。
- 边界条件：5V 模块逻辑兼容 AVR；AVDD 滤波。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「LED/蜂鸣器/继电器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「LED/蜂鸣器/继电器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-attiny-wiring-004](./r01-attiny-wiring-004.md)

---

**上一篇**：[ATtiny 模块接线速查表：I2C OLED SSD1306（ATtiny85](./r01-attiny-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 模块接线速查表：MAX485 RS485（ATtiny2313](./r01-attiny-wiring-003.md)
