---
title: "ESP32-S3 引脚映射速查表：GPIO16（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 引脚映射速查表：GPIO16；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：GPIO16（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO16**：复用/功能为 ADC2_CH5 / U0CTS / XTAL_32K_N；电气与使用约束：与 GPIO15 配对晶振；不接晶振时可作 GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO9**（ADC1_CH8 / TOUCH9 / RTC_GPIO / I2C SCL（常用））：与 GPIO8 配套 I2C；注意 strapping 不是该脚（S3 BOOT 为 GPIO0）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO18** 支持 ADC2_CH7 / U1RXD / RTC_GPIO；边界条件：常用 UART1 RX；注意 3.3V 电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **串口/总线默认引脚（ESP32-S3）**：复用/功能为 UART TX=GPIO17、RX=GPIO18；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（ESP32-S3）**（Xtensa LX7 双核 240 MHz，向量指令 PIE 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO38–GPIO42** 支持通用 GPIO / JTAG MTDO/MTCK/MTDI/MTMS 等复用；边界条件：DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO4**：复用/功能为 ADC1_CH3 / TOUCH4 / RTC_GPIO；电气与使用约束：常用模拟输入；建议 100nF 去耦并校准 ADC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（ESP32-S3）**（12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO7** 支持 ADC1_CH6 / TOUCH7 / RTC_GPIO；边界条件：通用 ADC1；注意与模组天线净空无关，但远离射频走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO3**：复用/功能为 ADC1_CH2 / TOUCH3 / strapping；电气与使用约束：strapping 引脚（JTAG 源选择），上电电平决定启动 JTAG 配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash/PSRAM/存储占用（ESP32-S3）**（8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO45 / GPIO46** 支持 strapping（VDD_SPI / ROM 日志等）；边界条件：strapping 引脚，上电不可随意拉高/拉低；GPIO46 默认下拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO16 | ADC2_CH5 / U0CTS / XTAL_32K_N | 与 GPIO15 配对晶振；不接晶振时可作 GPIO | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO9 | ADC1_CH8 / TOUCH9 / RTC_GPIO / I2C SCL（常用） | 与 GPIO8 配套 I2C；注意 strapping 不是该脚（S3 BOOT 为 GPIO0） | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO18 | ADC2_CH7 / U1RXD / RTC_GPIO | 常用 UART1 RX；注意 3.3V 电平 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（ESP32-S3） | UART TX=GPIO17、RX=GPIO18；I2C SDA=GPIO8、SCL=GPIO9；SPI MOSI=GPIO11、SCK=GPIO12 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ESP32-S3） | Xtensa LX7 双核 240 MHz，向量指令 PIE 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO38–GPIO42 | 通用 GPIO / JTAG MTDO/MTCK/MTDI/MTMS 等复用 | DevKitC 引出部分引脚；JTAG 调试时可复用为 GPIO | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO16
```

## 使用与核验建议

排查 ESP32-S3 的「GPIO16」问题时，先对照本表确认 ESP32-S3-DevKitC-1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：与 GPIO15 配对晶振；不接晶振时可作 GPIO。
- 边界条件：与 GPIO8 配套 I2C；注意 strapping 不是该脚（S3 BOOT 为 GPIO0）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「GPIO16」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO16」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s3-pinout-004](./r01-esp32-s3-pinout-004.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：GPIO38–GPIO42（ESP32-S3-WROOM-1](./r01-esp32-s3-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：GPIO19（ESP32-S3-DevKitM-1](./r01-esp32-s3-pinout-007.md)
