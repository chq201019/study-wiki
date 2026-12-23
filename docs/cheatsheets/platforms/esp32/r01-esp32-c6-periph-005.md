---
title: "ESP32-C6 外设/寄存器速查表：eFuse（ESP32-C6-WROOM-1）"
description: "ESP32-C6 外设/寄存器速查表：eFuse；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C6 外设/寄存器速查表：eFuse（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
2. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO / IO_MUX** — 配置入口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；边界条件：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **LEDC (PWM)**：关键寄存器/接口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；配置与用法：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；易错/边界：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约。
5. **I2C** 寄存器组：I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG；使用要点：ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用；限制条件：需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟；初始化前先确认外设时钟/引脚复用与复位值。
6. **USB Serial/JTAG** — 配置入口 USB_SERIAL_JTAG_*；GPIO12/13 为 D-/D+；边界条件：与 UART0 独立；下载/日志设备节点可能为 /dev/ttyACM0；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC_GPIO**：关键寄存器/接口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；配置与用法：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；易错/边界：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
8. **WDT** 寄存器组：WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；使用要点：主看门狗与 RTC 看门狗；写保护需先写 key；限制条件：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖；初始化前先确认外设时钟/引脚复用与复位值。
9. **Touch / PCNT / MCPWM / LCD_CAM** — 配置入口 RTC_IO_TOUCH_* / PCNT_* / MCPWM_* / LCD_CAM_*（按型号）；classic/S2/S3 有触摸（S3 有）；PCNT 脉冲计数；MCPWM 电机控制；S3 有 LCD_CAM 摄像头/屏幕接口；边界条件：按型号外设矩阵确认是否存在；C3/C6 无触摸/MCPWM；P4 有 MIPI；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Flash / PSRAM (SPI0/1)**：关键寄存器/接口 SPI_MEM_CTRL_REG / SPI_MEM_CMD_REG / SPI_MEM_CACHE_* / MMU 表；配置与用法：外部 SPI Flash/PSRAM 映射到地址空间；XIP 执行；分区表与 OTA 数据分区；易错/边界：Flash/PSRAM 占用 GPIO（classic 6–11；S3 26–37）；Octal PSRAM 占用更多引脚；分区表需匹配。
11. **HMAC / AES / SHA / RSA / RNG** 寄存器组：HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；使用要点：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；限制条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；初始化前先确认外设时钟/引脚复用与复位值。
12. **Wi-Fi** — 配置入口 WIFI_MAC / WIFI_BASEBAND / WIFI_FE / 射频校准数据（eFuse）；802.11 b/g/n；C6 支持 Wi-Fi 6；AP/STA/混杂模式；配网与低功耗模式；边界条件：射频认证/天线净空；发射峰值电流大；Wi-Fi 与 ADC2/BLE 共存需配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |
| SPI (FSPI/HSPI/VSPI) | SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG | 支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用 | ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚 |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| LEDC (PWM) | LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG | 高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO | 通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约 |
| I2C | I2C_SCL_LOW_REG / I2C_SCL_HIGH_REG / I2C_SDA_HOLD_REG / I2C_CTR_REG / I2C_CMD_REG | ESP-IDF v5 新 i2c_master/i2c_slave 驱动推荐；旧 i2c_param_config/i2c_master_write_byte 仍可用但将弃用 | 需外部上拉；多从机地址冲突；长线降低速率；总线挂死需恢复 9 时钟 |
| USB Serial/JTAG | USB_SERIAL_JTAG_* | GPIO12/13 为 D-/D+ | 与 UART0 独立；下载/日志设备节点可能为 /dev/ttyACM0 |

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
// 备注：eFuse
```

## 使用与核验建议

用于 ESP32-C6 项目评审时，可按「eFuse」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-C6-WROOM-1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
- 边界条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「eFuse」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「eFuse」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-c6-periph-001](./r01-esp32-c6-periph-001.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：I2C（ESP32-C6-MINI-1](./r01-esp32-c6-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：USB Serial/JTAG（ESP32-C6-DevK](./r01-esp32-c6-periph-006.md)
