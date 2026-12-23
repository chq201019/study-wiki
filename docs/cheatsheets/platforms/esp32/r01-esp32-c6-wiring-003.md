---
title: "ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 模块接线速查表：MAX485 RS485 模块；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
2. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
3. **SX1278 LoRa 模块（SPI）** — VCC→3V3，GND→GND，NSS→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20，DIO0→GPIO，RESET→GPIO；边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；易错点：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N / TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电气要求：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；施工提示：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量。
5. **GPS NEO-6M/GPS 模块** 接线：VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；注意：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
8. **SG90/MG996R 舵机** 接线：电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电平/上拉/供电约束：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；注意：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ILI9341 2.4/2.8寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→GPIO18，MOSI→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，LED→3V3/限流；电气要求：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；施工提示：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C。
11. **microSD 卡模块（SPI）** 接线：VCC→3V3，GND→GND，CS→GPIO21，MOSI→GPIO19，MISO→GPIO20，SCK→GPIO18；电平/上拉/供电约束：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；注意：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器 EC11** — A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；边界条件：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；易错点：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |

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
// 备注：MAX485 RS485 模块
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C6「MAX485 RS485 模块」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C6-DevKitM-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
- 边界条件：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-c6-wiring-005](./r01-esp32-c6-wiring-005.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：SG90/MG996R 舵机（ESP32-C6-DevKitC](./r01-esp32-c6-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-C6](./r01-esp32-c6-wiring-004.md)
