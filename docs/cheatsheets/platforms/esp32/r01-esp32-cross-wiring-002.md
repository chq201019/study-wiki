---
title: "ESP32 家族跨型号模块接线速查表：GPS NEO-6M/GPS 模块（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号模块接线速查表：GPS NEO-6M/GPS 模块；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号模块接线速查表：GPS NEO-6M/GPS 模块（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M/GPS 模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电气要求：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；施工提示：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
2. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SGP30/TVOC 气体传感器**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；电气要求：3.3V；I2C 上拉 4.7kΩ；地址 0x58；施工提示：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体。
5. **MAX485 RS485 模块** 接线：VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电平/上拉/供电约束：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；注意：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；上电前用万用表核对 VCC-GND 不短路。
6. **HX711 称重模块** — VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；边界条件：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；易错点：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
8. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B RGB 灯带** — VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；易错点：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+ 2.4GHz 模块**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13；电气要求：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；施工提示：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大。
11. **DS18B20 温度传感器** 接线：VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电平/上拉/供电约束：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；注意：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；上电前用万用表核对 VCC-GND 不短路。
12. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3）；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| BME280/BMP280 温湿度气压 | VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3） | 3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同 | 5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO8（S3）/ GPIO4（C3），SCL→GPIO9（S3）/ GPIO5（C3） | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| HX711 称重模块 | VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出 | 电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V | 读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽 |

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
// 备注：GPS NEO-6M/GPS 模块
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32 家族跨型号「GPS NEO-6M/GPS 模块」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
- 边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M/GPS 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M/GPS 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-cross-wiring-003](./r01-esp32-cross-wiring-003.md)

---

**上一篇**：[ESP32 家族跨型号模块接线速查表：DS18B20 温度传感器（ESP32 classic](./r01-esp32-cross-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号模块接线速查表：DHT22 温湿度（ESP32 classic / S2](./r01-esp32-cross-wiring-003.md)
