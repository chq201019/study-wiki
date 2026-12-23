---
title: "ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-MINI-1）"
description: "ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-MINI-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM/定时器资源（ESP32-S2）**：复用/功能为 Xtensa LX7 单核 240 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（ESP32-S2）**（12-bit SAR ADC1(10 通道)/ADC2(10 通道)，DAC1/DAC2 8-bit）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO10** 支持 ADC1_CH9 / TOUCH10 / FSPICS0；边界条件：SPI 片选复用；外接 5V 信号需电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO8**：复用/功能为 ADC1_CH7 / TOUCH8 / RTC_GPIO / U1TXD（可复用）；电气与使用约束：常用于 UART1 或 I2C，具体复用查 IO_MUX 表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO7**（ADC1_CH6 / TOUCH7 / RTC_GPIO）：驱动能力/上下拉可在 IO_MUX 配置，复位后默认高阻；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO4** 支持 ADC1_CH3 / TOUCH4 / RTC_GPIO；边界条件：RTC 域，低功耗唤醒可用 RTC_GPIO 中断；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO15**：复用/功能为 ADC2_CH4 / U0RTS / XTAL_32K_P；电气与使用约束：串口流控复用；与外部 32.768k 晶振共用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO3**（ADC1_CH2 / TOUCH3 / RTC_GPIO）：可作为普通 GPIO/ADC；外部上电电平影响 strapping？仅 GPIO0 等为 strapping；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（ESP32-S2）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO11**：复用/功能为 ADC2_CH0 / TOUCH11 / FSPID；电气与使用约束：ADC2 与 Wi-Fi 有共用约束，Wi-Fi 工作时优先用 ADC1。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO12**（ADC2_CH1 / TOUCH12 / FSPICLK）：SPI 时钟；走线长度 >10cm 时降低频率；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO43 / GPIO44** 支持 U0TXD / U0RXD；边界条件：默认日志与烧录串口；烧录时与 USB-TTL 交叉 TX/RX/GND；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM/定时器资源（ESP32-S2） | Xtensa LX7 单核 240 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-S2） | 12-bit SAR ADC1(10 通道)/ADC2(10 通道)，DAC1/DAC2 8-bit | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO10 | ADC1_CH9 / TOUCH10 / FSPICS0 | SPI 片选复用；外接 5V 信号需电平转换 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO8 | ADC1_CH7 / TOUCH8 / RTC_GPIO / U1TXD（可复用） | 常用于 UART1 或 I2C，具体复用查 IO_MUX 表 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO7 | ADC1_CH6 / TOUCH7 / RTC_GPIO | 驱动能力/上下拉可在 IO_MUX 配置，复位后默认高阻 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO4 | ADC1_CH3 / TOUCH4 / RTC_GPIO | RTC 域，低功耗唤醒可用 RTC_GPIO 中断 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |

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
// 备注：PWM/定时器资源（ESP32-S2）
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-S2「PWM/定时器资源（ESP32-S2）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S2-MINI-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「PWM/定时器资源（ESP32-S2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM/定时器资源（ESP32-S2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s2-pinout-007](./r01-esp32-s2-pinout-007.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：GPIO4（ESP32-S2-DevKitM-1 ·](./r01-esp32-s2-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：GPIO14（ESP32-S2-WROOM](./r01-esp32-s2-pinout-009.md)
