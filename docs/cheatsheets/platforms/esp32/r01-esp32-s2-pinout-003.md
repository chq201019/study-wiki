---
title: "ESP32-S2 引脚映射速查表：下载与调试接口（ESP32-S2）（ESP32-S2-DevKitM-1）"
description: "ESP32-S2 引脚映射速查表：下载与调试接口（ESP32-S2）；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：下载与调试接口（ESP32-S2）（ESP32-S2-DevKitM-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（ESP32-S2）**：复用/功能为 GPIO0 / GPIO19/20（USB）；电气与使用约束：记录 ESP32-S2 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO21**（RTC_GPIO / 深度睡眠唤醒）：RTC 域引脚，可配置 RTC 中断唤醒；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO43 / GPIO44** 支持 U0TXD / U0RXD；边界条件：默认日志与烧录串口；烧录时与 USB-TTL 交叉 TX/RX/GND；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO9**：复用/功能为 ADC1_CH8 / TOUCH9 / RTC_GPIO / U1RXD；电气与使用约束：RTC 域可用作 ULP 协处理器输入。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO6**（ADC1_CH5 / TOUCH6 / RTC_GPIO）：与 PSRAM/Flash 复用？以 S2 模组数据手册 pin definitions 为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO5** 支持 ADC1_CH4 / TOUCH5 / RTC_GPIO；边界条件：外接模拟传感器时尽量靠近引脚放置 RC 滤波；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO18**：复用/功能为 ADC2_CH7 / U1RXD；电气与使用约束：UART1 接收；注意 ULP/RTC 域中断映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO26–GPIO32**（SPI Flash/PSRAM（SPICS0/SPICLK/SPID/SPIQ/SPIHD/SPIWP））：模组内部占用，禁止外接；具体哪些引脚被占由 Flash/PSRAM 配置决定；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO15** 支持 ADC2_CH4 / U0RTS / XTAL_32K_P；边界条件：串口流控复用；与外部 32.768k 晶振共用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO13**：复用/功能为 ADC2_CH2 / TOUCH13 / FSPIQ；电气与使用约束：SPI 数据线；与被烧录 Flash 引脚 GPIO26–32 区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO1**（ADC1_CH0 / TOUCH1 / RTC_GPIO）：ADC1 可用 Wi-Fi 时采样；模拟输入上限 VDD33；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO8** 支持 ADC1_CH7 / TOUCH8 / RTC_GPIO / U1TXD（可复用）；边界条件：常用于 UART1 或 I2C，具体复用查 IO_MUX 表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（ESP32-S2） | GPIO0 / GPIO19/20（USB） | 记录 ESP32-S2 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO21 | RTC_GPIO / 深度睡眠唤醒 | RTC 域引脚，可配置 RTC 中断唤醒 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO43 / GPIO44 | U0TXD / U0RXD | 默认日志与烧录串口；烧录时与 USB-TTL 交叉 TX/RX/GND | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | ADC1_CH8 / TOUCH9 / RTC_GPIO / U1RXD | RTC 域可用作 ULP 协处理器输入 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO6 | ADC1_CH5 / TOUCH6 / RTC_GPIO | 与 PSRAM/Flash 复用？以 S2 模组数据手册 pin definitions 为准 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | ADC1_CH4 / TOUCH5 / RTC_GPIO | 外接模拟传感器时尽量靠近引脚放置 RC 滤波 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-S2 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：下载与调试接口（ESP32-S2）
```

## 使用与核验建议

把本表当作 ESP32-S2 的「下载与调试接口（ESP32-S2）」检查单：硬件上先查 ESP32-S2-DevKitM-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：记录 ESP32-S2 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：RTC 域引脚，可配置 RTC 中断唤醒。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（ESP32-S2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（ESP32-S2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-s2-pinout-006](./r01-esp32-s2-pinout-006.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-Sa](./r01-esp32-s2-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：电源与去耦（ESP32-S2）（ESP32-S2-MINI-1](./r01-esp32-s2-pinout-004.md)
