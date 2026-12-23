---
title: "ESP32-C6 引脚映射速查表：ADC/模拟输入（ESP32-C6）（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 引脚映射速查表：ADC/模拟输入（ESP32-C6）；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：ADC/模拟输入（ESP32-C6）（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入（ESP32-C6）**：复用/功能为 12-bit SAR ADC1(7 通道：GPIO0–GPIO6)，无 DAC；USB Serial/JTAG（GPIO12/13）；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO1**（ADC1_CH1 / LP_GPIO）：低功耗 ADC 可用；外部高阻抗信号源加缓冲；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO9** 支持 BOOT / strapping；边界条件：拉低复位进入下载模式；板载 BOOT 按键；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO13**：复用/功能为 USB Serial/JTAG D+；电气与使用约束：USB D+；USB 枚举需 3.3V 与正确走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO11**（通用 GPIO）：外接 5V 模块需电平转换；避免与 strapping 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO16** 支持 U0TXD；边界条件：UART0 默认 TX；日志/烧录串口；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（ESP32-C6）**：复用/功能为 3.3V 逻辑，GPIO 非 5V 容忍；LP GPIO0–GPIO7；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO3**（ADC1_CH3 / LP_GPIO）：LP GPIO；可用作深睡唤醒源；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO10** 支持通用 GPIO / PWM 常用；边界条件：可用于 LEDC 输出；驱动 LED 串电阻；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO21**：复用/功能为 SPI CS / 通用 GPIO；电气与使用约束：片选；上电默认高阻，外接上拉可防误选。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO6**（ADC1_CH6 / LP_GPIO / I2C SDA 常用）：I2C 常用 SDA；4.7kΩ 上拉到 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（ESP32-C6）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC/模拟输入（ESP32-C6） | 12-bit SAR ADC1(7 通道：GPIO0–GPIO6)，无 DAC；USB Serial/JTAG（GPIO12/13） | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO1 | ADC1_CH1 / LP_GPIO | 低功耗 ADC 可用；外部高阻抗信号源加缓冲 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | BOOT / strapping | 拉低复位进入下载模式；板载 BOOT 按键 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO13 | USB Serial/JTAG D+ | USB D+；USB 枚举需 3.3V 与正确走线 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO11 | 通用 GPIO | 外接 5V 模块需电平转换；避免与 strapping 冲突 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO16 | U0TXD | UART0 默认 TX；日志/烧录串口 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |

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
// 备注：ADC/模拟输入（ESP32-C6）
```

## 使用与核验建议

排查 ESP32-C6 的「ADC/模拟输入（ESP32-C6）」问题时，先对照本表确认 ESP32-C6-DevKitM-1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：低功耗 ADC 可用；外部高阻抗信号源加缓冲。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ADC/模拟输入（ESP32-C6）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/模拟输入（ESP32-C6）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-c6-pinout-012](./r01-esp32-c6-pinout-012.md)

---

**上一篇**：[ESP32-C6 引脚映射速查表：电气与驱动能力（ESP32-C6）（ESP32-C6-DevK](./r01-esp32-c6-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：GPIO13（ESP32-C6-MINI-1](./r01-esp32-c6-pinout-004.md)
