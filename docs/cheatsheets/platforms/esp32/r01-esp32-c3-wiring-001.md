---
title: "ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-WROOM-02）"
description: "ESP32-C3 模块接线速查表：microSD 卡模块（SPI）；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-WROOM-02）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
2. **有源/无源蜂鸣器** 接线：VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电平/上拉/供电约束：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；注意：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR501 PIR 人体红外** — VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；首次接线先只接电源与地，确认无发热再接入信号线。
4. **WS2812B RGB 灯带**：推荐接线 VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；施工提示：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
5. **I2C OLED SSD1306 0.96寸** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；注意：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20 温度传感器** — VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；边界条件：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；易错点：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
8. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO2，SDA→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
9. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。
10. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
11. **HX711 称重模块** 接线：VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电平/上拉/供电约束：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；注意：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| DS18B20 温度传感器 | VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3 | 3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ | 长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描 |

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

把本表当作 ESP32-C3 的「microSD 卡模块（SPI）」检查单：硬件上先查 ESP32-C3-WROOM-02 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
- 边界条件：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「microSD 卡模块（SPI）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：模块接线 / r01-esp32-c3-wiring-004](./r01-esp32-c3-wiring-004.md)

---

**上一篇**：[ESP32-C3 工具链命令速查表：创建工程（ESP32-C3-WROOM-02](./r01-esp32-c3-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-DevKi](./r01-esp32-c3-wiring-002.md)
