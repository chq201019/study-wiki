---
title: "ATtiny 模块接线速查表：NRF24L01+（ATtiny13A）"
description: "ATtiny 模块接线速查表：NRF24L01+；适用 ATtiny13A 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny13A / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATtiny 模块接线速查表：NRF24L01+（ATtiny13A）

> **适用型号/版本**：ATtiny（代表型号：ATtiny13A）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny13A（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NRF24L01+**：推荐接线 VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1；电气要求：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；施工提示：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET。
2. **INA219 / ADS1115（3.3V 模块）** 接线：VCC→3.3V/5V（按模块），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK)；电平/上拉/供电约束：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；注意：先确认模块是否 5V 容忍；地址配置；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **ESP8266 ESP-01（AT）** — VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；边界条件：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；易错点：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机大电流；L298N 5V 逻辑兼容 AVR；施工提示：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护。
5. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（确认高/低触发）；电平/上拉/供电约束：5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦）；注意：强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈；上电前用万用表核对 VCC-GND 不短路。
6. **microSD（SPI）** — VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→PB4（按型号），MOSI→PB0，MISO→PB1，SCK→PB2；边界条件：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；易错点：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：5V 逻辑与 MAX485 直接兼容；差分 A/B 双绞线；施工提示：DE/RE 切换；120Ω 终端；长线浪涌保护/共地。
8. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电平/上拉/供电约束：堵转电流大独立供电；5V 信号兼容 AVR；注意：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；易错点：pulseIn 阻塞；超时处理；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3.3V/5V（模块按说明），GND→GND，SCL→PB2:PB0，CS→PB4（按型号），DC/RST→GPIO；电气要求：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；施工提示：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1，DIO0/RESET→GPIO；边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；易错点：发射电流大加电容；频段法规；SPI 电平必须转换；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| NRF24L01+ | VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PB4（按型号），SCK→PB2，MOSI→PB0，MISO→PB1 | 3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板） | 5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→PB0 (SDA/MOSI)，SCL→PB2 (SCL/SCK) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V | 3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大 | 供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机大电流；L298N 5V 逻辑兼容 AVR | PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认高/低触发） | 5V 继电器模块可直接由 AVR 逻辑驱动（模块带三极管/光耦） | 强电隔离；感性负载吸收；不要用 GPIO 直接驱动裸继电器线圈 |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→PB4（按型号），MOSI→PB0，MISO→PB1，SCK→PB2 | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |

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
    // 备注：NRF24L01+；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ATtiny「NRF24L01+」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATtiny13A 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET。
- 边界条件：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「NRF24L01+」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NRF24L01+」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-attiny-wiring-001](./r01-attiny-wiring-001.md)

---

**上一篇**：[ATtiny 模块接线速查表：SX1278 LoRa（ATtiny1614 (tinyAVR 1](./r01-attiny-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR API 对照速查表：延时/毫秒计时（ATmega16/32）](./r01-avr-other-api-001.md)
