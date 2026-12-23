---
title: "ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-WROOM-1）"
description: "ESP32-C6 模块接线速查表：MAX485 RS485 模块；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
2. **microSD 卡模块（SPI）** 接线：VCC→3V3，GND→GND，CS→GPIO21，MOSI→GPIO19，MISO→GPIO20，SCK→GPIO18；电平/上拉/供电约束：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；注意：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；上电前用万用表核对 VCC-GND 不短路。
3. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DHT22 温湿度**：推荐接线 VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电气要求：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；施工提示：时序严格，读间隔 ≥2s；中断关太久会读失败。
5. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
6. **SGP30/TVOC 气体传感器** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58；易错点：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
8. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电平/上拉/供电约束：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；注意：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；上电前用万用表核对 VCC-GND 不短路。
9. **IR 接收头 TSOP38238** — VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；边界条件：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；易错点：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+ 2.4GHz 模块**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20；电气要求：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；施工提示：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大。
11. **继电器模块（1/2/4 路）** 接线：VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电平/上拉/供电约束：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；注意：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；上电前用万用表核对 VCC-GND 不短路。
12. **GPS NEO-6M/GPS 模块** — VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；边界条件：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO21，MOSI→GPIO19，MISO→GPIO20，SCK→GPIO18 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |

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

用于 ESP32-C6 项目评审时，可按「MAX485 RS485 模块」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-C6-WROOM-1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
- 边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：模块接线 / r01-esp32-c6-wiring-009](./r01-esp32-c6-wiring-009.md)

---

**上一篇**：[ESP32-C6 工具链命令速查表：仅烧录 app（ESP32-C6-DevKitC-1 · R](./r01-esp32-c6-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：SG90/MG996R 舵机（ESP32-C6-DevKitC](./r01-esp32-c6-wiring-002.md)
