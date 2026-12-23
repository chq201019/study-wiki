---
title: "ESP32-C6 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-C6-MINI-1）"
description: "ESP32-C6 外设/寄存器速查表：SYSTIMER / TIMG；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SYSTIMER / TIMG**：关键寄存器/接口 SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；配置与用法：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；易错/边界：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
2. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
3. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Bluetooth LE / Classic**：关键寄存器/接口 BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；配置与用法：classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；易错/边界：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一。
5. **LEDC (PWM)** 寄存器组：LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；使用要点：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；限制条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；初始化前先确认外设时钟/引脚复用与复位值。
6. **eFuse** — 配置入口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；边界条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RMT**：关键寄存器/接口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；配置与用法：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；易错/边界：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
8. **USB Serial/JTAG** 寄存器组：USB_SERIAL_JTAG_*；使用要点：GPIO12/13 为 D-/D+；限制条件：与 UART0 独立；下载/日志设备节点可能为 /dev/ttyACM0；初始化前先确认外设时钟/引脚复用与复位值。
9. **Wi-Fi** — 配置入口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；边界条件：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **LP 核 / LP GPIO**：关键寄存器/接口 PMU / LP_GPIO / LP_I2C / LP_UART（低功耗域）；配置与用法：低功耗核可在外设低功耗场景独立运行；LP GPIO0–7；易错/边界：LP 外设与主核共享引脚，需在睡眠配置中显式保留；调试复杂。
11. **ADC** 寄存器组：ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；使用要点：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；限制条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **WDT** — 配置入口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；主看门狗与 RTC 看门狗；写保护需先写 key；边界条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SYSTIMER / TIMG | SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG | 高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数 | IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| Bluetooth LE / Classic | BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理） | classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4 | 协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |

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
// 备注：SYSTIMER / TIMG
```

## 使用与核验建议

本页聚焦 ESP32-C6 的「SYSTIMER / TIMG」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C6-MINI-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
- 边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「SYSTIMER / TIMG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SYSTIMER / TIMG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- ESP32-C6 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-c6-periph-002](./r01-esp32-c6-periph-002.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：RMT（ESP32-C6-DevKitM-1 ·](./r01-esp32-c6-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：ADC（ESP32-C6-WROOM-1](./r01-esp32-c6-periph-013.md)
