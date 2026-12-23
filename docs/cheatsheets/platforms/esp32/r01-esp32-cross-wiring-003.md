---
title: "ESP32 家族跨型号模块接线速查表：DHT22 温湿度（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号模块接线速查表：DHT22 温湿度；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32 家族跨型号模块接线速查表：DHT22 温湿度（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22 温湿度**：推荐接线 VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电气要求：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；施工提示：时序严格，读间隔 ≥2s；中断关太久会读失败。
2. **WS2812B RGB 灯带** 接线：VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；注意：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动；上电前用万用表核对 VCC-GND 不短路。
3. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
5. **I2C OLED SSD1306 0.96寸** 接线：VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；电平/上拉/供电约束：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；注意：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；上电前用万用表核对 VCC-GND 不短路。
6. **有源/无源蜂鸣器** — VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；边界条件：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；易错点：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；首次接线先只接电源与地，确认无发热再接入信号线。
7. **GPS NEO-6M/GPS 模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电气要求：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；施工提示：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
8. **HC-SR04 超声波测距** 接线：VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电平/上拉/供电约束：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；注意：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；边界条件：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；易错点：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ADS1115 16-bit ADC**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；A0–A3 输入；电气要求：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；施工提示：高阻信号加缓冲；单端/差分接法；参考电压与量程换算。
11. **MAX485 RS485 模块** 接线：VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电平/上拉/供电约束：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；注意：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；上电前用万用表核对 VCC-GND 不短路。
12. **ILI9341 2.4/2.8寸 SPI TFT** — VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；边界条件：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；易错点：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3） | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：DHT22 温湿度
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 家族跨型号的「DHT22 温湿度」往往牵涉时钟、复用与电平三处约束，ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：时序严格，读间隔 ≥2s；中断关太久会读失败。
- 边界条件：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「DHT22 温湿度」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22 温湿度」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-cross-wiring-002](./r01-esp32-cross-wiring-002.md)

---

**上一篇**：[ESP32 家族跨型号模块接线速查表：GPS NEO-6M/GPS 模块（ESP32 clas](./r01-esp32-cross-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：Bluetooth LE / 蓝](./r01-esp32-others-api-001.md)
