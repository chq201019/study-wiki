---
title: "ESP32-S3 引脚映射速查表：电气与驱动能力（ESP32-S3）（ESP32-S3-DevKitM-1）"
description: "ESP32-S3 引脚映射速查表：电气与驱动能力（ESP32-S3）；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：电气与驱动能力（ESP32-S3）（ESP32-S3-DevKitM-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（ESP32-S3）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO17**（ADC2_CH6 / U1TXD / RTC_GPIO）：常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO10** 支持 ADC1_CH9 / TOUCH10 / FSPICS0；边界条件：SPI 片选常用；外接从设备时避免复位期间被拉低；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO5**：复用/功能为 ADC1_CH4 / TOUCH5 / RTC_GPIO；电气与使用约束：可作 ADC/I2C 自定义引脚；外接 5V 模块需转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（ESP32-S3）**（Xtensa LX7 双核 240 MHz，向量指令 PIE 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO0** 支持 RTC_GPIO / strapping (BOOT) / ADC1_CH0；边界条件：上电拉低进入下载模式；外部 10k 上拉，板载 BOOT 按键拉低；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（ESP32-S3）**：复用/功能为 8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO3**（ADC1_CH2 / TOUCH3 / strapping）：strapping 引脚（JTAG 源选择），上电电平决定启动 JTAG 配置；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO11** 支持 ADC2_CH0 / TOUCH11 / FSPID (MOSI)；边界条件：ADC2 与 Wi-Fi 共用约束；SPI MOSI 走线短；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO13**：复用/功能为 ADC2_CH2 / TOUCH13 / FSPIQ (MISO)；电气与使用约束：SPI MISO；与 Flash/PSRAM 占用脚 GPIO26–37 区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO26–GPIO32**（SPI0/SPI1 Flash 与 Octal PSRAM 相关（SPICS0/SPICLK/SPID/SPIQ/SPIHD/SPIWP））：模组内部 Flash/PSRAM 占用，禁止外接；N16R8 上尤其不要把 33–37 当普通 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO14** 支持 ADC2_CH3 / TOUCH14 / FSPIWP；边界条件：通用 SPI/ADC2；Wi-Fi 与 ADC2 冲突时改用 ADC1；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（ESP32-S3） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO17 | ADC2_CH6 / U1TXD / RTC_GPIO | 常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO10 | ADC1_CH9 / TOUCH10 / FSPICS0 | SPI 片选常用；外接从设备时避免复位期间被拉低 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO5 | ADC1_CH4 / TOUCH5 / RTC_GPIO | 可作 ADC/I2C 自定义引脚；外接 5V 模块需转换 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ESP32-S3） | Xtensa LX7 双核 240 MHz，向量指令 PIE 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |
| GPIO0 | RTC_GPIO / strapping (BOOT) / ADC1_CH0 | 上电拉低进入下载模式；外部 10k 上拉，板载 BOOT 按键拉低 | 按 ESP32-S3 数据手册确认默认功能/上下拉后使用 |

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
// 备注：电气与驱动能力（ESP32-S3）
```

## 使用与核验建议

在 ESP32-S3-DevKitM-1 上落实「电气与驱动能力（ESP32-S3）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：常用 UART1 TX；连接 USB-TTL 时交叉到对方 RX。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（ESP32-S3）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（ESP32-S3）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-s3-pinout-015](./r01-esp32-s3-pinout-015.md)

---

**上一篇**：[ESP32-S3 引脚映射速查表：ADC/模拟输入（ESP32-S3）（ESP32-S3-Dev](./r01-esp32-s3-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 引脚映射速查表：GPIO21（ESP32-S3-Zero）](./r01-esp32-s3-pinout-012.md)
