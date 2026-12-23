---
title: "ESP32 classic 引脚映射速查表：GPIO16（ESP32-WROVER-E）"
description: "ESP32 classic 引脚映射速查表：GPIO16；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 classic 引脚映射速查表：GPIO16（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO16**：复用/功能为 UART2 RXD / RTC GPIO；电气与使用约束：常用于第二个串口；DevKit 上有一路 U2RXD 丝印。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO5**（ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS）：strapping 之外可作普通 IO；上电电平由内部/外部决定；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO15** 支持 ADC2_CH3 / XTAL_32K_P / JTAG MTDO / strapping；边界条件：strapping 引脚，需核对启动模式与日志输出；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO25**：复用/功能为 DAC1 / ADC2_CH8 / RTC GPIO；电气与使用约束：8-bit DAC 输出；高阻负载外接运放缓冲。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **3V3 / VIN / GND**（电源与地）：3V3 来自板载 LDO（典型 600mA）；外设大电流从 5V/VIN 取电并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **EN** 支持芯片使能（高有效，内部/外部上拉）；边界条件：复位引脚，外部 10k 上拉 + 100nF 到地；拉低复位；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO1**：复用/功能为 U0TXD / CLK_OUT3；电气与使用约束：默认下载/日志串口 TX；烧录时不要外接强驱动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO22**（I2C1 SCL（默认））：与 GPIO21 配套；线与电容过大时需降低速率；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **下载与调试接口（ESP32 classic）** 支持 GPIO0 / GPIO12–15（JTAG）；边界条件：记录 ESP32 classic 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO0**：复用/功能为 ADC2_CH1 / TOUCH1 / XTAL_32K_P / strapping (BOOT)；电气与使用约束：上电时拉低进入下载模式；外部 10k 上拉，避免被外设强拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO23**（VSPI MOSI / HSPI MOSI）：SPI 主出从入；注意和 Flash 引脚 GPIO6–11 区分；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO32** 支持 ADC1_CH4 / TOUCH9 / RTC GPIO / XTAL_32K_N；边界条件：ADC1 可用 Wi-Fi 同时采样；外接 32.768kHz 晶振时占用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO16 | UART2 RXD / RTC GPIO | 常用于第二个串口；DevKit 上有一路 U2RXD 丝印 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | ADC2_CH3 / TOUCH3 / VSPI CS / 默认 SPI SS | strapping 之外可作普通 IO；上电电平由内部/外部决定 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO15 | ADC2_CH3 / XTAL_32K_P / JTAG MTDO / strapping | strapping 引脚，需核对启动模式与日志输出 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| GPIO25 | DAC1 / ADC2_CH8 / RTC GPIO | 8-bit DAC 输出；高阻负载外接运放缓冲 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| 3V3 / VIN / GND | 电源与地 | 3V3 来自板载 LDO（典型 600mA）；外设大电流从 5V/VIN 取电并共地 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |
| EN | 芯片使能（高有效，内部/外部上拉） | 复位引脚，外部 10k 上拉 + 100nF 到地；拉低复位 | 按 ESP32 classic 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO16
```

## 使用与核验建议

排查 ESP32 classic 的「GPIO16」问题时，先对照本表确认 ESP32-WROVER-E 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：常用于第二个串口；DevKit 上有一路 U2RXD 丝印。
- 边界条件：strapping 之外可作普通 IO；上电电平由内部/外部决定。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO16」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO16」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-classic-pinout-005](./r01-esp32-classic-pinout-005.md)

---

**上一篇**：[ESP32 classic 引脚映射速查表：GPIO21（ESP32-WROOM-32E · R](./r01-esp32-classic-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 引脚映射速查表：GPIO22（ESP32-DevKitC V4](./r01-esp32-classic-pinout-011.md)
