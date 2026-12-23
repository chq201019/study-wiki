---
title: "ESP32-S2 引脚映射速查表：串口/总线默认引脚（ESP32-S2）（ESP32-S2-WROOM）"
description: "ESP32-S2 引脚映射速查表：串口/总线默认引脚（ESP32-S2）；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-S2 引脚映射速查表：串口/总线默认引脚（ESP32-S2）（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（ESP32-S2）**：复用/功能为 UART TX=GPIO43、RX=GPIO44；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO19**（USB D- / RTC_GPIO / 外部 32k 晶振）：USB OTG 1.1 D-；接 USB 时不要当普通 GPIO 用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO17** 支持 ADC2_CH6 / U1TXD / ULP 输出；边界条件：UART1 默认 / ULP 协处理器可用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO2**：复用/功能为 ADC1_CH1 / TOUCH2 / RTC_GPIO；电气与使用约束：TOUCH 传感器通道，注意寄生电容。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（ESP32-S2）**（12-bit SAR ADC1(10 通道)/ADC2(10 通道)，DAC1/DAC2 8-bit）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO6** 支持 ADC1_CH5 / TOUCH6 / RTC_GPIO；边界条件：与 PSRAM/Flash 复用？以 S2 模组数据手册 pin definitions 为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（ESP32-S2）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S2-WROOM；3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20；按 Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO9**（ADC1_CH8 / TOUCH9 / RTC_GPIO / U1RXD）：RTC 域可用作 ULP 协处理器输入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO21** 支持 RTC_GPIO / 深度睡眠唤醒；边界条件：RTC 域引脚，可配置 RTC 中断唤醒；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO14**：复用/功能为 ADC2_CH3 / TOUCH14 / FSPIWP；电气与使用约束：ADC2 与 Wi-Fi 冲突，模拟采样前关闭 Wi-Fi 并做校准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO20**（USB D+ / RTC_GPIO）：USB OTG 1.1 D+；USB 枚举需 3.3V 供电与正确 D+/D- 走线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（ESP32-S2）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（ESP32-S2） | UART TX=GPIO43、RX=GPIO44；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO19 | USB D- / RTC_GPIO / 外部 32k 晶振 | USB OTG 1.1 D-；接 USB 时不要当普通 GPIO 用 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO17 | ADC2_CH6 / U1TXD / ULP 输出 | UART1 默认 / ULP 协处理器可用 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO2 | ADC1_CH1 / TOUCH2 / RTC_GPIO | TOUCH 传感器通道，注意寄生电容 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-S2） | 12-bit SAR ADC1(10 通道)/ADC2(10 通道)，DAC1/DAC2 8-bit | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO6 | ADC1_CH5 / TOUCH6 / RTC_GPIO | 与 PSRAM/Flash 复用？以 S2 模组数据手册 pin definitions 为准 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |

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
// 备注：串口/总线默认引脚（ESP32-S2）
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-S2 的「串口/总线默认引脚（ESP32-S2）」往往牵涉时钟、复用与电平三处约束，ESP32-S2-WROOM 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：USB OTG 1.1 D-；接 USB 时不要当普通 GPIO 用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（ESP32-S2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（ESP32-S2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s2-pinout-002](./r01-esp32-s2-pinout-002.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：GDMA（ESP32-S2-WROOM](./r01-esp32-s2-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-Sa](./r01-esp32-s2-pinout-002.md)
