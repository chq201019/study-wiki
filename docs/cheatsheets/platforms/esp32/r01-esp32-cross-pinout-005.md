---
title: "ESP32 家族跨型号引脚映射速查表：RF 天线/模组对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：RF 天线/模组对照；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 家族跨型号引脚映射速查表：RF 天线/模组对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RF 天线/模组对照**：复用/功能为 WROOM/WROVER/MINI/PICO/裸片；PCB 天线净空、IPEX、模组尺寸/认证不同；电气与使用约束：跨型号迁移通常需改 PCB；直接替换模组前核对封装/引脚/射频认证。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO21 / GPIO22**（ESP32 classic I2C SDA/SCL；S3 上 GPIO21 仍可用但非默认）：跨代迁移建议用 Kconfig/宏定义集中管理 I2C 引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO19 / GPIO20** 支持 S2/S3 USB D-/D+；C3 USB D-/D+ 在 GPIO18/19；边界条件：USB 引脚映射每代不同，迁移时改原理图与引脚宏；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（ESP32 家族跨型号）**：复用/功能为 12-bit SAR ADC；部分型号有 DAC（classic/S2）；部分型号有 USB OTG/Serial-JTAG；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO26–GPIO37**（S3 Flash/PSRAM 占用；classic Flash 为 GPIO6–11）：N16R8 等 Octal PSRAM 模组占用更多引脚，迁移前核对模组型号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM 占用** 支持 classic GPIO6–11；S3 GPIO26–32（Octal PSRAM 33–37）；其他型号按模组 datasheet；边界条件：模组引脚禁止外接；N16R8 等 Octal 模组占用更多 GPIO；迁移前查模组型号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Touch/PWM 外设对照**：复用/功能为 classic/S2/S3 触摸；C3/C6 无触摸；LEDC 通道数 classic 16 / S3 8 / C3 6 / C6 6；电气与使用约束：外设矩阵按型号变化；迁移前用官方选型表/IDF Supported Targets 核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **RTC/时钟对照**（classic/S2/S3 支持外部 32.768k 晶振；C3/C6 内部/外部时钟选项按型号）：深睡计时精度/唤醒时间依赖 32k 时钟；外部晶振引脚占用需查 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ESP32 家族跨型号）** 支持 Xtensa LX6/LX7 与 RISC-V 32-bit 混合的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB**：复用/功能为 S2/S3 USB OTG；C3/C6 USB Serial/JTAG；classic 无原生 USB；电气与使用约束：USB 烧录/日志方案随型号变化；驱动与 udev 规则不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗域对照**（classic/S2/S3 RTC GPIO（0–21 部分）；C3 RTC GPIO0–5；C6 LP GPIO0–7 + LP 核）：深睡唤醒源/保持 GPIO/电流随型号不同；唤醒 API 与配置需重写；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（ESP32 家族跨型号）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4；全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；按 Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RF 天线/模组对照 | WROOM/WROVER/MINI/PICO/裸片；PCB 天线净空、IPEX、模组尺寸/认证不同 | 跨型号迁移通常需改 PCB；直接替换模组前核对封装/引脚/射频认证 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO21 / GPIO22 | ESP32 classic I2C SDA/SCL；S3 上 GPIO21 仍可用但非默认 | 跨代迁移建议用 Kconfig/宏定义集中管理 I2C 引脚 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO19 / GPIO20 | S2/S3 USB D-/D+；C3 USB D-/D+ 在 GPIO18/19 | USB 引脚映射每代不同，迁移时改原理图与引脚宏 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32 家族跨型号） | 12-bit SAR ADC；部分型号有 DAC（classic/S2）；部分型号有 USB OTG/Serial-JTAG | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO26–GPIO37 | S3 Flash/PSRAM 占用；classic Flash 为 GPIO6–11 | N16R8 等 Octal PSRAM 模组占用更多引脚，迁移前核对模组型号 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM 占用 | classic GPIO6–11；S3 GPIO26–32（Octal PSRAM 33–37）；其他型号按模组 datasheet | 模组引脚禁止外接；N16R8 等 Octal 模组占用更多 GPIO；迁移前查模组型号 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：RF 天线/模组对照
```

## 使用与核验建议

本表用于 ESP32 家族跨型号的「RF 天线/模组对照」核对：先确认供电/共地与 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：跨型号迁移通常需改 PCB；直接替换模组前核对封装/引脚/射频认证。
- 边界条件：跨代迁移建议用 Kconfig/宏定义集中管理 I2C 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「RF 天线/模组对照」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RF 天线/模组对照」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-cross-pinout-004](./r01-esp32-cross-pinout-004.md)

---

**上一篇**：[ESP32 家族跨型号引脚映射速查表：调试接口对照（ESP32 classic / S2 /](./r01-esp32-cross-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：串口/总线默认引脚（ESP32 家族跨型号）（ESP32](./r01-esp32-cross-pinout-006.md)
