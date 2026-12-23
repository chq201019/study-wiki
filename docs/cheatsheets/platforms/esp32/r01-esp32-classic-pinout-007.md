---
title: "ESP32 classic 引脚映射速查表：引脚分配与 strapping 检查（ESP32 classic）（ESP32-DevKitC V4）"
description: "ESP32 classic 引脚映射速查表：引脚分配与 strapping 检查（ESP32 classic）；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：引脚分配与 strapping 检查（ESP32 classic）（ESP32-DevKitC V4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（ESP32 classic）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-WROOM-32E；3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；按 Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO6–GPIO11**（SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部））：WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO23** 支持 VSPI MOSI / HSPI MOSI；边界条件：SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO35**：复用/功能为 ADC1_CH7 / RTC GPIO（仅输入）；电气与使用约束：仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（ESP32 classic）**（3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（ESP32 classic）** 支持 4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO4**：复用/功能为 ADC2_CH0 / TOUCH0 / I2C SDA（常用）；电气与使用约束：ADC2 与 Wi-Fi 共用，Wi-Fi 工作时做模拟采样可能冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（ESP32 classic）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO12** 支持 ADC2_CH5 / TOUCH4 / JTAG MTDI / strapping (VDD_SDIO)；边界条件：strapping 决定 Flash 电压 1.8V/3.3V，误拉高可能让 3.3V Flash 不工作；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO2**：复用/功能为 ADC2_CH2 / TOUCH2 / strapping / 板载 LED（DevKitC）；电气与使用约束：strapping 引脚，上电需为低/高有效电平；启动日志会打印模式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO22**（I2C1 SCL（默认））：与 GPIO21 配套；线与电容过大时需降低速率；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO5** 支持 ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS；边界条件：strapping 之外可作普通 IO；上电电平由内部/外部决定；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（ESP32 classic） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32-WROOM-32E；3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；按 Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO6–GPIO11 | SPI Flash（SCK/SDI/SDO/CS/CLK 等，模组内部） | WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO23 | VSPI MOSI / HSPI MOSI | SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO35 | ADC1_CH7 / RTC GPIO（仅输入） | 仅输入且无内部上下拉；WROOM 模组上部分引脚被占用需核原理图 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32 classic） | 3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ESP32 classic） | 4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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
// 备注：引脚分配与 strapping 检查（ESP32 classic）
```

## 使用与核验建议

在 ESP32-DevKitC V4 上落实「引脚分配与 strapping 检查（ESP32 classic）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：适用 ESP32-WROOM-32E；3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；按 Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：WROOM/WROVER 上被 Flash/PSRAM 占用，禁止外接；具体以模组数据手册为准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（ESP32 classic）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（ESP32 classic）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-011](./r01-esp32-classic-pinout-011.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROVER-E · R0](./r01-esp32-classic-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO32（ESP32-PICO-D4](./r01-esp32-classic-pinout-008.md)
