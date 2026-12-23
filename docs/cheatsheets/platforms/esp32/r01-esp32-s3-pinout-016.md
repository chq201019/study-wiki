---
title: "ESP32-S3 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-S3）（ESP32-S3-Zero）"
description: "ESP32-S3 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-S3）；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：Flash/PSRAM/存储占用（ESP32-S3）（ESP32-S3-Zero）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（ESP32-S3）**：复用/功能为 8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO0**（RTC_GPIO / strapping (BOOT) / ADC1_CH0）：上电拉低进入下载模式；外部 10k 上拉，板载 BOOT 按键拉低；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO3** 支持 ADC1_CH2 / TOUCH3 / strapping；边界条件：strapping 引脚（JTAG 源选择），上电电平决定启动 JTAG 配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **串口/总线默认引脚（ESP32-S3）**：复用/功能为 UART TX=GPIO17、RX=GPIO18；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（ESP32-S3）**（3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO20** 支持 USB D+ / RTC_GPIO / ADC2_CH9；边界条件：USB OTG 1.1 D+；USB 枚举失败先查 D+/D- 与供电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO5**：复用/功能为 ADC1_CH4 / TOUCH5 / RTC_GPIO；电气与使用约束：可作 ADC/I2C 自定义引脚；外接 5V 模块需转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO8**（ADC1_CH7 / TOUCH8 / RTC_GPIO / I2C SDA（常用））：DevKitC 常接 I2C SDA；需 4.7kΩ 上拉到 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO38–GPIO42** 支持通用 GPIO / JTAG MTDO/MTCK/MTDI/MTMS 等复用；边界条件：DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO7**：复用/功能为 ADC1_CH6 / TOUCH7 / RTC_GPIO；电气与使用约束：通用 ADC1；注意与模组天线净空无关，但远离射频走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO12**（ADC2_CH1 / TOUCH12 / FSPICLK (SCK)）：SPI 时钟；高频率时检查信号完整性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **EN / 3V3 / 5V / GND** 支持复位与电源；边界条件：EN 10k 上拉 + 1uF 到地；3.3V 逻辑，外设总电流注意板载 LDO 余量；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（ESP32-S3） | 8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO0 | RTC_GPIO / strapping (BOOT) / ADC1_CH0 | 上电拉低进入下载模式；外部 10k 上拉，板载 BOOT 按键拉低 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO3 | ADC1_CH2 / TOUCH3 / strapping | strapping 引脚（JTAG 源选择），上电电平决定启动 JTAG 配置 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ESP32-S3） | UART TX=GPIO17、RX=GPIO18；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32-S3） | 3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO20 | USB D+ / RTC_GPIO / ADC2_CH9 | USB OTG 1.1 D+；USB 枚举失败先查 D+/D- 与供电 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-S3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：Flash/PSRAM/存储占用（ESP32-S3）
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-S3 的「Flash/PSRAM/存储占用（ESP32-S3）」往往牵涉时钟、复用与电平三处约束，ESP32-S3-Zero 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：上电拉低进入下载模式；外部 10k 上拉，板载 BOOT 按键拉低。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（ESP32-S3）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（ESP32-S3）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-s3-pinout-007](./r01-esp32-s3-pinout-007.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：GPIO12（ESP32-S3-DevKitM-1](./r01-esp32-s3-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：GPIO18（ESP32-S3-WROOM-1 N16R8](./r01-esp32-s3-pinout-017.md)
