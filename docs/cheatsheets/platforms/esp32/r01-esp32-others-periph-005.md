---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：C2 精简低成本（ESP32-P4）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：C2 精简低成本；适用 ESP32-P4 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：C2 精简低成本（ESP32-P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **C2 精简低成本**：关键寄存器/接口 RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC；配置与用法：适合简单联网传感器；外设资源少，注意引脚数；易错/边界：Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持。
2. **RNG / 模拟比较器 / 温度** 寄存器组：RNG_* / APB_SARADC / 内部温度传感器；使用要点：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；限制条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；初始化前先确认外设时钟/引脚复用与复位值。
3. **I2S** — 配置入口 I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；边界条件：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC**：关键寄存器/接口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；配置与用法：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；易错/边界：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
5. **SYSTIMER / TIMG** 寄存器组：SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；使用要点：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；限制条件：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位；初始化前先确认外设时钟/引脚复用与复位值。
6. **P4 应用处理器特性** — 配置入口 MIPI-DSI/CSI、ISP、H.264/JPEG、千兆以太网、USB 2.0 HS（按型号）；P4 无内置 Wi-Fi/BLE，需外接 ESP32-C6/模组作为无线协处理器；边界条件：P4 内存/电源设计复杂；不是传统 MCU 替换品，需 Linux/RTOS 选型评估；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **LEDC (PWM)**：关键寄存器/接口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；配置与用法：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；易错/边界：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约。
8. **RTC_GPIO** 寄存器组：RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；使用要点：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；限制条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；初始化前先确认外设时钟/引脚复用与复位值。
9. **型号专属外设** — 配置入口按型号：C2 精简 Wi-Fi/BLE；C5 Wi-Fi 6 双频（2.4/5GHz，按发布状态）；C61 Wi-Fi 6；H2 802.15.4/BLE；P4 MIPI/DSI/CSI/以太网；选型前核对 Espressif 产品选型表与 ESP-IDF Supported Targets 矩阵；边界条件：不同型号 SDK 支持成熟度不同；量产前确认 ECO/Errata 与供货；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB OTG / Serial-JTAG**：关键寄存器/接口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；配置与用法：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；易错/边界：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护。
11. **RMT** 寄存器组：RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；使用要点：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；限制条件：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用；初始化前先确认外设时钟/引脚复用与复位值。
12. **Touch / PCNT / MCPWM / LCD_CAM** — 配置入口 RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号）；classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口；边界条件：按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| C2 精简低成本 | RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC | 适合简单联网传感器；外设资源少，注意引脚数 | Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持 |
| RNG / 模拟比较器 / 温度 | RNG_* / APB_SARADC / 内部温度传感器 | 真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号） | 内部温度不适合作为精密测温；量产需外置温度传感器校准 |
| I2S | I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG | 标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运 | ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置 |
| ADC | ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG | 12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali） | ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置 |
| SYSTIMER / TIMG | SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG | 高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数 | IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位 |
| P4 应用处理器特性 | MIPI-DSI/CSI、ISP、H.264/JPEG、千兆以太网、USB 2.0 HS（按型号） | P4 无内置 Wi-Fi/BLE，需外接 ESP32-C6/模组作为无线协处理器 | P4 内存/电源设计复杂；不是传统 MCU 替换品，需 Linux/RTOS 选型评估 |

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
// 备注：C2 精简低成本
```

## 使用与核验建议

本表用于 ESP32-C2/C5/C61/H2/P4 的「C2 精简低成本」核对：先确认供电/共地与 ESP32-P4 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持。
- 边界条件：内部温度不适合作为精密测温；量产需外置温度传感器校准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「C2 精简低成本」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「C2 精简低成本」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-others-periph-002](./r01-esp32-others-periph-002.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：DAC（classic/S2）（](./r01-esp32-others-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：H2 802.15.4 / BL](./r01-esp32-others-periph-006.md)
