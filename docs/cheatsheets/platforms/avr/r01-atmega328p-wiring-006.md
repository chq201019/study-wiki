---
title: "ATmega328P 模块接线速查表：L298N/TB6612 电机驱动（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 模块接线速查表：L298N/TB6612 电机驱动；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ATmega328P 模块接线速查表：L298N/TB6612 电机驱动（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机大电流；L298N 5V 逻辑兼容 AVR；施工提示：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护。
2. **GPS NEO-6M** 接线：VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认；注意：SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位；上电前用万用表核对 VCC-GND 不短路。
3. **microSD（SPI）** — VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D10 (PB2)，MOSI→D11 (PB3)，MISO→D12 (PB4)，SCK→D13 (PB5)；边界条件：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；易错点：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115（3.3V 模块）**：推荐接线 VCC→3.3V/5V（按模块），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电气要求：3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换；施工提示：先确认模块是否 5V 容忍；地址配置；输入量程。
5. **BME280/BMP280（3.3V）** 接线：VCC→3.3V，GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电平/上拉/供电约束：3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108）；注意：很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压；上电前用万用表核对 VCC-GND 不短路。
6. **SX1278 LoRa** — VCC→3.3V，GND→GND，NSS→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)，DIO0/RESET→GPIO；边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；易错点：发射电流大加电容；频段法规；SPI 电平必须转换；首次接线先只接电源与地，确认无发热再接入信号线。
7. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电气要求：5V 上拉；机械抖动 RC 消抖；施工提示：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
8. **ESP8266 ESP-01（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；注意：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；上电前用万用表核对 VCC-GND 不短路。
9. **MAX485 RS485** — VCC→5V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：5V 逻辑与 MAX485 直接兼容；差分 A/B 双绞线；易错点：DE/RE 切换；120Ω 终端；长线浪涌保护/共地；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→GPIO；电气要求：5V 供电与 5V 逻辑兼容 AVR/UNO；ECHO 直接接 5V UNO IO 可；施工提示：pulseIn 阻塞；超时处理；测量间隔 ≥60ms。
11. **DS18B20** 接线：VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；注意：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；边界条件：堵转电流大独立供电；5V 信号兼容 AVR；易错点：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| L298N/TB6612 电机驱动 | 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机大电流；L298N 5V 逻辑兼容 AVR | PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护 |
| GPS NEO-6M | VCC→5V（模块带 LDO），GND→GND，TX→RX，RX→TX，PPS→GPIO | 模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认 | SoftwareSerial 占中断/波特率有限；UART 硬件更稳；室内无定位 |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D10 (PB2)，MOSI→D11 (PB3)，MISO→D12 (PB4)，SCK→D13 (PB5) | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |
| INA219 / ADS1115（3.3V 模块） | VCC→3.3V/5V（按模块），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5) | 3.3V 逻辑模块接 5V I2C 需电平转换；部分模块带电平转换 | 先确认模块是否 5V 容忍；地址配置；输入量程 |
| BME280/BMP280（3.3V） | VCC→3.3V，GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5) | 3.3V 传感器 I2C 电平 3.3V；UNO 5V 主控需双向电平转换（BSS138/TXS0108） | 很多模块板载 LDO（VCC 5V 可）但逻辑电平仍 3.3V；先测 SDA 上拉电压 |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |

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
    // 备注：L298N/TB6612 电机驱动；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 ATmega328P-AU (Arduino Nano) 上落实「L298N/TB6612 电机驱动」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护。
- 边界条件：模块 TX/RX 多为 3.3V TTL，接 5V AVR 通常可识别（VIH 3.0V 边缘），建议分压/电平转换确认。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「L298N/TB6612 电机驱动」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「L298N/TB6612 电机驱动」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-atmega328p-wiring-008](./r01-atmega328p-wiring-008.md)

---

**上一篇**：[ATmega328P 模块接线速查表：I2C OLED SSD1306（ATmega328P-P](./r01-atmega328p-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 模块接线速查表：BME280/BMP280（3.3V）（Pro Mini](./r01-atmega328p-wiring-007.md)
