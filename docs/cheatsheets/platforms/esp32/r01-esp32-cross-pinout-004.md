---
title: "ESP32 家族跨型号引脚映射速查表：调试接口对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：调试接口对照；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号引脚映射速查表：调试接口对照（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试接口对照**：复用/功能为 classic JTAG GPIO12–15；S3 JTAG GPIO39–42 或 USB-JTAG；C3/C6 USB Serial-JTAG；OpenOCD target 不同；电气与使用约束：调试器接线/驱动/OpenOCD 配置随型号；JTAG 引脚可复用但需规划。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗/唤醒（ESP32 家族跨型号）**（全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **RTC/时钟对照** 支持 classic/S2/S3 支持外部 32.768k 晶振；C3/C6 内部/外部时钟选项按型号；边界条件：深睡计时精度/唤醒时间依赖 32k 时钟；外部晶振引脚占用需查 datasheet；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（ESP32 家族跨型号）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO43 / GPIO44**（S3 UART0 TX/RX；ESP32 classic 为 GPIO1/GPIO3）：UART0 默认引脚不同；改板时同步更新串口丝印与测试点；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **无线协议对照** 支持 classic Wi-Fi+BTC/BLE；S2 Wi-Fi only；S3 Wi-Fi+BLE；C3 Wi-Fi+BLE；C6 Wi-Fi6+BLE+802.15.4；H2 BLE+802.15.4；P4 无无线；边界条件：按协议选型；Classic 蓝牙仅 classic；Matter/Thread 选 C6/H2；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC 通道**：复用/功能为 classic ADC1/ADC2 + DAC；S3 ADC1/ADC2 无 DAC；C3/C6 仅 ADC1；电气与使用约束：从 classic 迁到 C3/C6 时 DAC 模拟输出需外置 PWM/RC 或 I2C DAC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（ESP32 家族跨型号）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Touch/PWM 外设对照** 支持 classic/S2/S3 触摸；C3/C6 无触摸；LEDC 通道数 classic 16 / S3 8 / C3 6 / C6 6；边界条件：外设矩阵按型号变化；迁移前用官方选型表/IDF Supported Targets 核对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Flash/PSRAM 占用**：复用/功能为 classic GPIO6–11；S3 GPIO26–32（Octal PSRAM 33–37）；其他型号按模组 datasheet；电气与使用约束：模组引脚禁止外接；N16R8 等 Octal 模组占用更多 GPIO；迁移前查模组型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO0**（ESP32/S2/S3 strapping；C3/C6 等为普通/ADC）：跨型号迁移时最先检查：strapping 定义与 BOOT 按键位置不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗域对照** 支持 classic/S2/S3 RTC GPIO（0–21 部分）；C3 RTC GPIO0–5；C6 LP GPIO0–7 + LP 核；边界条件：深睡唤醒源/保持 GPIO/电流随型号不同；唤醒 API 与配置需重写；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 调试接口对照 | classic JTAG GPIO12–15；S3 JTAG GPIO39–42 或 USB-JTAG；C3/C6 USB Serial-JTAG；OpenOCD target 不同 | 调试器接线/驱动/OpenOCD 配置随型号；JTAG 引脚可复用但需规划 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32 家族跨型号） | 全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| RTC/时钟对照 | classic/S2/S3 支持外部 32.768k 晶振；C3/C6 内部/外部时钟选项按型号 | 深睡计时精度/唤醒时间依赖 32k 时钟；外部晶振引脚占用需查 datasheet | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ESP32 家族跨型号） | VDD/GND/VDDA/IO 电压域与去耦 | 全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO43 / GPIO44 | S3 UART0 TX/RX；ESP32 classic 为 GPIO1/GPIO3 | UART0 默认引脚不同；改板时同步更新串口丝印与测试点 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 无线协议对照 | classic Wi-Fi+BTC/BLE；S2 Wi-Fi only；S3 Wi-Fi+BLE；C3 Wi-Fi+BLE；C6 Wi-Fi6+BLE+802.15.4；H2 BLE+802.15.4；P4 无无线 | 按协议选型；Classic 蓝牙仅 classic；Matter/Thread 选 C6/H2 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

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
// 备注：调试接口对照
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 家族跨型号的「调试接口对照」往往牵涉时钟、复用与电平三处约束，ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：调试器接线/驱动/OpenOCD 配置随型号；JTAG 引脚可复用但需规划。
- 边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「调试接口对照」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试接口对照」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32 家族跨型号引脚映射速查表：ADC 通道（ESP32 classic / S2 /](./r01-esp32-cross-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：RF 天线/模组对照（ESP32 classic / S](./r01-esp32-cross-pinout-005.md)
