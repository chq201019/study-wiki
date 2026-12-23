---
title: "ESP32 classic 外设/寄存器速查表：DAC（classic/S2）（ESP32-DevKitC V4）"
description: "ESP32 classic 外设/寄存器速查表：DAC（classic/S2）；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：DAC（classic/S2）（ESP32-DevKitC V4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DAC（classic/S2）**：关键寄存器/接口 DAC_DAC1/DAC2 或 RTC 数字寄存器；配置与用法：8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；易错/边界：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
2. **I2C** 寄存器组：I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；使用要点：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；限制条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；初始化前先确认外设时钟/引脚复用与复位值。
3. **Wi-Fi** — 配置入口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；边界条件：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RMT**：关键寄存器/接口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；配置与用法：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；易错/边界：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
5. **RTC_GPIO** 寄存器组：RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；使用要点：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；限制条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；初始化前先确认外设时钟/引脚复用与复位值。
6. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UART**：关键寄存器/接口 UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；配置与用法：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；易错/边界：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源。
8. **Touch / PCNT / MCPWM / LCD_CAM** 寄存器组：RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号）；使用要点：classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口；限制条件：按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI；初始化前先确认外设时钟/引脚复用与复位值。
9. **Flash / PSRAM (SPI0/1)** — 配置入口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；边界条件：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Touch 传感器**：关键寄存器/接口 RTC_IO_TOUCH_... 寄存器；GPIO4/0/2/15/13/14/12/27/33/32/16/17 等；配置与用法：电容触摸；易受湿度/地平面/线长影响；需基线校准；易错/边界：S3/C3/C6 无电容触摸外设；跨型号迁移需去掉或外接触摸芯片。
11. **HMAC / AES / SHA / RSA / RNG** 寄存器组：HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；使用要点：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；限制条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO / IO_MUX** — 配置入口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；边界条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| DAC（classic/S2） | DAC_DAC1/DAC2 或 RTC 数字寄存器 | 8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限 | S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频 |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| Wi-Fi | WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse） | 802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式 | 射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置 |
| RMT | RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG | 红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM） | 通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |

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
// 备注：DAC（classic/S2）
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 classic 的「DAC（classic/S2）」往往牵涉时钟、复用与电平三处约束，ESP32-DevKitC V4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
- 边界条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「DAC（classic/S2）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DAC（classic/S2）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-classic-periph-010](./r01-esp32-classic-periph-010.md)

---

**上一篇**：[ESP32 classic 外设/寄存器速查表：eFuse（ESP32-WROVER-E · R](./r01-esp32-classic-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 外设/寄存器速查表：GPIO / IO_MUX（ESP32-PICO](./r01-esp32-classic-periph-008.md)
