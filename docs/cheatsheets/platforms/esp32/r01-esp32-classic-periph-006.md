---
title: "ESP32 classic 外设/寄存器速查表：eFuse（ESP32-WROVER-E）"
description: "ESP32 classic 外设/寄存器速查表：eFuse；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：eFuse（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
2. **RMT** 寄存器组：RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；使用要点：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；限制条件：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用；初始化前先确认外设时钟/引脚复用与复位值。
3. **RNG / 模拟比较器 / 温度** — 配置入口 RNG_* / APB_SARADC / 内部温度传感器；真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；边界条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **HMAC / AES / SHA / RSA / RNG**：关键寄存器/接口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；配置与用法：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；易错/边界：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份。
5. **GDMA** 寄存器组：DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；使用要点：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；限制条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；初始化前先确认外设时钟/引脚复用与复位值。
6. **DAC（classic/S2）** — 配置入口 DAC_DAC1/DAC2 或 RTC 数字寄存器；8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；边界条件：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；配置与用法：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；易错/边界：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
8. **GPIO / IO_MUX** 寄存器组：GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；使用要点：GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；限制条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；初始化前先确认外设时钟/引脚复用与复位值。
9. **DAC** — 配置入口 DAC_DAC1/DAC2 8-bit 数字寄存器（RTC 域）；GPIO25=DAC1、GPIO26=DAC2；8-bit 分辨率；输出带载弱需运放缓冲；边界条件：ESP32-S3/C3/C6 无 DAC；迁移时改用 PWM/I2C DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RTC_GPIO**：关键寄存器/接口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；配置与用法：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；易错/边界：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
11. **USB OTG / Serial-JTAG** 寄存器组：USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；使用要点：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；限制条件：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护；初始化前先确认外设时钟/引脚复用与复位值。
12. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |
| RMT | RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG | 红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM） | 通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用 |
| RNG / 模拟比较器 / 温度 | RNG_* / APB_SARADC / 内部温度传感器 | 真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号） | 内部温度不适合作为精密测温；量产需外置温度传感器校准 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| GDMA | DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG | 通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式 | 外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性 |
| DAC（classic/S2） | DAC_DAC1/DAC2 或 RTC 数字寄存器 | 8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限 | S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频 |

## 命令 / 代码片段

```c
// ESP32 classic GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：eFuse
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32 classic「eFuse」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-WROVER-E 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
- 边界条件：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「eFuse」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「eFuse」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- ESP32 classic Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-classic-periph-008](./r01-esp32-classic-periph-008.md)

---

**上一篇**：[ESP32 classic 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP](./r01-esp32-classic-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 外设/寄存器速查表：DAC（classic/S2）（ESP32-De](./r01-esp32-classic-periph-007.md)
