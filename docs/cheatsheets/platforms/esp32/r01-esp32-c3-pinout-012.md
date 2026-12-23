---
title: "ESP32-C3 引脚映射速查表：GPIO8（ESP32-C3-MINI-1）"
description: "ESP32-C3 引脚映射速查表：GPIO8；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 引脚映射速查表：GPIO8（ESP32-C3-MINI-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO8**：复用/功能为 FSPICS0 / strapping（下载/日志）/ 板载 LED 部分板；电气与使用约束：strapping 引脚，上电需为低进入下载模式？以 C3 Datasheet 为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗/唤醒（ESP32-C3）**（3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO10** 支持通用 GPIO / SPI CS 自定义；边界条件：可用于片选；上电默认高阻；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO19**：复用/功能为 USB D+ / USB Serial/JTAG；电气与使用约束：USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（ESP32-C3）**（RISC-V 单核 160 MHz（RV32IMC） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO18** 支持 USB D- / USB Serial/JTAG；边界条件：USB Serial/JTAG D-；直接用 USB 烧录/日志时不要外接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO21**：复用/功能为 U0TXD / RTC_GPIO；电气与使用约束：UART0 默认 TX；下载/日志串口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（ESP32-C3）**（12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19））：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO2 / GPIO8 / GPIO9** 支持 strapping 组合（启动模式/下载/日志）；边界条件：上电瞬间外部电路不得把 strapping 脚拉到错误电平；加 10k 上下拉并核对原理图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（ESP32-C3）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电气与驱动能力（ESP32-C3）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO18–GPIO21** 支持 USB Serial/JTAG 与 UART0；边界条件：USB 与 UART0 可同时使用；USB 主机需 3.3V 供电与复位电路；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO8 | FSPICS0 / strapping（下载/日志）/ 板载 LED 部分板 | strapping 引脚，上电需为低进入下载模式？以 C3 Datasheet 为准 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32-C3） | 3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO10 | 通用 GPIO / SPI CS 自定义 | 可用于片选；上电默认高阻 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO19 | USB D+ / USB Serial/JTAG | USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ESP32-C3） | RISC-V 单核 160 MHz（RV32IMC） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO18 | USB D- / USB Serial/JTAG | USB Serial/JTAG D-；直接用 USB 烧录/日志时不要外接 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO8
```

## 使用与核验建议

本页聚焦 ESP32-C3 的「GPIO8」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C3-MINI-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：strapping 引脚，上电需为低进入下载模式？以 C3 Datasheet 为准。
- 边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO8」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO8」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-c3-pinout-005](./r01-esp32-c3-pinout-005.md)

---

**上一篇**：[ESP32-C3 引脚映射速查表：GPIO0–GPIO5（ESP32-C3-SuperMini](./r01-esp32-c3-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：GPIO18–GPIO21（ESP32-C3-WROOM-02](./r01-esp32-c3-pinout-013.md)
