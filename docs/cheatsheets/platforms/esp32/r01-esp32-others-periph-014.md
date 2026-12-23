---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BLE（ESP32-H2）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BLE；适用 ESP32-H2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BLE（ESP32-H2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-H2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **H2 802.15.4 / BLE**：关键寄存器/接口 IEEE802154 / BLE 5 / Thread / Zigbee；配置与用法：适合 Matter/Thread 终端；无 Wi-Fi，需网关；易错/边界：协议栈内存占用与低功耗参数需实测。
2. **HMAC / AES / SHA / RSA / RNG** 寄存器组：HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；使用要点：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；限制条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；初始化前先确认外设时钟/引脚复用与复位值。
3. **C2 精简低成本** — 配置入口 RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC；适合简单联网传感器；外设资源少，注意引脚数；边界条件：Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **P4 应用处理器特性**：关键寄存器/接口 MIPI-DSI/CSI、ISP、H.264/JPEG、千兆以太网、USB 2.0 HS（按型号）；配置与用法：P4 无内置 Wi-Fi/BLE，需外接 ESP32-C6/模组作为无线协处理器；易错/边界：P4 内存/电源设计复杂；不是传统 MCU 替换品，需 Linux/RTOS 选型评估。
5. **LEDC (PWM)** 寄存器组：LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；使用要点：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；限制条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；初始化前先确认外设时钟/引脚复用与复位值。
6. **WDT** — 配置入口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；主看门狗与 RTC 看门狗；写保护需先写 key；边界条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **DAC（classic/S2）**：关键寄存器/接口 DAC_DAC1/DAC2 或 RTC 数字寄存器；配置与用法：8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；易错/边界：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
8. **USB OTG / Serial-JTAG** 寄存器组：USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；使用要点：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；限制条件：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC** — 配置入口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；边界条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **C5 双频 Wi-Fi**：关键寄存器/接口 Wi-Fi 6 2.4/5 GHz（按型号与 SDK 支持）；配置与用法：5GHz 射频与天线匹配、认证要求高；选型确认 SDK 稳定版支持；易错/边界：早期芯片/文档版本差异大；以官方 Datasheet 与 IDF release notes 为准。
11. **SYSTIMER / TIMG** 寄存器组：SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；使用要点：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；限制条件：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位；初始化前先确认外设时钟/引脚复用与复位值。
12. **TWAI (CAN 2.0)** — 配置入口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；边界条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| H2 802.15.4 / BLE | IEEE802154 / BLE 5 / Thread / Zigbee | 适合 Matter/Thread 终端；无 Wi-Fi，需网关 | 协议栈内存占用与低功耗参数需实测 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| C2 精简低成本 | RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC | 适合简单联网传感器；外设资源少，注意引脚数 | Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持 |
| P4 应用处理器特性 | MIPI-DSI/CSI、ISP、H.264/JPEG、千兆以太网、USB 2.0 HS（按型号） | P4 无内置 Wi-Fi/BLE，需外接 ESP32-C6/模组作为无线协处理器 | P4 内存/电源设计复杂；不是传统 MCU 替换品，需 Linux/RTOS 选型评估 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| WDT | WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG | 主看门狗与 RTC 看门狗；写保护需先写 key | 看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：H2 802.15.4 / BLE
```

## 使用与核验建议

把本表当作 ESP32-C2/C5/C61/H2/P4 的「H2 802.15.4 / BLE」检查单：硬件上先查 ESP32-H2 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：协议栈内存占用与低功耗参数需实测。
- 边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「H2 802.15.4 / BLE」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「H2 802.15.4 / BLE」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-others-periph-003](./r01-esp32-others-periph-003.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Bluetooth LE / C](./r01-esp32-others-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：DAC（classic/S2）（](./r01-esp32-others-periph-015.md)
