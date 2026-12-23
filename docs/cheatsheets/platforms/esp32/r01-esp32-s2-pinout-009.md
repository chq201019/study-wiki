---
title: "ESP32-S2 引脚映射速查表：GPIO14（ESP32-S2-WROOM）"
description: "ESP32-S2 引脚映射速查表：GPIO14；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-S2 引脚映射速查表：GPIO14（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO14**：复用/功能为 ADC2_CH3 / TOUCH14 / FSPIWP；电气与使用约束：ADC2 与 Wi-Fi 冲突，模拟采样前关闭 Wi-Fi 并做校准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO15**（ADC2_CH4 / U0RTS / XTAL_32K_P）：串口流控复用；与外部 32.768k 晶振共用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO16** 支持 ADC2_CH5 / U0CTS / XTAL_32K_N；边界条件：与 GPIO15 成对用于外部晶振；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（ESP32-S2）**：复用/功能为 3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **串口/总线默认引脚（ESP32-S2）**（UART TX=GPIO43、RX=GPIO44；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO3** 支持 ADC1_CH2 / TOUCH3 / RTC_GPIO；边界条件：可作为普通 GPIO/ADC；外部上电电平影响 strapping？仅 GPIO0 等为 strapping；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO4**：复用/功能为 ADC1_CH3 / TOUCH4 / RTC_GPIO；电气与使用约束：RTC 域，低功耗唤醒可用 RTC_GPIO 中断。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（ESP32-S2）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ESP32-S2-WROOM；3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20；按 Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（ESP32-S2）** 支持 4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO1**：复用/功能为 ADC1_CH0 / TOUCH1 / RTC_GPIO；电气与使用约束：ADC1 可用 Wi-Fi 时采样；模拟输入上限 VDD33。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（ESP32-S2）**（Xtensa LX7 单核 240 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO12** 支持 ADC2_CH1 / TOUCH12 / FSPICLK；边界条件：SPI 时钟；走线长度 >10cm 时降低频率；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO14 | ADC2_CH3 / TOUCH14 / FSPIWP | ADC2 与 Wi-Fi 冲突，模拟采样前关闭 Wi-Fi 并做校准 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO15 | ADC2_CH4 / U0RTS / XTAL_32K_P | 串口流控复用；与外部 32.768k 晶振共用 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO16 | ADC2_CH5 / U0CTS / XTAL_32K_N | 与 GPIO15 成对用于外部晶振 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32-S2） | 3.3V 逻辑，GPIO 非 5V 容忍；USB D-/D+ 为 GPIO19/GPIO20 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ESP32-S2） | UART TX=GPIO43、RX=GPIO44；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |
| GPIO3 | ADC1_CH2 / TOUCH3 / RTC_GPIO | 可作为普通 GPIO/ADC；外部上电电平影响 strapping？仅 GPIO0 等为 strapping | 按 ESP32-S2 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO14
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-S2 的「GPIO14」往往牵涉时钟、复用与电平三处约束，ESP32-S2-WROOM 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：ADC2 与 Wi-Fi 冲突，模拟采样前关闭 Wi-Fi 并做校准。
- 边界条件：串口流控复用；与外部 32.768k 晶振共用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO14」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO14」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32-S2 引脚映射速查表：PWM/定时器资源（ESP32-S2）（ESP32-S2-MI](./r01-esp32-s2-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：GPIO 与引](./r01-esp32-s2-porting-001.md)
