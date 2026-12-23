---
title: "ESP32-C6 引脚映射速查表：GPIO1（ESP32-C6-WROOM-1）"
description: "ESP32-C6 引脚映射速查表：GPIO1；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：GPIO1（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO1**：复用/功能为 ADC1_CH1 / LP_GPIO；电气与使用约束：低功耗 ADC 可用；外部高阻抗信号源加缓冲。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO22 / GPIO23**（通用 GPIO / 外设复用（按型号模组））：部分模组未引出，PCB 设计前核对模组 pin definitions；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO0** 支持 ADC1_CH0 / LP_GPIO / RTC 域；边界条件：低功耗域可唤醒；模拟输入上限 VDD33；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO13**：复用/功能为 USB Serial/JTAG D+；电气与使用约束：USB D+；USB 枚举需 3.3V 与正确走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO8**（strapping（下载/启动模式））：strapping 引脚，上电电平影响启动；外部 10k 上下拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（ESP32-C6）** 支持 12-bit SAR ADC1(7 通道：GPIO0–GPIO6)，无 DAC；USB Serial/JTAG（GPIO12/13）；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（ESP32-C6）**：复用/功能为 4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM/定时器资源（ESP32-C6）**（RISC-V 高性能核 160 MHz + 低功耗核 20 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚分配与 strapping 检查（ESP32-C6）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ESP32-C6-WROOM-1；3.3V 逻辑，GPIO 非 5V 容忍；LP GPIO0–GPIO7；按 Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（ESP32-C6）**：复用/功能为 3.3V 逻辑，GPIO 非 5V 容忍；LP GPIO0–GPIO7；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（ESP32-C6）**（UART TX=GPIO16、RX=GPIO17；I2C SDA=GPIO6、SCL=GPIO7；SPI MOSI=GPIO19、SCK=GPIO18）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO14** 支持通用 GPIO / SPI 等复用；边界条件：以 ESP32-C6 Datasheet Pin Definitions 为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO1 | ADC1_CH1 / LP_GPIO | 低功耗 ADC 可用；外部高阻抗信号源加缓冲 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO22 / GPIO23 | 通用 GPIO / 外设复用（按型号模组） | 部分模组未引出，PCB 设计前核对模组 pin definitions | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO0 | ADC1_CH0 / LP_GPIO / RTC 域 | 低功耗域可唤醒；模拟输入上限 VDD33 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO13 | USB Serial/JTAG D+ | USB D+；USB 枚举需 3.3V 与正确走线 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| GPIO8 | strapping（下载/启动模式） | strapping 引脚，上电电平影响启动；外部 10k 上下拉 | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-C6） | 12-bit SAR ADC1(7 通道：GPIO0–GPIO6)，无 DAC；USB Serial/JTAG（GPIO12/13） | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-C6 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO1
```

## 使用与核验建议

本页聚焦 ESP32-C6 的「GPIO1」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C6-WROOM-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：低功耗 ADC 可用；外部高阻抗信号源加缓冲。
- 边界条件：部分模组未引出，PCB 设计前核对模组 pin definitions。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO1」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO1」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-c6-pinout-008](./r01-esp32-c6-pinout-008.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-C](./r01-esp32-c6-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 引脚映射速查表：电气与驱动能力（ESP32-C6）（ESP32-C6-DevK](./r01-esp32-c6-pinout-002.md)
