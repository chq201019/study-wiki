---
title: "ESP32 classic 引脚映射速查表：GPIO17（ESP32-WROOM-32E）"
description: "ESP32 classic 引脚映射速查表：GPIO17；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 classic 引脚映射速查表：GPIO17（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO17**：复用/功能为 UART2 TXD / RTC GPIO；电气与使用约束：与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO35**（ADC1_CH7 / RTC GPIO（仅输入））：仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO14** 支持 ADC2_CH6 / TOUCH6 / JTAG MTMS / HSPI CLK；边界条件：上电默认电平影响启动日志；外接高电平可能进入 JTAG 状态；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO39**：复用/功能为 ADC1_CH3 / RTC GPIO（仅输入）；电气与使用约束：仅输入；外部信号不可超过 VDD33+0.3V。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO6–GPIO11**（SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部））：WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO2** 支持 ADC2_CH2 / TOUCH2 / strapping / 板载 LED（DevKitC）；边界条件：strapping 引脚，上电需为低/高有效电平；启动日志会打印模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO13**：复用/功能为 ADC2_CH4 / TOUCH5 / JTAG MTCK / HSPI CLK；电气与使用约束：JTAG 复用；调试时可作普通 GPIO，注意 5V 容忍仅限 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（ESP32 classic）**（3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO36** 支持 ADC1_CH0 / RTC GPIO（仅输入）；边界条件：仅输入；ADC 采样需校准，输入阻抗高时加滤波电容；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO19**：复用/功能为 VSPI MISO / HSPI MISO；电气与使用约束：SPI 主入从出；与 JTAG 无冲突但需核对 IO_MUX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO34**（ADC1_CH6 / RTC GPIO（仅输入））：仅输入，无内部上下拉，不能作输出；外部需下拉/驱动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO33** 支持 ADC1_CH5 / TOUCH8 / RTC GPIO / XTAL_32K_P；边界条件：ADC1 通道，模拟输入范围 0–VDD33（约 3.3V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO17 | UART2 TXD / RTC GPIO | 与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO35 | ADC1_CH7 / RTC GPIO（仅输入） | 仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO14 | ADC2_CH6 / TOUCH6 / JTAG MTMS / HSPI CLK | 上电默认电平影响启动日志；外接高电平可能进入 JTAG 状态 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO39 | ADC1_CH3 / RTC GPIO（仅输入） | 仅输入；外部信号不可超过 VDD33+0.3V | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO6–GPIO11 | SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部） | WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO2 | ADC2_CH2 / TOUCH2 / strapping / 板载 LED（DevKitC） | strapping 引脚，上电需为低/高有效电平；启动日志会打印模式 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO17
```

## 使用与核验建议

本表用于 ESP32 classic 的「GPIO17」核对：先确认供电/共地与 ESP32-WROOM-32E 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：与 GPIO16 成对用于 UART2；接 USB-TTL 时注意交叉 TX/RX。
- 边界条件：仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO17」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO17」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-007](./r01-esp32-classic-pinout-007.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO22（ESP32-PICO-D4](./r01-esp32-classic-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROVER-E · R0](./r01-esp32-classic-pinout-006.md)
