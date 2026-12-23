---
title: "nRF5340 模块接线速查表：继电器模块（nRF5340 Audio DK）"
description: "nRF5340 模块接线速查表：继电器模块；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF5340 模块接线速查表：继电器模块（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（确认触发）；电气要求：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；施工提示：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流。
2. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P1.06，SDA→P1.04，CS→P1.07，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；背光独立供电/PWM；注意：SPIM + Zephyr display API；pin 与 CS 配置；刷新率；上电前用万用表核对 VCC-GND 不短路。
3. **SG90/MG996R 舵机** — 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立供电；3.3V PWM；易错点：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MAX485 RS485**：推荐接线 VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX3485 3.3V；MAX485 5V 需电平转换；施工提示：UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲。
5. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05；边界条件：3.3V；10uF+100nF 去耦；易错点：SPIM + GPIO；注意 nRF52 自身已有 2.4GHz Radio，通常不叠加 NRF24L01；首次接线先只接电源与地，确认无发热再接入信号线。
7. **LED/蜂鸣器/PWM**：推荐接线 GPIO→限流电阻/MOSFET→负载，GND→GND；电气要求：3.3V GPIO 驱动有限；感性负载加二极管；施工提示：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光。
8. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27；注意：nRF Connect SDK 用 devicetree i2c 节点与 `display_ssd1306`；确认引脚 pinctrl；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05，DIO0/RESET→GPIO；电气要求：3.3V；发射电流大；施工提示：SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估。
11. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；电平/上拉/供电约束：3.3V；120Ω 终端；注意：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）；上电前用万用表核对 VCC-GND 不短路。
12. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；边界条件：3.3V；地址可配；易错点：TWIM 读写；Zephyr sensor；输入量程；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发） | 5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦 | 强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P1.06，SDA→P1.04，CS→P1.07，DC/RST→GPIO | 3.3V 逻辑；背光独立供电/PWM | SPIM + Zephyr display API；pin 与 CS 配置；刷新率 |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立供电；3.3V PWM | Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX3485 3.3V；MAX485 5V 需电平转换 | UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；地址 0x76/0x77 | Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05 | 3.3V；10uF+100nF 去耦 | SPIM + GPIO；注意 nRF52 自身已有 2.4GHz Radio，通常不叠加 NRF24L01 |

## 命令 / 代码片段

```c
/* nRF5340 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：继电器模块；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF5340 的「继电器模块」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF5340 Audio DK 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流。
- 边界条件：3.3V 逻辑；背光独立供电/PWM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-nrf53-wiring-003](./r01-nrf53-wiring-003.md)

---

**上一篇**：[nRF5340 模块接线速查表：BME280/BMP280（nRF5340-DK (PCA100](./r01-nrf53-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 API 对照速查表：BLE 自定义 GATT（nRF54L15-DK (PCA101](./r01-nrf54-api-001.md)
