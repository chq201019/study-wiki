---
title: "ESP32-C6 外设/寄存器速查表：ADC（ESP32-C6-WROOM-1）"
description: "ESP32-C6 外设/寄存器速查表：ADC；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：ADC（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC**：关键寄存器/接口 ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG；配置与用法：12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali）；易错/边界：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
2. **UART** 寄存器组：UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；使用要点：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；限制条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPI (FSPI/HSPI/VSPI)** — 配置入口 SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RMT**：关键寄存器/接口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；配置与用法：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；易错/边界：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
5. **RTC / PMU 低功耗** 寄存器组：RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；使用要点：深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；限制条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；初始化前先确认外设时钟/引脚复用与复位值。
6. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Wi-Fi 6 (802.11ax)**：关键寄存器/接口 WIFI_MAC / WIFI_BB / WIFI_PHY（按 TRM）；配置与用法：支持 OFDMA/MU-MIMO 等 Wi-Fi 6 特性（按固件/配置）；易错/边界：Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n。
8. **LP 核 / LP GPIO** 寄存器组：PMU / LP_GPIO / LP_I2C / LP_UART（低功耗域）；使用要点：低功耗核可在外设低功耗场景独立运行；LP GPIO0–7；限制条件：LP 外设与主核共享引脚，需在睡眠配置中显式保留；调试复杂；初始化前先确认外设时钟/引脚复用与复位值。
9. **DAC（classic/S2）** — 配置入口 DAC_DAC1/DAC2 或 RTC 数字寄存器；8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；边界条件：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Wi-Fi**：关键寄存器/接口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；配置与用法：802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；易错/边界：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置。
11. **Touch / PCNT / MCPWM / LCD_CAM** 寄存器组：RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号）；使用要点：classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口；限制条件：按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI；初始化前先确认外设时钟/引脚复用与复位值。
12. **GDMA** — 配置入口 DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；边界条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC | ADC_SAR_ADC1_... / ADC_SAR_ADC2_... / ADC_CTRL_REG / ADC_FILTER_REG / ADC_SAR_START_FORCE_REG | 12-bit SAR；oneshot 与 continuous 模式；需 eFuse 校准（esp_adc_cal / adc_cali） | ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置 |
| UART | UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG | UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号） | GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| RMT | RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG | 红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM） | 通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用 |
| RTC / PMU 低功耗 | RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6） | 深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持 | 唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |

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
// 备注：ADC
```

## 使用与核验建议

用于 ESP32-C6 项目评审时，可按「ADC」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-C6-WROOM-1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：ADC2 与 Wi-Fi 共用约束（classic）；C3/C6 仅 ADC1；输入 0–VDD33 且需衰减配置。
- 边界条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「ADC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-c6-periph-004](./r01-esp32-c6-periph-004.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：SYSTIMER / TIMG（ESP32-C6-MINI](./r01-esp32-c6-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-C](./r01-esp32-c6-periph-014.md)
