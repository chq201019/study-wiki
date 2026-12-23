---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：eFuse（ESP32-H2）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：eFuse；适用 ESP32-H2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：eFuse（ESP32-H2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-H2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **eFuse**：关键寄存器/接口 EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器；配置与用法：存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等；易错/边界：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
2. **C5 双频 Wi-Fi** 寄存器组：Wi-Fi 6 2.4/5 GHz（按型号与 SDK 支持）；使用要点：5GHz 射频与天线匹配、认证要求高；选型确认 SDK 稳定版支持；限制条件：早期芯片/文档版本差异大；以官方 Datasheet 与 IDF release notes 为准；初始化前先确认外设时钟/引脚复用与复位值。
3. **UART** — 配置入口 UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；边界条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **WDT**：关键寄存器/接口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；配置与用法：主看门狗与 RTC 看门狗；写保护需先写 key；易错/边界：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖。
5. **H2 802.15.4 / BLE** 寄存器组：IEEE802154 / BLE 5 / Thread / Zigbee；使用要点：适合 Matter/Thread 终端；无 Wi-Fi，需网关；限制条件：协议栈内存占用与低功耗参数需实测；初始化前先确认外设时钟/引脚复用与复位值。
6. **RTC_GPIO** — 配置入口 RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2S**：关键寄存器/接口 I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；配置与用法：标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；易错/边界：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置。
8. **P4 应用处理器特性** 寄存器组：MIPI-DSI/CSI、ISP、H.264/JPEG、千兆以太网、USB 2.0 HS（按型号）；使用要点：P4 无内置 Wi-Fi/BLE，需外接 ESP32-C6/模组作为无线协处理器；限制条件：P4 内存/电源设计复杂；不是传统 MCU 替换品，需 Linux/RTOS 选型评估；初始化前先确认外设时钟/引脚复用与复位值。
9. **RTC / PMU 低功耗** — 配置入口 RTC_CNTL_OPTIONS0_REG / RTC_CNTL_STATE0_REG / RTC_CNTL_TIMER1_REG；PMU_*（C3/C6）；深睡/Light-sleep/Modem-sleep；唤醒源（定时器/GPIO/触摸/UART）与 RTC 内存保持；边界条件：唤醒源与电流随型号不同；外设漏电/上拉/稳压器需一并优化；调试器连接影响电流测量；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **HMAC / AES / SHA / RSA / RNG**：关键寄存器/接口 HMAC_* / AES_* / SHA_* / RSA_* / RNG_*；配置与用法：硬件加解密与安全启动；密钥可存 eFuse 或 HMAC 外设；易错/边界：安全启动/Flash 加密启用后烧录与调试流程改变；密钥不可泄露且需备份。
11. **SPI (FSPI/HSPI/VSPI)** 寄存器组：SPI_CMD_REG / SPI_CTRL_REG / SPI_CLK_DIV_REG / SPI_DMA_CONF_REG / SPI_W0_REG；使用要点：支持 Flash QSPI/Octal、DMA 传输、多从机（每从机独立配置）；SPI2_HOST 通用；限制条件：ESP32 classic 有 HSPI/VSPI；S3/C3/C6 以 GPSPI2 为主；Flash 占用 SPI0/1 引脚；初始化前先确认外设时钟/引脚复用与复位值。
12. **TWAI (CAN 2.0)** — 配置入口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；边界条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| eFuse | EFUSE_BLK0_RDATAx / EFUSE_BLK1–10 编程寄存器 | 存 MAC、校准、Flash 电压、安全启动/Flash 加密密钥、JTAG 禁用等 | eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用 |
| C5 双频 Wi-Fi | Wi-Fi 6 2.4/5 GHz（按型号与 SDK 支持） | 5GHz 射频与天线匹配、认证要求高；选型确认 SDK 稳定版支持 | 早期芯片/文档版本差异大；以官方 Datasheet 与 IDF release notes 为准 |
| UART | UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG | UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号） | GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源 |
| WDT | WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG | 主看门狗与 RTC 看门狗；写保护需先写 key | 看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖 |
| H2 802.15.4 / BLE | IEEE802154 / BLE 5 / Thread / Zigbee | 适合 Matter/Thread 终端；无 Wi-Fi，需网关 | 协议栈内存占用与低功耗参数需实测 |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |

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
// 备注：eFuse
```

## 使用与核验建议

用于 ESP32-C2/C5/C61/H2/P4 项目评审时，可按「eFuse」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-H2 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：eFuse 只能从 0 写 1，不可逆；误烧安全启动/加密/读保护会导致芯片无法使用。
- 边界条件：早期芯片/文档版本差异大；以官方 Datasheet 与 IDF release notes 为准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「eFuse」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「eFuse」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-others-periph-011](./r01-esp32-others-periph-011.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：型号专属外设（ESP32-C61](./r01-esp32-others-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC (PWM)（ESP32](./r01-esp32-others-periph-010.md)
