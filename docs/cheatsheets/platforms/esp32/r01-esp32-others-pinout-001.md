---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23（ESP32-C2）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23；适用 ESP32-C2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23（ESP32-C2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO18–GPIO23**：复用/功能为 SPI/通用 GPIO（按封装）；电气与使用约束：不同封装引出不同，画板前核对模组 pinout。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO14 / GPIO15**（UART / 通用（按型号））：UART0 引脚在 C2/C5/C61/H2/P4 上不同，以型号 pin definitions 为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **C5 双频 Wi-Fi 6** 支持 ESP32-C5：Wi-Fi 6 2.4/5GHz + BLE，RISC-V，GPIO 按封装；边界条件：5GHz 射频/天线设计；双频共存；早期文档/SDK 版本需核对官方最新版；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（ESP32-C2/C5/C61/H2/P4）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（ESP32-C2/C5/C61/H2/P4）**（12-bit SAR ADC（通道数与通道映射按型号数据手册））：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO9** 支持 BOOT / strapping（C2/C5 等）；边界条件：拉低进入下载模式；具体按型号文档；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **C61 Wi-Fi 6 精简**：复用/功能为 ESP32-C61：Wi-Fi 6 + BLE，RISC-V，GPIO/外设按 datasheet；电气与使用约束：与 C6/C5 差异：外设/引脚/内存按型号；查 IDF Supported Targets。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（ESP32-C2/C5/C61/H2/P4）**（UART TX=GPIO16、RX=GPIO17；I2C SDA=GPIO4、SCL=GPIO5；SPI MOSI=GPIO6、SCK=GPIO2）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ESP32-C2/C5/C61/H2/P4）** 支持 RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO0**：复用/功能为 strapping / BOOT / ADC（按型号）；电气与使用约束：C2/C5/C61/H2/P4 的 GPIO0 功能不同，下载模式引脚以对应型号 Datasheet 为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **MIPI-DSI / CSI（P4）**（显示/摄像头差分接口）：P4 专用；差分对 100Ω 阻抗、等长、少过孔；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电气与驱动能力（ESP32-C2/C5/C61/H2/P4）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO18–GPIO23 | SPI/通用 GPIO（按封装） | 不同封装引出不同，画板前核对模组 pinout | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO14 / GPIO15 | UART / 通用（按型号） | UART0 引脚在 C2/C5/C61/H2/P4 上不同，以型号 pin definitions 为准 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| C5 双频 Wi-Fi 6 | ESP32-C5：Wi-Fi 6 2.4/5GHz + BLE，RISC-V，GPIO 按封装 | 5GHz 射频/天线设计；双频共存；早期文档/SDK 版本需核对官方最新版 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ESP32-C2/C5/C61/H2/P4） | VDD/GND/VDDA/IO 电压域与去耦 | 3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-C2/C5/C61/H2/P4） | 12-bit SAR ADC（通道数与通道映射按型号数据手册） | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | BOOT / strapping（C2/C5 等） | 拉低进入下载模式；具体按型号文档 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GPIO18–GPIO23
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C2/C5/C61/H2/P4 的「GPIO18–GPIO23」往往牵涉时钟、复用与电平三处约束，ESP32-C2 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：不同封装引出不同，画板前核对模组 pinout。
- 边界条件：UART0 引脚在 C2/C5/C61/H2/P4 上不同，以型号 pin definitions 为准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO18–GPIO23」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO18–GPIO23」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-others-pinout-013](./r01-esp32-others-pinout-013.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI (FSPI/HSPI/V](./r01-esp32-others-periph-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5 · R](./r01-esp32-others-pinout-002.md)
