---
title: "ESP32-S2 引脚映射速查表：GPIO20（ESP32-S2-WROOM）"
description: "ESP32-S2 引脚映射速查表：GPIO20；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROOM / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：GPIO20（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO20**：复用/功能为 USB D+ / RTC_GPIO；电气与使用约束：USB OTG 1.1 D+；USB 枚举需 3.3V 供电与正确 D+/D- 走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO17**（ADC2_CH6 / U1TXD / ULP 输出）：UART1 默认 / ULP 协处理器可用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO3** 支持 ADC1_CH2 / TOUCH3 / RTC_GPIO；边界条件：可作为普通 GPIO/ADC；外部上电电平影响 strapping？仅 GPIO0 等为 strapping；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO43 / GPIO44**：复用/功能为 U0TXD / U0RXD；电气与使用约束：默认日志与烧录串口；烧录时与 USB-TTL 交叉 TX/RX/GND。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO11**（ADC2_CH0 / TOUCH11 / FSPID）：ADC2 与 Wi-Fi 有共用约束，Wi-Fi 工作时优先用 ADC1；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO9** 支持 ADC1_CH8 / TOUCH9 / RTC_GPIO / U1RXD；边界条件：RTC 域可用作 ULP 协处理器输入；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO26–GPIO32**：复用/功能为 SPI Flash/PSRAM（SPICS0/SPICLK/SPID/SPIQ/SPIHD/SPIWP）；电气与使用约束：模组内部占用，禁止外接；具体哪些引脚被占由 Flash/PSRAM 配置决定。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO14**（ADC2_CH3 / TOUCH14 / FSPIWP）：ADC2 与 Wi-Fi 冲突，模拟采样前关闭 Wi-Fi 并做校准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO2** 支持 ADC1_CH1 / TOUCH2 / RTC_GPIO；边界条件：TOUCH 传感器通道，注意寄生电容；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（ESP32-S2）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S2-WROOM；3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20；按 Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（ESP32-S2）**（GPIO0 / GPIO19/20（USB））：记录 ESP32-S2 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO12** 支持 ADC2_CH1 / TOUCH12 / FSPICLK；边界条件：SPI 时钟；走线长度 >10cm 时降低频率；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO20 | USB D+ / RTC_GPIO | USB OTG 1.1 D+；USB 枚举需 3.3V 供电与正确 D+/D- 走线 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO17 | ADC2_CH6 / U1TXD / ULP 输出 | UART1 默认 / ULP 协处理器可用 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO3 | ADC1_CH2 / TOUCH3 / RTC_GPIO | 可作为普通 GPIO/ADC；外部上电电平影响 strapping？仅 GPIO0 等为 strapping | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO43 / GPIO44 | U0TXD / U0RXD | 默认日志与烧录串口；烧录时与 USB-TTL 交叉 TX/RX/GND | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO11 | ADC2_CH0 / TOUCH11 / FSPID | ADC2 与 Wi-Fi 有共用约束，Wi-Fi 工作时优先用 ADC1 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | ADC1_CH8 / TOUCH9 / RTC_GPIO / U1RXD | RTC 域可用作 ULP 协处理器输入 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO20
```

## 使用与核验建议

本页聚焦 ESP32-S2 的「GPIO20」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S2-WROOM 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USB OTG 1.1 D+；USB 枚举需 3.3V 供电与正确 D+/D- 走线。
- 边界条件：UART1 默认 / ULP 协处理器可用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO20」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO20」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s2-pinout-001](./r01-esp32-s2-pinout-001.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：电源与去耦（ESP32-S2）（ESP32-S2-MINI-1](./r01-esp32-s2-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：GPIO26–GPIO32（ESP32-S2-Saola-1](./r01-esp32-s2-pinout-006.md)
