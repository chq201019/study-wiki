---
title: "ESP32 家族跨型号引脚映射速查表：GPIO0（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：GPIO0；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号引脚映射速查表：GPIO0（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO0**：复用/功能为 ESP32/S2/S3 strapping；C3/C6 等为普通/ADC；电气与使用约束：跨型号迁移时最先检查：strapping 定义与 BOOT 按键位置不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **UART0 对照**（classic GPIO1/3；S3 GPIO43/44；C3 GPIO20/21；C6 GPIO16/17；P4 按 datasheet）：日志/烧录串口引脚不同；改板同步丝印/测试点/夹具；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO19 / GPIO20** 支持 S2/S3 USB D-/D+；C3 USB D-/D+ 在 GPIO18/19；边界条件：USB 引脚映射每代不同，迁移时改原理图与引脚宏；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（ESP32 家族跨型号）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4；全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；按 Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Wi-Fi/BLE/802.15.4**（classic Wi-Fi+BTC/BLE；S2 仅 Wi-Fi；S3 Wi-Fi+BLE；C6 Wi-Fi 6+BLE+802.15.4；H2 BLE+802.15.4）：按无线协议选择型号；不要假设所有 ESP32 都有蓝牙或 Wi-Fi；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（ESP32 家族跨型号）** 支持 Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC 通道**：复用/功能为 classic ADC1/ADC2 + DAC；S3 ADC1/ADC2 无 DAC；C3/C6 仅 ADC1；电气与使用约束：从 classic 迁到 C3/C6 时 DAC 模拟输出需外置 PWM/RC 或 I2C DAC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗域对照**（classic/S2/S3 RTC GPIO（0–21 部分）；C3 RTC GPIO0–5；C6 LP GPIO0–7 + LP 核）：深睡唤醒源/保持 GPIO/电流随型号不同；唤醒 API 与配置需重写；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **RF 天线/模组对照** 支持 WROOM/WROVER/MINI/PICO/裸片；PCB 天线净空、IPEX、模组尺寸/认证不同；边界条件：跨型号迁移通常需改 PCB；直接替换模组前核对封装/引脚/射频认证；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO8**：复用/功能为 S3 I2C SDA 常用；C3/C6 strapping；电气与使用约束：S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗域**（classic/S2/S3 RTC GPIO；C3/C6 LP_GPIO/LP 核）：低功耗唤醒源与 API 不同（RTC GPIO vs LP GPIO/GPIO wakeup）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO26–GPIO37** 支持 S3 Flash/PSRAM 占用；classic Flash 为 GPIO6–11；边界条件：N16R8 等 Octal PSRAM 模组占用更多引脚，迁移前核对模组型号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO0 | ESP32/S2/S3 strapping；C3/C6 等为普通/ADC | 跨型号迁移时最先检查：strapping 定义与 BOOT 按键位置不同 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| UART0 对照 | classic GPIO1/3；S3 GPIO43/44；C3 GPIO20/21；C6 GPIO16/17；P4 按 datasheet | 日志/烧录串口引脚不同；改板同步丝印/测试点/夹具 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO19 / GPIO20 | S2/S3 USB D-/D+；C3 USB D-/D+ 在 GPIO18/19 | USB 引脚映射每代不同，迁移时改原理图与引脚宏 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ESP32 家族跨型号） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4；全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；按 Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| Wi-Fi/BLE/802.15.4 | classic Wi-Fi+BTC/BLE；S2 仅 Wi-Fi；S3 Wi-Fi+BLE；C6 Wi-Fi 6+BLE+802.15.4；H2 BLE+802.15.4 | 按无线协议选择型号；不要假设所有 ESP32 都有蓝牙或 Wi-Fi | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ESP32 家族跨型号） | Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO0
```

## 使用与核验建议

用于 ESP32 家族跨型号项目评审时，可按「GPIO0」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：跨型号迁移时最先检查：strapping 定义与 BOOT 按键位置不同。
- 边界条件：日志/烧录串口引脚不同；改板同步丝印/测试点/夹具。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO0」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO0」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-cross-pinout-002](./r01-esp32-cross-pinout-002.md)

---

**上一篇**：[ESP32 家族跨型号外设/寄存器速查表：SYSTIMER / TIMG（ESP32 clas](./r01-esp32-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号](./r01-esp32-cross-pinout-002.md)
