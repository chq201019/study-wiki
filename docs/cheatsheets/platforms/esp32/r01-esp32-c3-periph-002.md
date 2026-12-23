---
title: "ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗 RTC/LP**：关键寄存器/接口 RTC_CNTL / PMU / LP_GPIO0–5；配置与用法：支持深睡、Light-sleep；RTC GPIO 数量少（GPIO0–5）；易错/边界：深睡唤醒源有限；GPIO 保持与唤醒配置查 TRM。
2. **RTC / PMU 低功耗** 寄存器组：RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；使用要点：深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；限制条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；初始化前先确认外设时钟/引脚复用与复位值。
3. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **LEDC / RMT**：关键寄存器/接口 LEDC 6 通道 / RMT 2 TX + 2 RX（按型号）；配置与用法：PWM 与 RMT 资源较少，按项目预算分配；易错/边界：C3 的 LEDC/LED 通道资源与 S3 不同；WS2812 优先 SPI/RMT 但要查通道数。
5. **GDMA** 寄存器组：DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；使用要点：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；限制条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；初始化前先确认外设时钟/引脚复用与复位值。
6. **Wi-Fi** — 配置入口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；边界条件：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
8. **HMAC / AES / SHA / RSA / RNG** 寄存器组：HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；使用要点：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；限制条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；初始化前先确认外设时钟/引脚复用与复位值。
9. **GPIO / IO_MUX** — 配置入口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；边界条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB OTG / Serial-JTAG**：关键寄存器/接口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；配置与用法：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；易错/边界：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护。
11. **UART** 寄存器组：UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；使用要点：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；限制条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；初始化前先确认外设时钟/引脚复用与复位值。
12. **RMT** — 配置入口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；边界条件：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 低功耗 RTC/LP | RTC_CNTL / PMU / LP_GPIO0–5 | 支持深睡、Light-sleep；RTC GPIO 数量少（GPIO0–5） | 深睡唤醒源有限；GPIO 保持与唤醒配置查 TRM |
| RTC / PMU 低功耗 | RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6） | 深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持 | 唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| LEDC / RMT | LEDC 6 通道 / RMT 2 TX + 2 RX（按型号） | PWM 与 RMT 资源较少，按项目预算分配 | C3 的 LEDC/LED 通道资源与 S3 不同；WS2812 优先 SPI/RMT 但要查通道数 |
| GDMA | DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG | 通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式 | 外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性 |
| Wi-Fi | WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse） | 802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式 | 射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置 |

## 命令 / 代码片段

```c
// ESP32-C3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：低功耗 RTC/LP
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C3「低功耗 RTC/LP」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-C3-DevKitM-1 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：深睡唤醒源有限；GPIO 保持与唤醒配置查 TRM。
- 边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「低功耗 RTC/LP」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗 RTC/LP」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-esp32-c3-periph-009](./r01-esp32-c3-periph-009.md)

---

**上一篇**：[ESP32-C3 外设/寄存器速查表：USB OTG / Serial-JTAG（ESP32-C](./r01-esp32-c3-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32](./r01-esp32-c3-periph-003.md)
