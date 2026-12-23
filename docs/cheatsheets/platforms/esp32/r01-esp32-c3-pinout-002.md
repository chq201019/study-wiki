---
title: "ESP32-C3 引脚映射速查表：GPIO0–GPIO5（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 引脚映射速查表：GPIO0–GPIO5；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：GPIO0–GPIO5（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO0–GPIO5**：复用/功能为 RTC GPIO / ADC1 通道 0–4；电气与使用约束：仅 5 个 ADC1 通道；没有 ADC2/DAC；低功耗唤醒用 RTC GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO18–GPIO21**（USB Serial/JTAG 与 UART0）：USB 与 UART0 可同时使用；USB 主机需 3.3V 供电与复位电路；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO5** 支持 FSPICS0 / I2C SCL（常用）/ MTDI；边界条件：I2C SCL 常用；与 GPIO4 成对；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO2**：复用/功能为 ADC1_CH2 / FSPIQ / strapping；电气与使用约束：strapping 引脚，上电电平需符合启动模式要求。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO9**（BOOT / strapping）：拉低并复位进入下载模式；板载 BOOT 按键；外部不要强拉高；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO19** 支持 USB D+ / USB Serial/JTAG；边界条件：USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（ESP32-C3）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-C3-WROOM-02；3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；按 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO6**（FSPICLK / SPI SCK）：SPI 时钟；连接屏/Flash 时保持短走线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO20** 支持 U0RXD / RTC_GPIO；边界条件：UART0 默认 RX；与 USB-TTL TX 交叉连接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM/定时器资源（ESP32-C3）**：复用/功能为 RISC-V 单核 160 MHz（RV32IMC） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（ESP32-C3）**（GPIO9 / GPIO18/19（USB Serial/JTAG））：记录 ESP32-C3 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO2 / GPIO8 / GPIO9** 支持 strapping 组合（启动模式/下载/日志）；边界条件：上电瞬间外部电路不得把 strapping 脚拉到错误电平；加 10k 上下拉并核对原理图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO0–GPIO5 | RTC GPIO / ADC1 通道 0–4 | 仅 5 个 ADC1 通道；没有 ADC2/DAC；低功耗唤醒用 RTC GPIO | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO18–GPIO21 | USB Serial/JTAG 与 UART0 | USB 与 UART0 可同时使用；USB 主机需 3.3V 供电与复位电路 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | FSPICS0 / I2C SCL（常用）/ MTDI | I2C SCL 常用；与 GPIO4 成对 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO2 | ADC1_CH2 / FSPIQ / strapping | strapping 引脚，上电电平需符合启动模式要求 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | BOOT / strapping | 拉低并复位进入下载模式；板载 BOOT 按键；外部不要强拉高 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO19 | USB D+ / USB Serial/JTAG | USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO0–GPIO5
```

## 使用与核验建议

把本表当作 ESP32-C3 的「GPIO0–GPIO5」检查单：硬件上先查 ESP32-C3-DevKitM-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：仅 5 个 ADC1 通道；没有 ADC2/DAC；低功耗唤醒用 RTC GPIO。
- 边界条件：USB 与 UART0 可同时使用；USB 主机需 3.3V 供电与复位电路。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO0–GPIO5」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO0–GPIO5」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32-C3 引脚映射速查表：GPIO2 / GPIO8 / GPIO9（ESP32-C3](./r01-esp32-c3-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：GPIO7（ESP32-C3-SuperMini ·](./r01-esp32-c3-pinout-003.md)
