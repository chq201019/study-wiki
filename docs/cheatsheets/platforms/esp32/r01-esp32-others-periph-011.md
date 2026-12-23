---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C2）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO / IO_MUX；适用 ESP32-C2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO / IO_MUX**：关键寄存器/接口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；配置与用法：GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；易错/边界：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开。
2. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
3. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RTC_GPIO**：关键寄存器/接口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；配置与用法：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；易错/边界：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
5. **C2 精简低成本** 寄存器组：RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC；使用要点：适合简单联网传感器；外设资源少，注意引脚数；限制条件：Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART** — 配置入口 UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；边界条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC / PMU 低功耗**：关键寄存器/接口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；配置与用法：深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；易错/边界：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量。
8. **型号专属外设** 寄存器组：按型号：C2 精简 Wi-Fi/BLE；C5 Wi-Fi 6 双频（2.4/5GHz，按发布状态）；C61 Wi-Fi 6；H2 802.15.4/BLE；P4 MIPI/DSI/CSI/以太网；使用要点：选型前核对 Espressif 产品选型表与 ESP-IDF Supported Targets 矩阵；限制条件：不同型号 SDK 支持成熟度不同；量产前确认 ECO/Errata 与供货；初始化前先确认外设时钟/引脚复用与复位值。
9. **H2 802.15.4 / BLE** — 配置入口 IEEE802154 / BLE 5 / Thread / Zigbee；适合 Matter/Thread 终端；无 Wi-Fi，需网关；边界条件：协议栈内存占用与低功耗参数需实测；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
11. **HMAC / AES / SHA / RSA / RNG** 寄存器组：HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；使用要点：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；限制条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；初始化前先确认外设时钟/引脚复用与复位值。
12. **I2C** — 配置入口 I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；边界条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| C2 精简低成本 | RISC-V 单核，Wi-Fi + BLE 5，少量 GPIO/ADC | 适合简单联网传感器；外设资源少，注意引脚数 | Flash 容量与 RAM 小，OTA 分区需紧凑；确认 IDF 版本支持 |
| UART | UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG | UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号） | GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源 |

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
// 备注：GPIO / IO_MUX
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C2/C5/C61/H2/P4「GPIO / IO_MUX」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开。
- 边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO / IO_MUX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO / IO_MUX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-others-periph-015](./r01-esp32-others-periph-015.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC (PWM)（ESP32](./r01-esp32-others-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GDMA（ESP32-C5](./r01-esp32-others-periph-012.md)
