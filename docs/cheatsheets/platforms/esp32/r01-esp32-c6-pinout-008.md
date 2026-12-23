---
title: "ESP32-C6 引脚映射速查表：GPIO17（ESP32-C6-MINI-1）"
description: "ESP32-C6 引脚映射速查表：GPIO17；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：GPIO17（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO17**：复用/功能为 U0RXD；电气与使用约束：UART0 默认 RX；接 USB-TTL TX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO12**（USB Serial/JTAG D）：USB D-；使用 USB 时不要作普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO11** 支持通用 GPIO；边界条件：外接 5V 模块需电平转换；避免与 strapping 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO20**：复用/功能为 SPI MISO / 通用 GPIO；电气与使用约束：SPI 主入从出。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO13**（USB Serial/JTAG D+）：USB D+；USB 枚举需 3.3V 与正确走线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO5** 支持 ADC1_CH5 / LP_GPIO / MTDI；边界条件：LP GPIO；注意 3.3V 逻辑；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（ESP32-C6）**：复用/功能为 GPIO9 / GPIO12/13（USB Serial/JTAG）；电气与使用约束：记录 ESP32-C6 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO22 / GPIO23**（通用 GPIO / 外设复用（按型号模组））：部分模组未引出，PCB 设计前核对模组 pin definitions；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO6** 支持 ADC1_CH6 / LP_GPIO / I2C SDA 常用；边界条件：I2C 常用 SDA；4.7kΩ 上拉到 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO8**：复用/功能为 strapping（下载/启动模式）；电气与使用约束：strapping 引脚，上电电平影响启动；外部 10k 上下拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO19**（SPI MOSI / 通用 GPIO）：SPI 主出从入；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO9** 支持 BOOT / strapping；边界条件：拉低复位进入下载模式；板载 BOOT 按键；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO17 | U0RXD | UART0 默认 RX；接 USB-TTL TX | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO12 | USB Serial/JTAG D- | USB D-；使用 USB 时不要作普通 IO | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO11 | 通用 GPIO | 外接 5V 模块需电平转换；避免与 strapping 冲突 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO20 | SPI MISO / 通用 GPIO | SPI 主入从出 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO13 | USB Serial/JTAG D+ | USB D+；USB 枚举需 3.3V 与正确走线 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | ADC1_CH5 / LP_GPIO / MTDI | LP GPIO；注意 3.3V 逻辑 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-C6 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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

在 ESP32-C6-MINI-1 上落实「GPIO17」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：UART0 默认 RX；接 USB-TTL TX。
- 边界条件：USB D-；使用 USB 时不要作普通 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「GPIO17」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO17」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- ESP32-C6 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-c6-pinout-009](./r01-esp32-c6-pinout-009.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：GPIO8（ESP32-C6-DevKitM-1 ·](./r01-esp32-c6-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：电气与驱动能力（ESP32-C6）（ESP32-C6-WROO](./r01-esp32-c6-pinout-009.md)
