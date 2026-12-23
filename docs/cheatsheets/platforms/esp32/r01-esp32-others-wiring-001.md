---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：INA219 电流/电压监测（ESP32-C2）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：INA219 电流/电压监测；适用 ESP32-C2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：INA219 电流/电压监测（ESP32-C2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
2. **I2C OLED SSD1306 0.96寸** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；注意：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；上电前用万用表核对 VCC-GND 不短路。
3. **SX1278 LoRa 模块（SPI）** — VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO；边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；易错点：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；首次接线先只接电源与地，确认无发热再接入信号线。
4. **有源/无源蜂鸣器**：推荐接线 VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电气要求：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；施工提示：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮。
5. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20 温度传感器** — VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；边界条件：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；易错点：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；首次接线先只接电源与地，确认无发热再接入信号线。
7. **IR 接收头 TSOP38238**：推荐接线 VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电气要求：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；施工提示：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽。
8. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
9. **SGP30/TVOC 气体传感器** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58；易错点：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
11. **继电器模块（1/2/4 路）** 接线：VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电平/上拉/供电约束：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；注意：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；上电前用万用表核对 VCC-GND 不短路。
12. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |
| DS18B20 温度传感器 | VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3 | 3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ | 长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描 |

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
// 备注：INA219 电流/电压监测
```

## 使用与核验建议

本表用于 ESP32-C2/C5/C61/H2/P4 的「INA219 电流/电压监测」核对：先确认供电/共地与 ESP32-C2 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
- 边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「INA219 电流/电压监测」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 电流/电压监测」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-others-wiring-007](./r01-esp32-others-wiring-007.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 工具链命令速查表：esptool 识别芯片（ESP3](./r01-esp32-others-toolchain-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：WS2812B RGB 灯带（ESP](./r01-esp32-others-wiring-002.md)
