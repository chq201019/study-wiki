---
title: "ESP32-S2 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-S2-MINI-1）"
description: "ESP32-S2 外设/寄存器速查表：SYSTIMER / TIMG；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-S2-MINI-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SYSTIMER / TIMG**：关键寄存器/接口 SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；配置与用法：高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；易错/边界：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
2. **DAC（classic/S2）** 寄存器组：DAC_DAC1/DAC2 或 RTC 数字寄存器；使用要点：8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；限制条件：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频；初始化前先确认外设时钟/引脚复用与复位值。
3. **TWAI (CAN 2.0)** — 配置入口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；边界条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RTC_GPIO**：关键寄存器/接口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；配置与用法：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；易错/边界：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
5. **RTC 域 / ULP** 寄存器组：RTC_CNTL / RTC_IO / ULP-RISC-V 协处理器；使用要点：S2 的 ULP 是 RISC-V 协处理器；深睡保持 RTC 内存与 GPIO 配置；限制条件：深睡唤醒源与 classic 不同；ULP 代码需用 ULP-RISC-V 工具链；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC** — 配置入口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；边界条件：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SPI (FSPI/HSPI/VSPI)**：关键寄存器/接口 SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；配置与用法：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；易错/边界：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
8. **I2C** 寄存器组：I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；使用要点：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；限制条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB OTG / Serial-JTAG** — 配置入口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；边界条件：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RTC / PMU 低功耗**：关键寄存器/接口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；配置与用法：深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；易错/边界：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量。
11. **RNG / 模拟比较器 / 温度** 寄存器组：RNG_* / APB_SARADC / 内部温度传感器；使用要点：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；限制条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；初始化前先确认外设时钟/引脚复用与复位值。
12. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SYSTIMER / TIMG | SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG | 高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数 | IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位 |
| DAC（classic/S2） | DAC_DAC1/DAC2 或 RTC 数字寄存器 | 8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限 | S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频 |
| TWAI (CAN 2.0) | TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG | 经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式 | 总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无） |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| RTC 域 / ULP | RTC_CNTL / RTC_IO / ULP-RISC-V 协处理器 | S2 的 ULP 是 RISC-V 协处理器；深睡保持 RTC 内存与 GPIO 配置 | 深睡唤醒源与 classic 不同；ULP 代码需用 ULP-RISC-V 工具链 |
| ADC | ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG | 12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali） | ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置 |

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
// 备注：SYSTIMER / TIMG
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-S2 的「SYSTIMER / TIMG」往往牵涉时钟、复用与电平三处约束，ESP32-S2-MINI-1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位。
- 边界条件：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「SYSTIMER / TIMG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SYSTIMER / TIMG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-s2-periph-007](./r01-esp32-s2-periph-007.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：USB OTG 1.1（ESP32-S2-DevKitM](./r01-esp32-s2-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32](./r01-esp32-s2-periph-005.md)
