---
title: "ESP32-C6 外设/寄存器速查表：Wi-Fi 6 (802.11ax)（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 外设/寄存器速查表：Wi-Fi 6 (802.11ax)；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "ESP32-C6 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：Wi-Fi 6 (802.11ax)（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：外设/寄存器（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Wi-Fi 6 (802.11ax)**：关键寄存器/接口 WIFI_MAC / WIFI_BB / WIFI_PHY（按 TRM）；配置与用法：支持 OFDMA/MU-MIMO 等 Wi-Fi 6 特性（按固件/配置）；易错/边界：Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n。
2. **RTC_GPIO** 寄存器组：RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG；使用要点：RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问；限制条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）；初始化前先确认外设时钟/引脚复用与复位值。
3. **TWAI (CAN 2.0)** — 配置入口 TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG；经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式；边界条件：总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO / IO_MUX**：关键寄存器/接口 GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG；配置与用法：GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能；易错/边界：复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开。
5. **I2S** 寄存器组：I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG；使用要点：标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运；限制条件：ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置；初始化前先确认外设时钟/引脚复用与复位值。
6. **SYSTIMER / TIMG** — 配置入口 SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG；高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数；边界条件：IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **WDT**：关键寄存器/接口 WDTWPROTECT_REG / WDTConfig0_REG / WDTConfig1_REG / WDTFeed_REG；配置与用法：主看门狗与 RTC 看门狗；写保护需先写 key；易错/边界：看门狗在深睡/启动阶段行为不同；喂狗需在所有任务路径覆盖。
8. **GDMA** 寄存器组：DMA_IN_CONF_REG / DMA_OUT_CONF_REG / DMA_IN_LINK_REG / DMA_OUT_LINK_REG；使用要点：通用 DMA（S3/C6 等较新外设）用于 SPI/I2S/ADC/LCD/CAM 等；链表/突发模式；限制条件：外设 DMA 通道与内存对齐要求；Cache/PSRAM 访问需注意一致性；初始化前先确认外设时钟/引脚复用与复位值。
9. **Bluetooth LE / Classic** — 配置入口 BLE_CTRL / BLE_PHY / RADIO 寄存器（协议栈管理）；classic 支持 BT Classic + BLE 4.2；S2 无蓝牙；S3/C3/C6 支持 BLE；H2 支持 BLE+802.15.4；边界条件：协议栈占用内存大；Classic 蓝牙仅 classic ESP32 支持；Bluedroid/NimBLE 二选一；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **LEDC (PWM)**：关键寄存器/接口 LEDC_CHn_CONF0_REG / LEDC_CHn_HPOINT_REG / LEDC_TIMERn_CONF_REG / LEDC_DUTY_REG；配置与用法：高速/低速通道，支持渐变、占空比分辨率最高 20-bit（按型号），可映射到任意 GPIO；易错/边界：通道数按型号（classic 16 / S3 8 / C3 6 / C6 6）；LEDC 输出频率与分辨率互相制约。
11. **RNG / 模拟比较器 / 温度** 寄存器组：RNG_* / APB_SARADC / 内部温度传感器；使用要点：真随机数/内部温度（需校准，精度有限）/低功耗比较器（按型号）；限制条件：内部温度不适合作为精密测温；量产需外置温度传感器校准；初始化前先确认外设时钟/引脚复用与复位值。
12. **UART** — 配置入口 UART_CLKDIV_REG / UART_CONF0_REG / UART_CONF1_REG / UART_INT_ENA_REG / UART_FIFO_REG；UART0 默认日志/下载；UART1/UART2 通用（数量按型号）；支持 DMA/RS485 模式（按型号）；边界条件：GPIO 矩阵映射引脚；流控 CTS/RTS 可配；乱码先查波特率与时钟源；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Wi-Fi 6 (802.11ax) | WIFI_MAC / WIFI_BB / WIFI_PHY（按 TRM） | 支持 OFDMA/MU-MIMO 等 Wi-Fi 6 特性（按固件/配置） | Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n |
| RTC_GPIO | RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG | RTC 域 GPIO 可在深睡保持与作为唤醒源；支持 RTC 中断/ULP 访问 | 数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7） |
| TWAI (CAN 2.0) | TWAI_MODE_REG / TWAI_BUS_TIMING_0_REG / TWAI_BUS_TIMING_1_REG / TWAI_CMD_REG / TWAI_STATUS_REG | 经典 CAN 2.0B（非 CAN-FD）；需外部 3.3V CAN 收发器与 120Ω 终端；支持监听/自检模式 | 总线错误计数/bus-off 恢复；不是所有型号都有 TWAI（C2 等精简型号无） |
| GPIO / IO_MUX | GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG | GPIO 矩阵 + IO_MUX 选择直连外设；GPIO_PINn_REG 配置驱动强度、上下拉、输入使能 | 复位后多数 GPIO 为高阻；strapping 与 Flash/PSRAM 占用引脚要避开 |
| I2S | I2S_CONF_REG / I2S_CLKM_CONF_REG / I2S_FIFO_CONF_REG / I2S_INT_ENA_REG | 标准 I2S / TDM / PDM（按型号与 IDF 版本）；全双工音频；DMA 搬运 | ESP32 classic 有 I2S0/I2S1；S3/C3/C6 为 I2S0 通用（资源减少）；时钟源/引脚矩阵配置 |
| SYSTIMER / TIMG | SYSTIMER_CONF_REG / SYSTIMER_TARGET0_CONF_REG；TIMG_T0CONFIG_REG / TIMG_T0LOAD_REG | 高分辨率系统定时器；通用定时器组 0/1 用于报警/看门狗/计数 | IDF 封装 esp_timer 推荐；TIMG 看门狗（MWDT）配置不当会复位 |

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
// 备注：Wi-Fi 6 (802.11ax)
```

## 使用与核验建议

把本表当作 ESP32-C6 的「Wi-Fi 6 (802.11ax)」检查单：硬件上先查 ESP32-C6-DevKitC-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：Wi-Fi 6 特性依赖 AP 与 IDF 版本；旧路由器回退到 11n。
- 边界条件：数量有限（classic/S2/S3 约 GPIO0–21 中部分；C3/C6 仅 LP GPIO0–5/0–7）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「Wi-Fi 6 (802.11ax)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Wi-Fi 6 (802.11ax)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-esp32-c6-periph-009](./r01-esp32-c6-periph-009.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：RMT（ESP32-C6-WROOM-1](./r01-esp32-c6-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：GPIO / IO_MUX（ESP32-C6-DevKit](./r01-esp32-c6-periph-003.md)
