---
title: "ESP32-C6 模块接线速查表：MPU6050 六轴 IMU（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 模块接线速查表：MPU6050 六轴 IMU；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C6 模块接线速查表：MPU6050 六轴 IMU（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050 六轴 IMU**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选）；电气要求：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；施工提示：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压。
2. **SG90/MG996R 舵机** 接线：电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电平/上拉/供电约束：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；注意：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
5. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
6. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。
7. **有源/无源蜂鸣器**：推荐接线 VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电气要求：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；施工提示：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮。
8. **I2C OLED SSD1306 0.96寸** 接线：VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电平/上拉/供电约束：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；注意：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR501 PIR 人体红外** — VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280 温湿度气压**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；电气要求：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；施工提示：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平。
11. **DS18B20 温度传感器** 接线：VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电平/上拉/供电约束：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；注意：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa 模块（SPI）** — VCC→3V3，GND→GND，NSS→GPIO21，SCK→GPIO18，MOSI→GPIO19，MISO→GPIO20，DIO0→GPIO，RESET→GPIO；边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；易错点：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |
| SG90/MG996R 舵机 | 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM | 堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电 | 控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO19，CS→GPIO21，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO6，SCL→GPIO7；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |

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
// 备注：MPU6050 六轴 IMU
```

## 使用与核验建议

在 ESP32-C6-DevKitM-1 上落实「MPU6050 六轴 IMU」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压。
- 边界条件：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050 六轴 IMU」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050 六轴 IMU」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-c6-wiring-004](./r01-esp32-c6-wiring-004.md)

---

**上一篇**：[ESP32-C6 模块接线速查表：ADS1115 16-bit ADC（ESP32-C6-Dev](./r01-esp32-c6-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 模块接线速查表：BME280/BMP280 温湿度气压（ESP32-C6-MI](./r01-esp32-c6-wiring-008.md)
