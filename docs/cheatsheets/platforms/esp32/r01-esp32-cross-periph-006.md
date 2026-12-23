---
title: "ESP32 家族跨型号外设/寄存器速查表：SYSTIMER / TIMG（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号外设/寄存器速查表：SYSTIMER / TIMG；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 家族跨型号外设/寄存器速查表：SYSTIMER / TIMG（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SYSTIMER / TIMG**：关键寄存器/接口 SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；配置与用法：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；易错/边界：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
2. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO / IO_MUX** — 配置入口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；边界条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Wi-Fi**：关键寄存器/接口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；配置与用法：802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；易错/边界：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置。
5. **Flash / PSRAM (SPI0/1)** 寄存器组：SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；使用要点：外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；限制条件：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配；初始化前先确认外设时钟/引脚复用与复位值。
6. **eFuse** — 配置入口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；边界条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UART**：关键寄存器/接口 UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；配置与用法：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；易错/边界：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源。
8. **ADC** 寄存器组：ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；使用要点：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；限制条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **I2S**：关键寄存器/接口 I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；配置与用法：标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；易错/边界：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置。
11. **Bluetooth LE / Classic** 寄存器组：BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；使用要点：classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；限制条件：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一；初始化前先确认外设时钟/引脚复用与复位值。
12. **ESP-IDF 目标配置** — 配置入口 idf.py set-target esp32s3 / esp32c3 / esp32c6 / esp32s2 / esp32；不同 target 生成不同 sdkconfig 与分区/链接脚本；切换 target 后需 fullclean/reconfigure；边界条件：同一工程切 target 时旧 build 缓存会报错；使用独立 build 目录；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SYSTIMER / TIMG | SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG | 高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数 | IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| Wi-Fi | WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse） | 802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式 | 射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置 |
| Flash / PSRAM (SPI0/1) | SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表 | 外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区 | Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配 |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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

阅读顺序建议：先看 12 个核心要点建立 ESP32 家族跨型号「SYSTIMER / TIMG」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
- 边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「SYSTIMER / TIMG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SYSTIMER / TIMG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-cross-periph-005](./r01-esp32-cross-periph-005.md)

---

**上一篇**：[ESP32 家族跨型号外设/寄存器速查表：模组/封装差异（ESP32 classic / S2](./r01-esp32-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号引脚映射速查表：GPIO0（ESP32 classic / S2 / S](./r01-esp32-cross-pinout-001.md)
