---
title: "ESP32-S2 外设/寄存器速查表：GDMA（ESP32-S2-WROOM）"
description: "ESP32-S2 外设/寄存器速查表：GDMA；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROOM / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：GDMA（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GDMA**：关键寄存器/接口 DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；配置与用法：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；易错/边界：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性。
2. **Bluetooth LE / Classic** 寄存器组：BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；使用要点：classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；限制条件：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一；初始化前先确认外设时钟/引脚复用与复位值。
3. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash / PSRAM (SPI0/1)**：关键寄存器/接口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；配置与用法：外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；易错/边界：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配。
5. **LEDC (PWM)** 寄存器组：LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；使用要点：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；限制条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；初始化前先确认外设时钟/引脚复用与复位值。
6. **WDT** — 配置入口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；主看门狗与 RTC 看门狗；写保护需先写 key；边界条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；配置与用法：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；易错/边界：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
8. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
9. **DAC** — 配置入口 DAC 数字寄存器（8-bit）；DAC1 GPIO17 S2 的 DAC 引脚按 datasheet（非 classic 的 GPIO25/26）；边界条件：S2 无蓝牙；DAC 引脚与 ADC/UART 复用需查 datasheet；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB OTG / Serial-JTAG**：关键寄存器/接口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；配置与用法：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；易错/边界：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护。
11. **SYSTIMER / TIMG** 寄存器组：SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；使用要点：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；限制条件：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位；初始化前先确认外设时钟/引脚复用与复位值。
12. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GDMA | DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG | 通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式 | 外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性 |
| Bluetooth LE / Classic | BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理） | classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4 | 协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| Flash / PSRAM (SPI0/1) | SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表 | 外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区 | Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| WDT | WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG | 主看门狗与 RTC 看门狗；写保护需先写 key | 看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖 |

## 命令 / 代码片段

```c
// ESP32-S2 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：GDMA
```

## 使用与核验建议

用于 ESP32-S2 项目评审时，可按「GDMA」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S2-WROOM 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性。
- 边界条件：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「GDMA」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GDMA」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-s2-periph-008](./r01-esp32-s2-periph-008.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：RTC / PMU 低功耗（ESP32-S2-MINI-1](./r01-esp32-s2-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：串口/总线默认引脚（ESP32-S2）（ESP32-S2-WR](./r01-esp32-s2-pinout-001.md)
