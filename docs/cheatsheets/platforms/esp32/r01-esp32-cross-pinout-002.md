---
title: "ESP32 家族跨型号引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号）；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（ESP32 家族跨型号）**：复用/功能为 Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB**（S2/S3 USB OTG；C3/C6 USB Serial/JTAG；classic 无原生 USB）：USB 烧录/日志方案随型号变化；驱动与 udev 规则不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **USB 对照** 支持 classic 无原生 USB；S2/S3 USB OTG（GPIO19/20）；C3 USB Serial/JTAG（GPIO18/19）；C6 GPIO12/13；边界条件：USB 引脚/驱动/烧录端口随型号变化；C3/C6 常为 /dev/ttyACM0；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO8**：复用/功能为 S3 I2C SDA 常用；C3/C6 strapping；电气与使用约束：S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO21 / GPIO22**（ESP32 classic I2C SDA/SCL；S3 上 GPIO21 仍可用但非默认）：跨代迁移建议用 Kconfig/宏定义集中管理 I2C 引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **RTC/时钟对照** 支持 classic/S2/S3 支持外部 32.768k 晶振；C3/C6 内部/外部时钟选项按型号；边界条件：深睡计时精度/唤醒时间依赖 32k 时钟；外部晶振引脚占用需查 datasheet；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（ESP32 家族跨型号）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4；全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；按 Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **UART0 对照**（classic GPIO1/3；S3 GPIO43/44；C3 GPIO20/21；C6 GPIO16/17；P4 按 datasheet）：日志/烧录串口引脚不同；改板同步丝印/测试点/夹具；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗域** 支持 classic/S2/S3 RTC GPIO；C3/C6 LP_GPIO/LP 核；边界条件：低功耗唤醒源与 API 不同（RTC GPIO vs LP GPIO/GPIO wakeup）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（ESP32 家族跨型号）**：复用/功能为 GPIO0/GPIO9 / JTAG/USB Serial-JTAG；电气与使用约束：记录 ESP32 家族跨型号下载/调试引脚、电平与工具链（ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Touch/PWM 外设对照**（classic/S2/S3 触摸；C3/C6 无触摸；LEDC 通道数 classic 16 / S3 8 / C3 6 / C6 6）：外设矩阵按型号变化；迁移前用官方选型表/IDF Supported Targets 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Strapping 对照** 支持 classic GPIO0/2/12/15；S2 GPIO0/46 等；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15；边界条件：迁移前建立 strapping 检查表；外接上拉/下拉/模块不能破坏启动模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（ESP32 家族跨型号） | Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| USB | S2/S3 USB OTG；C3/C6 USB Serial/JTAG；classic 无原生 USB | USB 烧录/日志方案随型号变化；驱动与 udev 规则不同 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| USB 对照 | classic 无原生 USB；S2/S3 USB OTG（GPIO19/20）；C3 USB Serial/JTAG（GPIO18/19）；C6 GPIO12/13 | USB 引脚/驱动/烧录端口随型号变化；C3/C6 常为 /dev/ttyACM0 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO8 | S3 I2C SDA 常用；C3/C6 strapping | S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO21 / GPIO22 | ESP32 classic I2C SDA/SCL；S3 上 GPIO21 仍可用但非默认 | 跨代迁移建议用 Kconfig/宏定义集中管理 I2C 引脚 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| RTC/时钟对照 | classic/S2/S3 支持外部 32.768k 晶振；C3/C6 内部/外部时钟选项按型号 | 深睡计时精度/唤醒时间依赖 32k 时钟；外部晶振引脚占用需查 datasheet | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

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
// 备注：Flash/PSRAM/存储占用（ESP32 家族跨型号）
```

## 使用与核验建议

排查 ESP32 家族跨型号的「Flash/PSRAM/存储占用（ESP32 家族跨型号）」问题时，先对照本表确认 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：USB 烧录/日志方案随型号变化；驱动与 udev 规则不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（ESP32 家族跨型号）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（ESP32 家族跨型号）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32 家族跨型号引脚映射速查表：GPIO0（ESP32 classic / S2 / S](./r01-esp32-cross-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：ADC 通道（ESP32 classic / S2 /](./r01-esp32-cross-pinout-003.md)
