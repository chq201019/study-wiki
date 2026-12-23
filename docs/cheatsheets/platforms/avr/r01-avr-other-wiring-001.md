---
title: "其他 AVR 模块接线速查表：SG90/MG996R 舵机（ATmega16/32）"
description: "其他 AVR 模块接线速查表：SG90/MG996R 舵机；适用 ATmega16/32 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega16/32 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：SG90/MG996R 舵机（ATmega16/32）

> **适用型号/版本**：其他 AVR（代表型号：ATmega16/32）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega16/32（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电气要求：堵转电流大独立供电；5V 信号兼容 AVR；施工提示：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位。
2. **LED/蜂鸣器/继电器** 接线：GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；电平/上拉/供电约束：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；注意：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管；上电前用万用表核对 VCC-GND 不短路。
3. **I2C OLED SSD1306** — VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；边界条件：UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍；易错点：5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；电气要求：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；施工提示：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈。
5. **L298N/TB6612 电机驱动** 接线：逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电平/上拉/供电约束：共地；电机大电流；L298N 5V 逻辑兼容 AVR；注意：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护；上电前用万用表核对 VCC-GND 不短路。
6. **旋转编码器/按键** — A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；边界条件：5V 上拉；机械抖动 RC 消抖；易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；首次接线先只接电源与地，确认无发热再接入信号线。
7. **microSD（SPI）**：推荐接线 VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→PE4 (SPI0_SS)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)，SCK→PE3 (SPI0_SCK)；电气要求：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；施工提示：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速。
8. **NRF24L01+** 接线：VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；注意：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；上电前用万用表核对 VCC-GND 不短路。
9. **DHT22/DHT11** — VCC→5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；边界条件：5V 供电输出 5V 与 AVR 兼容；易错点：读间隔；库兼容；长线干扰；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa**：推荐接线 VCC→3.3V，GND→GND，NSS→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)，DIO0/RESET→GPIO；电气要求：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；施工提示：发射电流大加电容；频段法规；SPI 电平必须转换。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；易错点：pulseIn 阻塞；超时处理；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等） | 堵转电流大独立供电；5V 信号兼容 AVR | Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位 |
| LED/蜂鸣器/继电器 | GPIO→限流电阻/MOSFET/三极管→负载，GND→GND | 5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET | UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管 |
| I2C OLED SSD1306 | VCC→5V（或 3.3V 模块确认），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL) | UNO 5V 逻辑，3.3V OLED 模块多数带稳压但 I2C 上拉可能到 5V；建议电平转换/确认模块是否 5V 容忍 | 5V I2C 上拉到 5V 可能损坏 3.3V 从机；用 I2C 扫描确认地址 0x3C |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认高/低触发） | 5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦） | 强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机大电流；L298N 5V 逻辑兼容 AVR | PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |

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
    // 备注：SG90/MG996R 舵机；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表当作其他 AVR 的「SG90/MG996R 舵机」检查单：硬件上先查 ATmega16/32 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位。
- 边界条件：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-avr-other-wiring-004](./r01-avr-other-wiring-004.md)

---

**上一篇**：[其他 AVR 工具链命令速查表：查看开发板/端口（ATmega32A）](./r01-avr-other-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega1284P · R0](./r01-avr-other-wiring-002.md)
