---
title: "ESP32 家族跨型号引脚映射速查表：ADC 通道（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：ADC 通道；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 家族跨型号引脚映射速查表：ADC 通道（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 通道**：复用/功能为 classic ADC1/ADC2 + DAC；S3 ADC1/ADC2 无 DAC；C3/C6 仅 ADC1；电气与使用约束：从 classic 迁到 C3/C6 时 DAC 模拟输出需外置 PWM/RC 或 I2C DAC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO8**（S3 I2C SDA 常用；C3/C6 strapping）：S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UART0 对照** 支持 classic GPIO1/3；S3 GPIO43/44；C3 GPIO20/21；C6 GPIO16/17；P4 按 datasheet；边界条件：日志/烧录串口引脚不同；改板同步丝印/测试点/夹具；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Wi-Fi/BLE/802.15.4**：复用/功能为 classic Wi-Fi+BTC/BLE；S2 仅 Wi-Fi；S3 Wi-Fi+BLE；C6 Wi-Fi 6+BLE+802.15.4；H2 BLE+802.15.4；电气与使用约束：按无线协议选择型号；不要假设所有 ESP32 都有蓝牙或 Wi-Fi。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/DAC 对照**（classic ADC1/ADC2+DAC；S2 ADC+DAC；S3 ADC1/ADC2 无 DAC；C3 仅 ADC1(5ch)；C6 ADC1(7ch)；P4 ADC）：ADC2 与 Wi-Fi 共用约束（classic）；DAC 仅 classic/S2；迁移时改外置 DAC/PWM；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（ESP32 家族跨型号）** 支持 12-bit SAR ADC；部分型号有 DAC（classic/S2）；部分型号有 USB OTG/Serial-JTAG；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试接口对照**：复用/功能为 classic JTAG GPIO12–15；S3 JTAG GPIO39–42 或 USB-JTAG；C3/C6 USB Serial-JTAG；OpenOCD target 不同；电气与使用约束：调试器接线/驱动/OpenOCD 配置随型号；JTAG 引脚可复用但需规划。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **IDF target 与分区**（idf.py set-target esp32/esp32s2/esp32s3/esp32c3/esp32c6；分区表/bootloader 偏移不同）：切换 target 需 fullclean；Flash/PSRAM 配置、分区表与镜像偏移按目标生成；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（ESP32 家族跨型号）** 支持 Xtensa LX6/LX7 与 RISC-V 32-bit 混合的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO0**：复用/功能为 ESP32/S2/S3 strapping；C3/C6 等为普通/ADC；电气与使用约束：跨型号迁移时最先检查：strapping 定义与 BOOT 按键位置不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（ESP32 家族跨型号）**（GPIO0/GPIO9 / JTAG/USB Serial-JTAG）：记录 ESP32 家族跨型号下载/调试引脚、电平与工具链（ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（ESP32 家族跨型号）** 支持全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC 通道 | classic ADC1/ADC2 + DAC；S3 ADC1/ADC2 无 DAC；C3/C6 仅 ADC1 | 从 classic 迁到 C3/C6 时 DAC 模拟输出需外置 PWM/RC 或 I2C DAC | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| GPIO8 | S3 I2C SDA 常用；C3/C6 strapping | S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| UART0 对照 | classic GPIO1/3；S3 GPIO43/44；C3 GPIO20/21；C6 GPIO16/17；P4 按 datasheet | 日志/烧录串口引脚不同；改板同步丝印/测试点/夹具 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| Wi-Fi/BLE/802.15.4 | classic Wi-Fi+BTC/BLE；S2 仅 Wi-Fi；S3 Wi-Fi+BLE；C6 Wi-Fi 6+BLE+802.15.4；H2 BLE+802.15.4 | 按无线协议选择型号；不要假设所有 ESP32 都有蓝牙或 Wi-Fi | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| ADC/DAC 对照 | classic ADC1/ADC2+DAC；S2 ADC+DAC；S3 ADC1/ADC2 无 DAC；C3 仅 ADC1(5ch)；C6 ADC1(7ch)；P4 ADC | ADC2 与 Wi-Fi 共用约束（classic）；DAC 仅 classic/S2；迁移时改外置 DAC/PWM | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32 家族跨型号） | 12-bit SAR ADC；部分型号有 DAC（classic/S2）；部分型号有 USB OTG/Serial-JTAG | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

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
// 备注：ADC 通道
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32 家族跨型号「ADC 通道」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：从 classic 迁到 C3/C6 时 DAC 模拟输出需外置 PWM/RC 或 I2C DAC。
- 边界条件：S3→C3 迁移时 GPIO8 变成 strapping，外接上拉/下拉要重新核对。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ADC 通道」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 通道」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-cross-pinout-006](./r01-esp32-cross-pinout-006.md)

---

**上一篇**：[ESP32 家族跨型号引脚映射速查表：Flash/PSRAM/存储占用（ESP32 家族跨型号](./r01-esp32-cross-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：调试接口对照（ESP32 classic / S2 /](./r01-esp32-cross-pinout-004.md)
