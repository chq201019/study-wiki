---
title: "其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega1284P）"
description: "其他 AVR 模块接线速查表：MPU6050（3.3V 模块）；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 其他 AVR 模块接线速查表：MPU6050（3.3V 模块）（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
2. **SX1278 LoRa** 接线：VCC→3.3V，GND→GND，NSS→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；注意：发射电流大加电容；频段法规；SPI 电平必须转换；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；边界条件：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；易错点：pulseIn 阻塞；超时处理；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115（3.3V 模块）**：推荐接线 VCC→3.3V/5V（按模块），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL)；电气要求：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；施工提示：先确认模块是否 5V 容忍；地址配置；输入量程。
5. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电平/上拉/供电约束：5V 上拉；机械抖动 RC 消抖；注意：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)；边界条件：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；易错点：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3.3V/5V（模块按说明），GND→GND，SCL→PE3 (SPI0_SCK):PE0 (SPI0_MOSI)，CS→PE4 (SPI0_SS)，DC/RST→GPIO；电气要求：3.3V 逻辑屏，5V Arduino 需电平转换/分压（或选 5V 兼容模块）；背光限流；施工提示：SPI 时钟/模式；Arduino 库（Adafruit_GFX/TFT_eSPI）；屏幕刷新占 RAM。
8. **DHT22/DHT11** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电平/上拉/供电约束：5V 供电输出 5V 与 AVR 兼容；注意：读间隔；库兼容；长线干扰；上电前用万用表核对 VCC-GND 不短路。
9. **L298N/TB6612 电机驱动** — 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机大电流；L298N 5V 逻辑兼容 AVR；易错点：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M**：推荐接线 VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；施工提示：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位。
11. **microSD（SPI）** 接线：VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→PE4 (SPI0_SS)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)，SCK→PE3 (SPI0_SCK)；电平/上拉/供电约束：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；注意：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重** — VCC→5V（或 3.3V），GND→GND，DT→GPIO，SCK→GPIO；边界条件：5V 模块逻辑兼容 AVR；AVDD 滤波；易错点：定时器控制 SCK；校准去皮；与电机隔离；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050（3.3V 模块） | VCC→3.3V（或模块 5V 输入），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL) | 5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V | 先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子 |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO)，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO | 5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可 | pulseIn 阻塞；超时处理；测量间隔 ≥60ms |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→PA2 (TWI0_SDA)，SCL→PA3 (TWI0_SCL) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| NRF24L01+ | VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→PE4 (SPI0_SS)，SCK→PE3 (SPI0_SCK)，MOSI→PE0 (SPI0_MOSI)，MISO→PE1 (SPI0_MISO) | 3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板） | 5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET |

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
    // 备注：MPU6050（3.3V 模块）；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 ATmega1284P 上落实「MPU6050（3.3V 模块）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
- 边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050（3.3V 模块）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050（3.3V 模块）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-avr-other-wiring-006](./r01-avr-other-wiring-006.md)

---

**上一篇**：[其他 AVR 模块接线速查表：SG90/MG996R 舵机（ATmega16/32 ·](./r01-avr-other-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 模块接线速查表：INA219 / ADS1115（3.3V 模块）（ATmega4](./r01-avr-other-wiring-003.md)
