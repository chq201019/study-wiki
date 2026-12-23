---
title: "ESP32-C6 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-C6-MINI-1）"
description: "ESP32-C6 模块接线速查表：I2C OLED SSD1306 0.96寸；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C OLED SSD1306 0.96寸**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电气要求：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；施工提示：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址。
2. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SGP30/TVOC 气体传感器**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电气要求：3.3V；I2C 上拉 4.7kΩ；地址 0x58；施工提示：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体。
5. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电平/上拉/供电约束：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；注意：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；上电前用万用表核对 VCC-GND 不短路。
6. **DHT22 温湿度** — VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；边界条件：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；易错点：时序严格，读间隔 ≥2s；中断关太久会读失败；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ADS1115 16-bit ADC**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；A0–A3 输入；电气要求：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；施工提示：高阻信号加缓冲；单端/差分接法；参考电压与量程换算。
8. **BME280/BMP280 温湿度气压** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；注意：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
11. **SG90/MG996R 舵机** 接线：电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电平/上拉/供电约束：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；注意：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；上电前用万用表核对 VCC-GND 不短路。
12. **NRF24L01+ 2.4GHz 模块** — VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20；边界条件：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；易错点：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |

## 命令 / 代码片段

```c
// ESP32-C6 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：I2C OLED SSD1306 0.96寸
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C6 的「I2C OLED SSD1306 0.96寸」往往牵涉时钟、复用与电平三处约束，ESP32-C6-MINI-1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址。
- 边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「I2C OLED SSD1306 0.96寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C OLED SSD1306 0.96寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- ESP32-C6 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-c6-wiring-007](./r01-esp32-c6-wiring-007.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-DevKit](./r01-esp32-c6-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：ADS1115 16-bit ADC（ESP32-C6-WRO](./r01-esp32-c6-wiring-005.md)
