---
title: "ESP32-C3 引脚映射速查表：GPIO2（ESP32-C3-MINI-1）"
description: "ESP32-C3 引脚映射速查表：GPIO2；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：GPIO2（ESP32-C3-MINI-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO2**：复用/功能为 ADC1_CH2 / FSPIQ / strapping；电气与使用约束：strapping 引脚，上电电平需符合启动模式要求。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（ESP32-C3）**（12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19））：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（ESP32-C3）** 支持 3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO3**：复用/功能为 ADC1_CH3 / FSPIHD；电气与使用约束：通用 ADC1；外部 5V 模块需电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO0–GPIO5**（RTC GPIO / ADC1 通道 0–4）：仅 5 个 ADC1 通道；没有 ADC2/DAC；低功耗唤醒用 RTC GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO6** 支持 FSPICLK / SPI SCK；边界条件：SPI 时钟；连接屏/Flash 时保持短走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（ESP32-C3）**：复用/功能为 GPIO9 / GPIO18/19（USB Serial/JTAG）；电气与使用约束：记录 ESP32-C3 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash/PSRAM/存储占用（ESP32-C3）**（4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO8** 支持 FSPICS0 / strapping（下载/日志）/ 板载 LED 部分板；边界条件：strapping 引脚，上电需为低进入下载模式？以 C3 Datasheet 为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（ESP32-C3）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO18**（USB D- / USB Serial/JTAG）：USB Serial/JTAG D-；直接用 USB 烧录/日志时不要外接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO10** 支持通用 GPIO / SPI CS 自定义；边界条件：可用于片选；上电默认高阻；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO2 | ADC1_CH2 / FSPIQ / strapping | strapping 引脚，上电电平需符合启动模式要求 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-C3） | 12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19） | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32-C3） | 3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO3 | ADC1_CH3 / FSPIHD | 通用 ADC1；外部 5V 模块需电平转换 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO0–GPIO5 | RTC GPIO / ADC1 通道 0–4 | 仅 5 个 ADC1 通道；没有 ADC2/DAC；低功耗唤醒用 RTC GPIO | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO6 | FSPICLK / SPI SCK | SPI 时钟；连接屏/Flash 时保持短走线 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-C3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GPIO2
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C3 的「GPIO2」往往牵涉时钟、复用与电平三处约束，ESP32-C3-MINI-1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：strapping 引脚，上电电平需符合启动模式要求。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-c3-pinout-010](./r01-esp32-c3-pinout-010.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：EN / 3V3 / 5V / GND（ESP32-C3-Su](./r01-esp32-c3-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：GPIO21（ESP32-C3-WROOM-02 ·](./r01-esp32-c3-pinout-009.md)
