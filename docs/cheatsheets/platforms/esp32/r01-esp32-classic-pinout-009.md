---
title: "ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E）"
description: "ESP32 classic 引脚映射速查表：GPIO21；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO21**：复用/功能为 I2C1 SDA（默认）；电气与使用约束：外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（ESP32 classic）**（VDD/GND/VDDA/IO 电压域与去耦）：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO26** 支持 DAC2 / ADC2_CH9 / RTC GPIO；边界条件：8-bit DAC 输出；与 GPIO25 成对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO6–GPIO11**：复用/功能为 SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部）；电气与使用约束：WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO3**（U0RXD / CLK_OUT2）：默认下载/日志串口 RX；与 USB-TTL 交叉连接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（ESP32 classic）** 支持 Xtensa LX6 双核 240 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO36**：复用/功能为 ADC1_CH0 / RTC GPIO（仅输入）；电气与使用约束：仅输入；ADC 采样需校准，输入阻抗高时加滤波电容。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO33**（ADC1_CH5 / TOUCH8 / RTC GPIO / XTAL_32K_P）：ADC1 通道，模拟输入范围 0–VDD33（约 3.3V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（ESP32 classic）** 支持 UART TX=GPIO17、RX=GPIO16；I2C SDA=GPIO21、SCL=GPIO22；SPI MOSI=GPIO23、SCK=GPIO18；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO2**：复用/功能为 ADC2_CH2 / TOUCH2 / strapping / 板载 LED（DevKitC）；电气与使用约束：strapping 引脚，上电需为低/高有效电平；启动日志会打印模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO1**（U0TXD / CLK_OUT3）：默认下载/日志串口 TX；烧录时不要外接强驱动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO32** 支持 ADC1_CH4 / TOUCH9 / RTC GPIO / XTAL_32K_N；边界条件：ADC1 可用 Wi-Fi 同时采样；外接 32.768kHz 晶振时占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO21 | I2C1 SDA（默认） | 外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ESP32 classic） | VDD/GND/VDDA/IO 电压域与去耦 | 3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO26 | DAC2 / ADC2_CH9 / RTC GPIO | 8-bit DAC 输出；与 GPIO25 成对 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO6–GPIO11 | SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部） | WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO3 | U0RXD / CLK_OUT2 | 默认下载/日志串口 RX；与 USB-TTL 交叉连接 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ESP32 classic） | Xtensa LX6 双核 240 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO21
```

## 使用与核验建议

用于 ESP32 classic 项目评审时，可按「GPIO21」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-WROOM-32E 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉。
- 边界条件：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO21」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO21」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-003](./r01-esp32-classic-pinout-003.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO32（ESP32-PICO-D4](./r01-esp32-classic-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO16（ESP32-WROVER-E · R0](./r01-esp32-classic-pinout-010.md)
