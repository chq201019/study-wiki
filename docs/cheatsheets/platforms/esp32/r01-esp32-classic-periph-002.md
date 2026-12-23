---
title: "ESP32 classic 外设/寄存器速查表：I2C（ESP32-WROVER-E）"
description: "ESP32 classic 外设/寄存器速查表：I2C；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：I2C（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C**：关键寄存器/接口 I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；配置与用法：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；易错/边界：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
2. **GDMA** 寄存器组：DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；使用要点：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；限制条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；初始化前先确认外设时钟/引脚复用与复位值。
3. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Wi-Fi**：关键寄存器/接口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；配置与用法：802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；易错/边界：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置。
5. **UART** 寄存器组：UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；使用要点：UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；限制条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；初始化前先确认外设时钟/引脚复用与复位值。
6. **RTC / PMU 低功耗** — 配置入口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
8. **RNG / 模拟比较器 / 温度** 寄存器组：RNG_* / APB_SARADC / 内部温度传感器；使用要点：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；限制条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；初始化前先确认外设时钟/引脚复用与复位值。
9. **DAC** — 配置入口 DAC_DAC1/DAC2 8-bit 数字寄存器（RTC 域）；GPIO25=DAC1、GPIO26=DAC2；8-bit 分辨率；输出带载弱需运放缓冲；边界条件：ESP32-S3/C3/C6 无 DAC；迁移时改用 PWM/I2C DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RMT**：关键寄存器/接口 RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；配置与用法：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；易错/边界：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用。
11. **WDT** 寄存器组：WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；使用要点：主看门狗与 RTC 看门狗；写保护需先写 key；限制条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；初始化前先确认外设时钟/引脚复用与复位值。
12. **SPI (FSPI/HSPI/VSPI)** — 配置入口 SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| GDMA | DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG | 通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式 | 外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| Wi-Fi | WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse） | 802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式 | 射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置 |
| UART | UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG | UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号） | GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源 |
| RTC / PMU 低功耗 | RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6） | 深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持 | 唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量 |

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
// 备注：I2C
```

## 使用与核验建议

在 ESP32-WROVER-E 上落实「I2C」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
- 边界条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-classic-periph-011](./r01-esp32-classic-periph-011.md)

---

**上一篇**：[ESP32 classic 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP](./r01-esp32-classic-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 外设/寄存器速查表：TWAI (CAN 2.0)（ESP32-Dev](./r01-esp32-classic-periph-003.md)
