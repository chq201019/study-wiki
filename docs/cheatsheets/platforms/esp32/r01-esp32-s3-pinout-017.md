---
title: "ESP32-S3 引脚映射速查表：GPIO18（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 引脚映射速查表：GPIO18；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：GPIO18（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO18**：复用/功能为 ADC2_CH7 / U1RXD / RTC_GPIO；电气与使用约束：常用 UART1 RX；注意 3.3V 电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO17**（ADC2_CH6 / U1TXD / RTC_GPIO）：常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO6** 支持 ADC1_CH5 / TOUCH6 / RTC_GPIO；边界条件：通用 ADC1/RTC，支持低功耗唤醒；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（ESP32-S3）**：复用/功能为 12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（ESP32-S3）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ESP32-S3-WROOM-1 N16R8；3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；按 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO21** 支持 RTC_GPIO / ADC2_CH9 按 TRM；边界条件：RTC 域可深睡保持/唤醒；以 ESP32-S3 TRM v1.8 表为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO7**：复用/功能为 ADC1_CH6 / TOUCH7 / RTC_GPIO；电气与使用约束：通用 ADC1；注意与模组天线净空无关，但远离射频走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **EN / 3V3 / 5V / GND**（复位与电源）：EN 10k 上拉 + 1uF 到地；3.3V 逻辑，外设总电流注意板载 LDO 余量；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO8** 支持 ADC1_CH7 / TOUCH8 / RTC_GPIO / I2C SDA（常用）；边界条件：DevKitC 常接 I2C SDA；需 4.7kΩ 上拉到 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO10**：复用/功能为 ADC1_CH9 / TOUCH10 / FSPICS0；电气与使用约束：SPI 片选常用；外接从设备时避免复位期间被拉低。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO16**（ADC2_CH5 / U0CTS / XTAL_32K_N）：与 GPIO15 配对晶振；不接晶振时可作 GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO45 / GPIO46** 支持 strapping（VDD_SPI / ROM 日志等）；边界条件：strapping 引脚，上电不可随意拉高/拉低；GPIO46 默认下拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO18 | ADC2_CH7 / U1RXD / RTC_GPIO | 常用 UART1 RX；注意 3.3V 电平 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO17 | ADC2_CH6 / U1TXD / RTC_GPIO | 常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO6 | ADC1_CH5 / TOUCH6 / RTC_GPIO | 通用 ADC1/RTC，支持低功耗唤醒 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-S3） | 12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ESP32-S3） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32-S3-WROOM-1 N16R8；3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；按 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO21 | RTC_GPIO / ADC2_CH9 按 TRM | RTC 域可深睡保持/唤醒；以 ESP32-S3 TRM v1.8 表为准 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-S3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GPIO18
```

## 使用与核验建议

本表用于 ESP32-S3 的「GPIO18」核对：先确认供电/共地与 ESP32-S3-WROOM-1 N16R8 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：常用 UART1 RX；注意 3.3V 电平。
- 边界条件：常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO18」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO18」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-s3-pinout-009](./r01-esp32-s3-pinout-009.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-S3）（ESP3](./r01-esp32-s3-pinout-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：下载与调试接口（ESP32-S3）（ESP32-S3-DevK](./r01-esp32-s3-pinout-018.md)
