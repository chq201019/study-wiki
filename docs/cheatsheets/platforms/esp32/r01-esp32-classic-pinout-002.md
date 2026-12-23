---
title: "ESP32 classic 引脚映射速查表：GPIO23（ESP32-WROVER-E）"
description: "ESP32 classic 引脚映射速查表：GPIO23；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：GPIO23（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO23**：复用/功能为 VSPI MOSI / HSPI MOSI；电气与使用约束：SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO13**（ADC2_CH4 / TOUCH5 / JTAG MTCK / HSPI CLK）：JTAG 复用；调试时可作普通 GPIO，注意 5V 容忍仅限 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO26** 支持 DAC2 / ADC2_CH9 / RTC GPIO；边界条件：8-bit DAC 输出；与 GPIO25 成对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO5**：复用/功能为 ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS；电气与使用约束：strapping 之外可作普通 IO；上电电平由内部/外部决定。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO25**（DAC1 / ADC2_CH8 / RTC GPIO）：8-bit DAC 输出；高阻负载外接运放缓冲；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO0** 支持 ADC2_CH1 / TOUCH1 / XTAL_32K_P / strapping (BOOT)；边界条件：上电时拉低进入下载模式；外部 10k 上拉，避免被外设强拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（ESP32 classic）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO33**（ADC1_CH5 / TOUCH8 / RTC GPIO / XTAL_32K_P）：ADC1 通道，模拟输入范围 0–VDD33（约 3.3V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3** 支持 U0RXD / CLK_OUT2；边界条件：默认下载/日志串口 RX；与 USB-TTL 交叉连接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO12**：复用/功能为 ADC2_CH5 / TOUCH4 / JTAG MTDI / strapping (VDD_SDIO)；电气与使用约束：strapping 决定 Flash 电压 1.8V/3.3V，误拉高可能让 3.3V Flash 不工作。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO35**（ADC1_CH7 / RTC GPIO（仅输入））：仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO16** 支持 UART2 RXD / RTC GPIO；边界条件：常用于第二个串口；DevKit 上有一路 U2RXD 丝印；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO23 | VSPI MOSI / HSPI MOSI | SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO13 | ADC2_CH4 / TOUCH5 / JTAG MTCK / HSPI CLK | JTAG 复用；调试时可作普通 GPIO，注意 5V 容忍仅限 IO | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO26 | DAC2 / ADC2_CH9 / RTC GPIO | 8-bit DAC 输出；与 GPIO25 成对 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS | strapping 之外可作普通 IO；上电电平由内部/外部决定 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO25 | DAC1 / ADC2_CH8 / RTC GPIO | 8-bit DAC 输出；高阻负载外接运放缓冲 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO0 | ADC2_CH1 / TOUCH1 / XTAL_32K_P / strapping (BOOT) | 上电时拉低进入下载模式；外部 10k 上拉，避免被外设强拉 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO23
```

## 使用与核验建议

排查 ESP32 classic 的「GPIO23」问题时，先对照本表确认 ESP32-WROVER-E 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分。
- 边界条件：JTAG 复用；调试时可作普通 GPIO，注意 5V 容忍仅限 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO23」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO23」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-012](./r01-esp32-classic-pinout-012.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E · R](./r01-esp32-classic-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO26（ESP32-DevKitC V4](./r01-esp32-classic-pinout-003.md)
