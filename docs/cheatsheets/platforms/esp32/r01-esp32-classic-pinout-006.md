---
title: "ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROVER-E）"
description: "ESP32 classic 引脚映射速查表：GPIO21；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO21**：复用/功能为 I2C1 SDA（默认）；电气与使用约束：外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO17**（UART2 TXD / RTC GPIO）：与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO16** 支持 UART2 RXD / RTC GPIO；边界条件：常用于第二个串口；DevKit 上有一路 U2RXD 丝印；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO4**：复用/功能为 ADC2_CH0 / TOUCH0 / I2C SDA（常用）；电气与使用约束：ADC2 与 Wi-Fi 共用，Wi-Fi 工作时做模拟采样可能冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO22**（I2C1 SCL（默认））：与 GPIO21 配套；线与电容过大时需降低速率；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO15** 支持 ADC2_CH3 / XTAL_32K_P / JTAG MTDO / strapping；边界条件：strapping 引脚，需核对启动模式与日志输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO36**：复用/功能为 ADC1_CH0 / RTC GPIO（仅输入）；电气与使用约束：仅输入；ADC 采样需校准，输入阻抗高时加滤波电容。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO5**（ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS）：strapping 之外可作普通 IO；上电电平由内部/外部决定；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO32** 支持 ADC1_CH4 / TOUCH9 / RTC GPIO / XTAL_32K_N；边界条件：ADC1 可用 Wi-Fi 同时采样；外接 32.768kHz 晶振时占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（ESP32 classic）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（ESP32 classic）**（UART TX=GPIO17、RX=GPIO16；I2C SDA=GPIO21、SCL=GPIO22；SPI MOSI=GPIO23、SCK=GPIO18）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO13** 支持 ADC2_CH4 / TOUCH5 / JTAG MTCK / HSPI CLK；边界条件：JTAG 复用；调试时可作普通 GPIO，注意 5V 容忍仅限 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO21 | I2C1 SDA（默认） | 外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO17 | UART2 TXD / RTC GPIO | 与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO16 | UART2 RXD / RTC GPIO | 常用于第二个串口；DevKit 上有一路 U2RXD 丝印 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO4 | ADC2_CH0 / TOUCH0 / I2C SDA（常用） | ADC2 与 Wi-Fi 共用，Wi-Fi 工作时做模拟采样可能冲突 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO22 | I2C1 SCL（默认） | 与 GPIO21 配套；线与电容过大时需降低速率 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO15 | ADC2_CH3 / XTAL_32K_P / JTAG MTDO / strapping | strapping 引脚，需核对启动模式与日志输出 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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

把本表当作 ESP32 classic 的「GPIO21」检查单：硬件上先查 ESP32-WROVER-E 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：外接模块需 4.7kΩ 上拉到 3.3V；多从机共用上拉。
- 边界条件：与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX。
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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-009](./r01-esp32-classic-pinout-009.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO17（ESP32-WROOM-32E · R](./r01-esp32-classic-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：引脚分配与 strapping 检查（ESP32 c](./r01-esp32-classic-pinout-007.md)
