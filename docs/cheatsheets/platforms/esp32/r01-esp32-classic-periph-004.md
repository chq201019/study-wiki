---
title: "ESP32 classic 外设/寄存器速查表：RNG / 模拟比较器 / 温度（ESP32-PICO-D4）"
description: "ESP32 classic 外设/寄存器速查表：RNG / 模拟比较器 / 温度；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32 classic 外设/寄存器速查表：RNG / 模拟比较器 / 温度（ESP32-PICO-D4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RNG / 模拟比较器 / 温度**：关键寄存器/接口 RNG_* / APB_SARADC / 内部温度传感器；配置与用法：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；易错/边界：内部温度不适合作为精密测温；量产需外置温度传感器校准。
2. **eFuse** 寄存器组：EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；使用要点：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；限制条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用；初始化前先确认外设时钟/引脚复用与复位值。
3. **HMAC / AES / SHA / RSA / RNG** — 配置入口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；边界条件：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Touch 传感器**：关键寄存器/接口 RTC_IO_TOUCH_... 寄存器；GPIO4/0/2/15/13/14/12/27/33/32/16/17 等；配置与用法：电容触摸；易受湿度/地平面/线长影响；需基线校准；易错/边界：S3/C3/C6 无电容触摸外设；跨型号迁移需去掉或外接触摸芯片。
5. **TWAI（CAN 2.0）** 寄存器组：TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_CMD_REG；使用要点：与 CAN 收发器（3.3V SN65HVD230）连接；需 120Ω 终端；经典 ESP32 支持 TWAI；限制条件：TWAI 不是 CAN-FD；总线错误计数与 bus-off 恢复需处理；初始化前先确认外设时钟/引脚复用与复位值。
6. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Bluetooth LE / Classic**：关键寄存器/接口 BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；配置与用法：classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；易错/边界：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一。
8. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
9. **RTC / PMU 低功耗** — 配置入口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC**：关键寄存器/接口 DAC_DAC1/DAC2 8-bit 数字寄存器（RTC 域）；配置与用法：GPIO25=DAC1、GPIO26=DAC2；8-bit 分辨率；输出带载弱需运放缓冲；易错/边界：ESP32-S3/C3/C6 无 DAC；迁移时改用 PWM/I2C DAC。
11. **TWAI (CAN 2.0)** 寄存器组：TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；使用要点：经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；限制条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB OTG / Serial-JTAG** — 配置入口 USB_DWC_* / USB_SERIAL_JTAG_* 寄存器；S2/S3 支持 USB OTG 1.1；C3/C6/S3 支持 USB Serial/JTAG；设备/主机模式与 PHY 配置；边界条件：USB D-/D+ 占用固定 GPIO；使用 USB 时不可作普通 IO；需 3.3V 与 ESD 防护；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RNG / 模拟比较器 / 温度 | RNG_* / APB_SARADC / 内部温度传感器 | 真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号） | 内部温度不适合作为精密测温；量产需外置温度传感器校准 |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |
| HMAC / AES / SHA / RSA / RNG | HMAC_* / AES_* / SHA_* / RSA_* / RNG_* | 硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设 | 安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份 |
| Touch 传感器 | RTC_IO_TOUCH_... 寄存器；GPIO4/0/2/15/13/14/12/27/33/32/16/17 等 | 电容触摸；易受湿度/地平面/线长影响；需基线校准 | S3/C3/C6 无电容触摸外设；跨型号迁移需去掉或外接触摸芯片 |
| TWAI（CAN 2.0） | TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_CMD_REG | 与 CAN 收发器（3.3V SN65HVD230）连接；需 120Ω 终端；经典 ESP32 支持 TWAI | TWAI 不是 CAN-FD；总线错误计数与 bus-off 恢复需处理 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |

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
// 备注：RNG / 模拟比较器 / 温度
```

## 使用与核验建议

用于 ESP32 classic 项目评审时，可按「RNG / 模拟比较器 / 温度」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-PICO-D4 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：内部温度不适合作为精密测温；量产需外置温度传感器校准。
- 边界条件：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「RNG / 模拟比较器 / 温度」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RNG / 模拟比较器 / 温度」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-classic-periph-003](./r01-esp32-classic-periph-003.md)

---

**上一篇**：[ESP32 classic 外设/寄存器速查表：TWAI (CAN 2.0)（ESP32-Dev](./r01-esp32-classic-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 外设/寄存器速查表：SPI (FSPI/HSPI/VSPI)（ESP](./r01-esp32-classic-periph-005.md)
