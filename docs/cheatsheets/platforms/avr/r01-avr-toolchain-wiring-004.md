---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器/按键（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器/按键；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 硬件设计指南与模块数据手册（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：旋转编码器/按键（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：模块接线（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND；电气要求：5V 上拉；机械抖动 RC 消抖；施工提示：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
2. **SX1278 LoRa** 接线：VCC→3.3V，GND→GND，NSS→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V；注意：发射电流大加电容；频段法规；SPI 电平必须转换；上电前用万用表核对 VCC-GND 不短路。
3. **ESP8266 ESP-01（AT）** — VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V；边界条件：3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大；易错点：供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板；首次接线先只接电源与地，确认无发热再接入信号线。
4. **NRF24L01+**：推荐接线 VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)；电气要求：3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板）；施工提示：5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET。
5. **microSD（SPI）** 接线：VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D10 (PB2)，MOSI→D11 (PB3)，MISO→D12 (PB4)，SCK→D13 (PB5)；电平/上拉/供电约束：3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大；注意：直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20** — VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：5V 供电与 AVR 兼容；1-Wire 上拉到 5V；易错点：寄生供电需强上拉；多传感器地址；长线降速/屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线（共地），信号→GPIO PWM（D9/D10 等）；电气要求：堵转电流大独立供电；5V 信号兼容 AVR；施工提示：Timer1/Timer2 PWM 50Hz；Servo 库占定时器；电源跌落复位。
8. **DHT22/DHT11** 接线：VCC→5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电平/上拉/供电约束：5V 供电输出 5V 与 AVR 兼容；注意：读间隔；库兼容；长线干扰；上电前用万用表核对 VCC-GND 不短路。
9. **L298N/TB6612 电机驱动** — 逻辑 VCC→5V/3.3V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；边界条件：共地；电机大电流；L298N 5V 逻辑兼容 AVR；易错点：PWM 频率与 Timer 冲突（Servo/analogWrite）；电源去耦与保护；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050（3.3V 模块）**：推荐接线 VCC→3.3V（或模块 5V 输入），GND→GND，SDA→A4 (PC4)，SCL→A5 (PC5)；电气要求：5V MCU 接 3.3V 逻辑模块需电平转换；模块若板载 LDO 可 VCC 5V 但上拉可能 3.3V/5V；施工提示：先确认模块原理图；MPU6050 内置稳压多数模块可 5V 供电但 I2C 电平看板子。
11. **LED/蜂鸣器/继电器** 接线：GPIO→限流电阻/MOSFET/三极管→负载，GND→GND；电平/上拉/供电约束：5V AVR GPIO 驱动有限（约 20–40mA 极限），大电流用三极管/MOSFET；注意：UNO D13 LED 占用 SPI SCK；蜂鸣器用三极管；感性负载加续流二极管；上电前用万用表核对 VCC-GND 不短路。
12. **WS2812B 灯带** — VDD→5V 独立电源，GND→GND（共地），DIN→GPIO（经 330Ω）；边界条件：5V 供电与数据兼容 AVR 5V 逻辑；大电流独立供电；每灯 60mA；易错点：UNO RAM 小，灯数多需注意；电源 470uF；FastLED/NeoPixel 时序关中断；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉（内部或外部 10k），公共端→GND | 5V 上拉；机械抖动 RC 消抖 | 中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT |
| SX1278 LoRa | VCC→3.3V，GND→GND，NSS→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4)，DIO0/RESET→GPIO | 3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V | 发射电流大加电容；频段法规；SPI 电平必须转换 |
| ESP8266 ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX 经电平转换，EN→3.3V | 3.3V 供电与逻辑；AVR 5V TX 必须分压到 3.3V；电流峰值大 | 供电不足会重启/乱码；AT 波特率 115200；可用 ESP-01 模块自带电平转换底板 |
| NRF24L01+ | VCC→3.3V（必须 3.3V，不可 5V），GND→GND，CE→GPIO，CSN→D10 (PB2)，SCK→D13 (PB5)，MOSI→D11 (PB3)，MISO→D12 (PB4) | 3.3V 供电与逻辑；AVR 5V SPI 信号需分压到 3.3V（或选带电平转换底板） | 5V 直接接 VCC 烧模块；VCC 加 10uF+100nF；SPI 分压电阻/MOSFET |
| microSD（SPI） | VCC→5V（模块带 LDO）或 3.3V，GND→GND，CS→D10 (PB2)，MOSI→D11 (PB3)，MISO→D12 (PB4)，SCK→D13 (PB5) | 3.3V SD 卡逻辑，5V Arduino 必须用带电平转换/LDO 的模块或分压；SD 电流峰值大 | 直接 5V 供电给裸 SD 卡会损坏；SPI 模式 CD/CS 上拉；长线降速 |
| DS18B20 | VCC→5V（或 3.3V），GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 5V 供电与 AVR 兼容；1-Wire 上拉到 5V | 寄生供电需强上拉；多传感器地址；长线降速/屏蔽 |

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
    // 备注：旋转编码器/按键；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 AVR 工具链/熔丝/ISP 的「旋转编码器/按键」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Arduino UNO / Nano / Mega / Pro Micro 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：中断+消抖；UNO 只有 2 个硬件外部中断（D2/D3），其他用 PCINT。
- 边界条件：3.3V 供电与逻辑；AVR 5V SP/CS 需电平转换到 3.3V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-avr-toolchain-wiring-003](./r01-avr-toolchain-wiring-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：DHT22/DHT11（ATmega328P /](./r01-avr-toolchain-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 模块接线速查表：WS2812B 灯带（ATmega328P / A](./r01-avr-toolchain-wiring-005.md)
