---
title: "ESP32-S3 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S3-DevKitM-1）"
description: "ESP32-S3 模块接线速查表：GPS NEO-6M/GPS 模块；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S3-DevKitM-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M/GPS 模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电气要求：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；施工提示：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
2. **继电器模块（1/2/4 路）** 接线：VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电平/上拉/供电约束：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；注意：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N / TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电气要求：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；施工提示：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量。
5. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
6. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SGP30/TVOC 气体传感器**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；电气要求：3.3V；I2C 上拉 4.7kΩ；地址 0x58；施工提示：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体。
8. **BME280/BMP280 温湿度气压** 接线：VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；注意：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；上电前用万用表核对 VCC-GND 不短路。
9. **SX1278 LoRa 模块（SPI）** — VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13，DIO0→GPIO，RESET→GPIO；边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；易错点：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；首次接线先只接电源与地，确认无发热再接入信号线。
10. **旋转编码器 EC11**：推荐接线 A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电气要求：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；施工提示：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖。
11. **有源/无源蜂鸣器** 接线：VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电平/上拉/供电约束：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；注意：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；上电前用万用表核对 VCC-GND 不短路。
12. **SN65HVD230 CAN 收发器** — VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；边界条件：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |

## 命令 / 代码片段

```c
// ESP32-S3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GPS NEO-6M/GPS 模块
```

## 使用与核验建议

本页聚焦 ESP32-S3 的「GPS NEO-6M/GPS 模块」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3-DevKitM-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
- 边界条件：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M/GPS 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M/GPS 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-s3-wiring-006](./r01-esp32-s3-wiring-006.md)

---

**上一篇**：[ESP32-S3 模块接线速查表：MAX485 RS485 模块（ESP32-S3-DevKit](./r01-esp32-s3-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 模块接线速查表：SGP30/TVOC 气体传感器（ESP32-S3-Zero](./r01-esp32-s3-wiring-004.md)
