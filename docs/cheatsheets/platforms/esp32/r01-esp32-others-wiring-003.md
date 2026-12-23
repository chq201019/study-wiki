---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-C61）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块；适用 ESP32-C61 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-C61）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C61）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C61（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
2. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
5. **HX711 称重模块** 接线：VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电平/上拉/供电约束：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；注意：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
8. **ADS1115 16-bit ADC** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；A0–A3 输入；电平/上拉/供电约束：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；注意：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
10. **WS2812B RGB 灯带**：推荐接线 VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；施工提示：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
11. **NRF24L01+ 2.4GHz 模块** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7；电平/上拉/供电约束：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；注意：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；上电前用万用表核对 VCC-GND 不短路。
12. **IR 接收头 TSOP38238** — VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；边界条件：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；易错点：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| HX711 称重模块 | VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出 | 电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V | 读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：MAX485 RS485 模块
```

## 使用与核验建议

在 ESP32-C61 上落实「MAX485 RS485 模块」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
- 边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-others-wiring-011](./r01-esp32-others-wiring-011.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP](./r01-esp32-others-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器](./r01-esp32-others-wiring-004.md)
