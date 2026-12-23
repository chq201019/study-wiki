---
title: "ESP32-S3 外设/寄存器速查表：GPIO / IO_MUX（ESP32-S3-DevKitM-1）"
description: "ESP32-S3 外设/寄存器速查表：GPIO / IO_MUX；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：GPIO / IO_MUX（ESP32-S3-DevKitM-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO / IO_MUX**：关键寄存器/接口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；配置与用法：GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；易错/边界：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开。
2. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
3. **LEDC PWM** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG；8 通道（低速/高速组合按型号），支持渐变与 gamma；常见于 LED/舵机；边界条件：LEDC 通道数较 classic 少；高频 PWM 与 GPIO 矩阵映射查 TRM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USB OTG 1.1 + USB Serial/JTAG**：关键寄存器/接口 USB_DWC_* / USB_SERIAL_JTAG_*；配置与用法：GPIO19/20 为 USB D-/D+；内置 USB Serial/JTAG 控制器可用于下载/日志；易错/边界：USB Serial/JTAG 与 UART0 是两个通道；驱动/udev 设备名不同；不要同时抢占。
5. **LEDC (PWM)** 寄存器组：LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；使用要点：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；限制条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；初始化前先确认外设时钟/引脚复用与复位值。
6. **Flash / PSRAM (SPI0/1)** — 配置入口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；边界条件：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC_GPIO**：关键寄存器/接口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；配置与用法：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；易错/边界：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
8. **UART** 寄存器组：UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；使用要点：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；限制条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；初始化前先确认外设时钟/引脚复用与复位值。
9. **Wi-Fi** — 配置入口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；边界条件：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **LCD_CAM / DVP 摄像头**：关键寄存器/接口 LCD_CAM_LCD_CTRL_REG / CAM_CTRL_REG / GDMA；配置与用法：支持 8/16-bit 并行 RGB/8080 屏与 DVP 摄像头（ESP32-S3 有摄像头接口）；易错/边界：占用大量 GPIO 与 PSRAM 带宽；Octal PSRAM 与摄像头 DMA 注意内存布局。
11. **I2C** 寄存器组：I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；使用要点：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；限制条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；初始化前先确认外设时钟/引脚复用与复位值。
12. **RTC / PMU 低功耗** — 配置入口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| LEDC PWM | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG | 8 通道（低速/高速组合按型号），支持渐变与 gamma；常见于 LED/舵机 | LEDC 通道数较 classic 少；高频 PWM 与 GPIO 矩阵映射查 TRM |
| USB OTG 1.1 + USB Serial/JTAG | USB_DWC_* / USB_SERIAL_JTAG_* | GPIO19/20 为 USB D-/D+；内置 USB Serial/JTAG 控制器可用于下载/日志 | USB Serial/JTAG 与 UART0 是两个通道；驱动/udev 设备名不同；不要同时抢占 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| Flash / PSRAM (SPI0/1) | SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表 | 外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区 | Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配 |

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
// 备注：GPIO / IO_MUX
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-S3 的「GPIO / IO_MUX」往往牵涉时钟、复用与电平三处约束，ESP32-S3-DevKitM-1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开。
- 边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「GPIO / IO_MUX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO / IO_MUX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-s3-periph-015](./r01-esp32-s3-periph-015.md)

---

**上一篇**：[ESP32-S3 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-S](./r01-esp32-s3-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 外设/寄存器速查表：PIE 向量指令 / AI（ESP32-S3-Zero](./r01-esp32-s3-periph-004.md)
