---
title: "ESP32-C6 模块接线速查表：SG90/MG996R 舵机（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 模块接线速查表：SG90/MG996R 舵机；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：SG90/MG996R 舵机（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电气要求：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；施工提示：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护。
2. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
3. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MPU6050 六轴 IMU**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选）；电气要求：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；施工提示：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压。
5. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR501 PIR 人体红外**：推荐接线 VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电气要求：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；施工提示：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
8. **HC-SR04 超声波测距** 接线：VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电平/上拉/供电约束：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；注意：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；上电前用万用表核对 VCC-GND 不短路。
9. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+ 2.4GHz 模块**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20；电气要求：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；施工提示：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大。
11. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
12. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO21，MOSI→GPIO19，MISO→GPIO20，SCK→GPIO18；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM | 堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电 | 控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |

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
// 备注：SG90/MG996R 舵机
```

## 使用与核验建议

排查 ESP32-C6 的「SG90/MG996R 舵机」问题时，先对照本表确认 ESP32-C6-DevKitC-1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护。
- 边界条件：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-c6-wiring-003](./r01-esp32-c6-wiring-003.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-WROOM](./r01-esp32-c6-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：MAX485 RS485 模块（ESP32-C6-DevKit](./r01-esp32-c6-wiring-003.md)
