---
title: "ESP32 classic 引脚映射速查表：GPIO22（ESP32-PICO-D4）"
description: "ESP32 classic 引脚映射速查表：GPIO22；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：GPIO22（ESP32-PICO-D4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO22**：复用/功能为 I2C1 SCL（默认）；电气与使用约束：与 GPIO21 配套；线与电容过大时需降低速率。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **串口/总线默认引脚（ESP32 classic）**（UART TX=GPIO17、RX=GPIO16；I2C SDA=GPIO21、SCL=GPIO22；SPI MOSI=GPIO23、SCK=GPIO18）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **3V3 / VIN / GND** 支持电源与地；边界条件：3V3 来自板载 LDO（典型 600mA）；外设大电流从 5V/VIN 取电并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（ESP32 classic）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO6–GPIO11**（SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部））：WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **EN** 支持芯片使能（高有效，内部/外部上拉）；边界条件：复位引脚，外部 10k 上拉 + 100nF 到地；拉低复位；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO35**：复用/功能为 ADC1_CH7 / RTC GPIO（仅输入）；电气与使用约束：仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO23**（VSPI MOSI / HSPI MOSI）：SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（ESP32 classic）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO18**：复用/功能为 VSPI SCK / HSPI SCK；电气与使用约束：SPI 时钟；高速信号走线尽量短，避免长杜邦线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO21**（I2C1 SDA（默认））：外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO36** 支持 ADC1_CH0 / RTC GPIO（仅输入）；边界条件：仅输入；ADC 采样需校准，输入阻抗高时加滤波电容；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO22 | I2C1 SCL（默认） | 与 GPIO21 配套；线与电容过大时需降低速率 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ESP32 classic） | UART TX=GPIO17、RX=GPIO16；I2C SDA=GPIO21、SCL=GPIO22；SPI MOSI=GPIO23、SCK=GPIO18 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VIN / GND | 电源与地 | 3V3 来自板载 LDO（典型 600mA）；外设大电流从 5V/VIN 取电并共地 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ESP32 classic） | VDD/GND/VDDA/IO 电压域与去耦 | 3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO6–GPIO11 | SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部） | WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| EN | 芯片使能（高有效，内部/外部上拉） | 复位引脚，外部 10k 上拉 + 100nF 到地；拉低复位 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32 classic GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GPIO22
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 classic 的「GPIO22」往往牵涉时钟、复用与电平三处约束，ESP32-PICO-D4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：与 GPIO21 配套；线与电容过大时需降低速率。
- 边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO22」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO22」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- ESP32 classic Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-005](./r01-esp32-classic-pinout-005.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO26（ESP32-DevKitC V4](./r01-esp32-classic-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO17（ESP32-WROOM-32E · R](./r01-esp32-classic-pinout-005.md)
