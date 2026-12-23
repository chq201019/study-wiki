---
title: "ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 模块接线速查表：microSD 卡模块（SPI）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
2. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DS18B20 温度传感器**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电气要求：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；施工提示：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描。
5. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
6. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
7. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
8. **SG90/MG996R 舵机** 接线：电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电平/上拉/供电约束：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；注意：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；上电前用万用表核对 VCC-GND 不短路。
9. **有源/无源蜂鸣器** — VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；边界条件：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；易错点：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
11. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| BME280/BMP280 温湿度气压 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同 | 5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平 |
| DS18B20 温度传感器 | VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3 | 3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ | 长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |

## 命令 / 代码片段

```c
// ESP32-C3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：microSD 卡模块（SPI）
```

## 使用与核验建议

在 ESP32-C3-DevKitM-1 上落实「microSD 卡模块（SPI）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
- 边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「microSD 卡模块（SPI）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「microSD 卡模块（SPI）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-c3-wiring-006](./r01-esp32-c3-wiring-006.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-WROOM](./r01-esp32-c3-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：HC-SR501 PIR 人体红外（ESP32-C3-Supe](./r01-esp32-c3-wiring-003.md)
