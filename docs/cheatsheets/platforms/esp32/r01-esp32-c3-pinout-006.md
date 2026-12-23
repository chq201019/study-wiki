---
title: "ESP32-C3 引脚映射速查表：GPIO19（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 引脚映射速查表：GPIO19；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C3 引脚映射速查表：GPIO19（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO19**：复用/功能为 USB D+ / USB Serial/JTAG；电气与使用约束：USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（ESP32-C3）**（12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19））：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO18** 支持 USB D- / USB Serial/JTAG；边界条件：USB Serial/JTAG D-；直接用 USB 烧录/日志时不要外接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（ESP32-C3）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-C3-WROOM-02；3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；按 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO6**（FSPICLK / SPI SCK）：SPI 时钟；连接屏/Flash 时保持短走线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO4** 支持 ADC1_CH4 / FSPIWP / I2C SDA（常用）/ MTMS；边界条件：I2C SDA 常用；需上拉到 3.3V；JTAG 复用需查 IO_MUX；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO2**：复用/功能为 ADC1_CH2 / FSPIQ / strapping；电气与使用约束：strapping 引脚，上电电平需符合启动模式要求。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO0**（ADC1_CH0 / RTC_GPIO / XTAL_32K_P）：RTC 域，可低功耗唤醒；模拟输入 0–VDD33；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO3** 支持 ADC1_CH3 / FSPIHD；边界条件：通用 ADC1；外部 5V 模块需电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（ESP32-C3）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（ESP32-C3）**（4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **EN / 3V3 / 5V / GND** 支持复位与电源；边界条件：EN 10k 上拉 + 1uF 到地；板载 LDO 余量有限，大电流外设独立供电共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO19 | USB D+ / USB Serial/JTAG | USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（ESP32-C3） | 12-bit SAR ADC1(5 通道：GPIO0–GPIO4)，无 DAC；USB Serial/JTAG（GPIO18/19） | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO18 | USB D- / USB Serial/JTAG | USB Serial/JTAG D-；直接用 USB 烧录/日志时不要外接 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（ESP32-C3） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32-C3-WROOM-02；3.3V 逻辑，GPIO 非 5V 容忍；RTC 域 GPIO0–GPIO5；按 Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO6 | FSPICLK / SPI SCK | SPI 时钟；连接屏/Flash 时保持短走线 | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |
| GPIO4 | ADC1_CH4 / FSPIWP / I2C SDA（常用）/ MTMS | I2C SDA 常用；需上拉到 3.3V；JTAG 复用需查 IO_MUX | 按 ESP32-C3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO19
```

## 使用与核验建议

排查 ESP32-C3 的「GPIO19」问题时，先对照本表确认 ESP32-C3-DevKitM-1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：USB Serial/JTAG D+；枚举需 3.3V 与正确 D+/D- 走线。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO19」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO19」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32-C3 引脚映射速查表：GPIO2（ESP32-C3-WROOM-02](./r01-esp32-c3-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 引脚映射速查表：EN / 3V3 / 5V / GND（ESP32-C3-Su](./r01-esp32-c3-pinout-007.md)
