---
title: "ESP32-C3 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-C3-SuperMini）"
description: "ESP32-C3 外设/寄存器速查表：Flash / PSRAM (SPI0/1)；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：Flash / PSRAM (SPI0/1)（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash / PSRAM (SPI0/1)**：关键寄存器/接口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；配置与用法：外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；易错/边界：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配。
2. **I2S** 寄存器组：I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；使用要点：标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；限制条件：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置；初始化前先确认外设时钟/引脚复用与复位值。
3. **RISC-V 中断 / CLINT** — 配置入口 PLIC/CLINT（RISC-V 平台中断控制器）；ESP-IDF 抽象中断分配；外部 GPIO 中断通过 GPIO_INTR 配置；边界条件：与 Xtensa 中断分配不同；迁移时不要假设固定中断号；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **I2C**：关键寄存器/接口 I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；配置与用法：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；易错/边界：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟。
5. **eFuse** 寄存器组：EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；使用要点：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；限制条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用；初始化前先确认外设时钟/引脚复用与复位值。
6. **SPI (FSPI/HSPI/VSPI)** — 配置入口 SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Wi-Fi**：关键寄存器/接口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；配置与用法：802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；易错/边界：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置。
8. **USB Serial/JTAG** 寄存器组：USB_SERIAL_JTAG_CONF0_REG / USB_SERIAL_JTAG_EP1_CONF_REG；使用要点：GPIO18/19 为 D-/D+；支持下载、日志、JTAG 调试；限制条件：与 UART0 并存；烧录端口可能是 /dev/ttyACM0 或 /dev/ttyUSB0；注意 udev 规则；初始化前先确认外设时钟/引脚复用与复位值。
9. **LEDC / RMT** — 配置入口 LEDC 6 通道 / RMT 2 TX + 2 RX（按型号）；PWM 与 RMT 资源较少，按项目预算分配；边界条件：C3 的 LEDC/LED 通道资源与 S3 不同；WS2812 优先 SPI/RMT 但要查通道数；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC（classic/S2）**：关键寄存器/接口 DAC_DAC1/DAC2 或 RTC 数字寄存器；配置与用法：8-bit DAC 输出 GPIO25/26（classic）；S2 引脚按 datasheet；输出带载能力有限；易错/边界：S3/C3/C6 无 DAC；需要模拟输出改用 PWM+RC/I2C DAC/PWM 音频。
11. **TWAI (CAN 2.0)** 寄存器组：TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；使用要点：经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；限制条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；初始化前先确认外设时钟/引脚复用与复位值。
12. **LEDC (PWM)** — 配置入口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；边界条件：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Flash / PSRAM (SPI0/1) | SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表 | 外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区 | Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配 |
| I2S | I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG | 标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运 | ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置 |
| RISC-V 中断 / CLINT | PLIC/CLINT（RISC-V 平台中断控制器） | ESP-IDF 抽象中断分配；外部 GPIO 中断通过 GPIO_INTR 配置 | 与 Xtensa 中断分配不同；迁移时不要假设固定中断号 |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |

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
// 备注：Flash / PSRAM (SPI0/1)
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32-C3 的「Flash / PSRAM (SPI0/1)」往往牵涉时钟、复用与电平三处约束，ESP32-C3-SuperMini 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配。
- 边界条件：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「Flash / PSRAM (SPI0/1)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash / PSRAM (SPI0/1)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-c3-periph-011](./r01-esp32-c3-periph-011.md)

---

**上一篇**：[ESP32-C3 外设/寄存器速查表：低功耗 RTC/LP（ESP32-C3-DevKitM-1](./r01-esp32-c3-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 外设/寄存器速查表：eFuse（ESP32-C3-MINI-1](./r01-esp32-c3-periph-004.md)
