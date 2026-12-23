---
title: "ESP32-C3 模块接线速查表：继电器模块（1/2/4 路）（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 模块接线速查表：继电器模块（1/2/4 路）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 模块接线速查表：继电器模块（1/2/4 路）（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
2. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器 EC11** — A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；边界条件：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；易错点：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；首次接线先只接电源与地，确认无发热再接入信号线。
4. **NRF24L01+ 2.4GHz 模块**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7；电气要求：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；施工提示：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大。
5. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
6. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
8. **有源/无源蜂鸣器** 接线：VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电平/上拉/供电约束：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；注意：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR04 超声波测距** — VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；边界条件：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；首次接线先只接电源与地，确认无发热再接入信号线。
10. **IR 接收头 TSOP38238**：推荐接线 VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电气要求：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；施工提示：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽。
11. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
12. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| NRF24L01+ 2.4GHz 模块 | VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7 | 3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容 | 通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| BME280/BMP280 温湿度气压 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同 | 5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平 |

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
// 备注：继电器模块（1/2/4 路）
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C3「继电器模块（1/2/4 路）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C3-DevKitM-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
- 边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块（1/2/4 路）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块（1/2/4 路）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-c3-wiring-007](./r01-esp32-c3-wiring-007.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：INA219 电流/电压监测（ESP32-C3-WROOM-0](./r01-esp32-c3-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT（ESP32](./r01-esp32-c3-wiring-007.md)
