---
title: "ESP32-C6 外设/寄存器速查表：I2C（ESP32-C6-MINI-1）"
description: "ESP32-C6 外设/寄存器速查表：I2C；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：I2C（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C**：关键寄存器/接口 I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；配置与用法：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；易错/边界：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
2. **Wi-Fi 6 (802.11ax)** 寄存器组：WIFI_MAC / WIFI_BB / WIFI_PHY（按 TRM）；使用要点：支持 OFDMA/MU-MIMO 等 Wi-Fi 6 特性（按固件/配置）；限制条件：Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n；初始化前先确认外设时钟/引脚复用与复位值。
3. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USB OTG / Serial-JTAG**：关键寄存器/接口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；配置与用法：S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；易错/边界：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护。
5. **GDMA** 寄存器组：DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；使用要点：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；限制条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2S** — 配置入口 I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；边界条件：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USB Serial/JTAG**：关键寄存器/接口 USB_SERIAL_JTAG_*；配置与用法：GPIO12/13 为 D-/D+；易错/边界：与 UART0 独立；下载/日志设备节点可能为 /dev/ttyACM0。
8. **RMT** 寄存器组：RMT_CHnCONF0_REG / RMT_CHnCONF1_REG / RMT_CHnSTATUS_REG / RMT_CHnDATA_REG；使用要点：红外收发/WS2812 等自定义脉冲时序；支持载波与内存块（RAM）；限制条件：通道与内存块有限；新 IDF 用 rmt_tx/rmt_rx 新 API，旧 API 已弃用；初始化前先确认外设时钟/引脚复用与复位值。
9. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **WDT**：关键寄存器/接口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；配置与用法：主看门狗与 RTC 看门狗；写保护需先写 key；易错/边界：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖。
11. **eFuse** 寄存器组：EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；使用要点：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；限制条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用；初始化前先确认外设时钟/引脚复用与复位值。
12. **Flash / PSRAM (SPI0/1)** — 配置入口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；边界条件：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| Wi-Fi 6 (802.11ax) | WIFI_MAC / WIFI_BB / WIFI_PHY（按 TRM） | 支持 OFDMA/MU-MIMO 等 Wi-Fi 6 特性（按固件/配置） | Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| USB OTG / Serial-JTAG | USB_DWC_* / USB_SERIAL_JTAG_* 寄存器 | S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置 | USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护 |
| GDMA | DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG | 通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式 | 外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性 |
| I2S | I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG | 标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运 | ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置 |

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
// 备注：I2C
```

## 使用与核验建议

本页聚焦 ESP32-C6 的「I2C」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C6-MINI-1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
- 边界条件：Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-c6-periph-013](./r01-esp32-c6-periph-013.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C6-DevKit](./r01-esp32-c6-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：eFuse（ESP32-C6-WROOM-1 ·](./r01-esp32-c6-periph-005.md)
