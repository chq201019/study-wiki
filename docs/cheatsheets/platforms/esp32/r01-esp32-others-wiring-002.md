---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP32-C5）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带；适用 ESP32-C5 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP32-C5）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C5）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WS2812B RGB 灯带**：推荐接线 VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；施工提示：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
2. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
3. **NRF24L01+ 2.4GHz 模块** — VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7；边界条件：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；易错点：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SG90/MG996R 舵机**：推荐接线电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电气要求：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；施工提示：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护。
5. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
6. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。
7. **BME280/BMP280 温湿度气压**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电气要求：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；施工提示：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平。
8. **HX711 称重模块** 接线：VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电平/上拉/供电约束：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；注意：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **ST7789 1.3/1.54寸 SPI TFT** — VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；边界条件：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；易错点：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M/GPS 模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电气要求：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；施工提示：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
11. **IR 接收头 TSOP38238** 接线：VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电平/上拉/供电约束：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；注意：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **ILI9341 2.4/2.8寸 SPI TFT** — VCC→3V3，GND→GND，SCK→GPIO2，MOSI→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；边界条件：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；易错点：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| NRF24L01+ 2.4GHz 模块 | VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7 | 3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容 | 通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大 |
| SG90/MG996R 舵机 | 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM | 堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电 | 控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |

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
// 备注：WS2812B RGB 灯带
```

## 使用与核验建议

把本表当作 ESP32-C2/C5/C61/H2/P4 的「WS2812B RGB 灯带」检查单：硬件上先查 ESP32-C5 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
- 边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「WS2812B RGB 灯带」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「WS2812B RGB 灯带」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-others-wiring-009](./r01-esp32-others-wiring-009.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：INA219 电流/电压监测（ESP](./r01-esp32-others-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ES](./r01-esp32-others-wiring-003.md)
