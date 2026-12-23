---
title: "ESP32-S2 模块接线速查表：WS2812B RGB 灯带（ESP32-S2-MINI-1）"
description: "ESP32-S2 模块接线速查表：WS2812B RGB 灯带；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：WS2812B RGB 灯带（ESP32-S2-MINI-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WS2812B RGB 灯带**：推荐接线 VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；施工提示：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
2. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
3. **NRF24L01+ 2.4GHz 模块** — VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13；边界条件：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；易错点：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
5. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
8. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电平/上拉/供电约束：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；注意：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块（1/2/4 路）** — VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；边界条件：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；易错点：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；首次接线先只接电源与地，确认无发热再接入信号线。
10. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
11. **MAX485 RS485 模块** 接线：VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电平/上拉/供电约束：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；注意：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| NRF24L01+ 2.4GHz 模块 | VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13 | 3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容 | 通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |

## 命令 / 代码片段

```c
// ESP32-S2 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：WS2812B RGB 灯带
```

## 使用与核验建议

本页聚焦 ESP32-S2 的「WS2812B RGB 灯带」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S2-MINI-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
- 边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「WS2812B RGB 灯带」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「WS2812B RGB 灯带」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-s2-wiring-002](./r01-esp32-s2-wiring-002.md)

---

**上一篇**：[ESP32-S2 模块接线速查表：INA219 电流/电压监测（ESP32-S2-DevKitM](./r01-esp32-s2-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S2-WROO](./r01-esp32-s2-wiring-005.md)
