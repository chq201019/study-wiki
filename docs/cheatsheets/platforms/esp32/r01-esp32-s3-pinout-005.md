---
title: "ESP32-S3 引脚映射速查表：GPIO38–GPIO42（ESP32-S3-WROOM-1 N16R8）"
description: "ESP32-S3 引脚映射速查表：GPIO38–GPIO42；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：GPIO38–GPIO42（ESP32-S3-WROOM-1 N16R8）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO38–GPIO42**：复用/功能为通用 GPIO / JTAG MTDO/MTCK/MTDI/MTMS 等复用；电气与使用约束：DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO21**（RTC_GPIO / ADC2_CH9 按 TRM）：RTC 域可深睡保持/唤醒；以 ESP32-S3 TRM v1.8 表为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO13** 支持 ADC2_CH2 / TOUCH13 / FSPIQ (MISO)；边界条件：SPI MISO；与 Flash/PSRAM 占用脚 GPIO26–37 区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO33–GPIO37**：复用/功能为 Octal PSRAM/Flash 扩展数据线（N8R8/N16R8 等 Octal 型号占用）；电气与使用约束：仅 Quad Flash 无 Octal PSRAM 的模组可能可用，必须按具体模组型号核对。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO15**（ADC2_CH4 / U0RTS / XTAL_32K_P）：串口流控或外部 32.768kHz 晶振；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电气与驱动能力（ESP32-S3）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO2**：复用/功能为 ADC1_CH1 / TOUCH2 / RTC_GPIO；电气与使用约束：RTC 域支持深睡唤醒；外接传感器注意上电默认高阻。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO10**（ADC1_CH9 / TOUCH10 / FSPICS0）：SPI 片选常用；外接从设备时避免复位期间被拉低；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO1** 支持 ADC1_CH0 / TOUCH1 / RTC_GPIO；边界条件：ADC1 通道 0；模拟输入 0–VDD33（约 3.3V），可边 Wi-Fi 边采样；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **串口/总线默认引脚（ESP32-S3）**：复用/功能为 UART TX=GPIO17、RX=GPIO18；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（ESP32-S3）**（Xtensa LX7 双核 240 MHz，向量指令 PIE 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO7** 支持 ADC1_CH6 / TOUCH7 / RTC_GPIO；边界条件：通用 ADC1；注意与模组天线净空无关，但远离射频走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO38–GPIO42 | 通用 GPIO / JTAG MTDO/MTCK/MTDI/MTMS 等复用 | DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO21 | RTC_GPIO / ADC2_CH9 按 TRM | RTC 域可深睡保持/唤醒；以 ESP32-S3 TRM v1.8 表为准 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO13 | ADC2_CH2 / TOUCH13 / FSPIQ (MISO) | SPI MISO；与 Flash/PSRAM 占用脚 GPIO26–37 区分 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO33–GPIO37 | Octal PSRAM/Flash 扩展数据线（N8R8/N16R8 等 Octal 型号占用） | 仅 Quad Flash 无 Octal PSRAM 的模组可能可用，必须按具体模组型号核对 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO15 | ADC2_CH4 / U0RTS / XTAL_32K_P | 串口流控或外部 32.768kHz 晶振 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（ESP32-S3） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO38–GPIO42
```

## 使用与核验建议

用于 ESP32-S3 项目评审时，可按「GPIO38–GPIO42」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3-WROOM-1 N16R8 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO。
- 边界条件：RTC 域可深睡保持/唤醒；以 ESP32-S3 TRM v1.8 表为准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO38–GPIO42」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO38–GPIO42」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s3-pinout-002](./r01-esp32-s3-pinout-002.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：GPIO45 / GPIO46（ESP32-S3-Zero](./r01-esp32-s3-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：GPIO16（ESP32-S3-DevKitC-1](./r01-esp32-s3-pinout-006.md)
