---
title: "ESP32-C6 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-C6-MINI-1）"
description: "ESP32-C6 模块接线速查表：BME280/BMP280 温湿度气压；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C6 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280 温湿度气压**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电气要求：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；施工提示：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平。
2. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
3. **ST7789 1.3/1.54寸 SPI TFT** — VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；边界条件：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；易错点：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
5. **WS2812B RGB 灯带** 接线：VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；注意：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
8. **NRF24L01+ 2.4GHz 模块** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20；电平/上拉/供电约束：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；注意：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
11. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
12. **有源/无源蜂鸣器** — VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；边界条件：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；易错点：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 温湿度气压 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7 | 3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同 | 5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |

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
// 备注：BME280/BMP280 温湿度气压
```

## 使用与核验建议

本页聚焦 ESP32-C6 的「BME280/BMP280 温湿度气压」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C6-MINI-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平。
- 边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280 温湿度气压」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280 温湿度气压」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-c6-wiring-006](./r01-esp32-c6-wiring-006.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：MPU6050 六轴 IMU（ESP32-C6-DevKitM](./r01-esp32-c6-wiring-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：INA219 电流/电压监测（ESP32-C6-WROOM-1](./r01-esp32-c6-wiring-009.md)
