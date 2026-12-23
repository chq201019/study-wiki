---
title: "nRF54 模块接线速查表：SG90/MG996R 舵机（nRF54H20）"
description: "nRF54 模块接线速查表：SG90/MG996R 舵机；适用 nRF54H20 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF54 模块接线速查表：SG90/MG996R 舵机（nRF54H20）

> **适用型号/版本**：nRF54（代表型号：nRF54H20）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM；施工提示：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
2. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07；电平/上拉/供电约束：3.3V；地址 0x76/0x77；注意：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认触发）；边界条件：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；易错点：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07；电气要求：3.3V；地址可配；施工提示：TWIM 读写；Zephyr sensor；输入量程。
5. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；电平/上拉/供电约束：3.3V；120Ω 终端；注意：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率；首次接线先只接电源与地，确认无发热再接入信号线。
7. **NFC 天线/标签**：推荐接线 P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；电气要求：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；施工提示：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属。
8. **ST7789/ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→P1.10，SDA→P1.08，CS→P1.11，DC/RST→GPIO；电平/上拉/供电约束：3.3V 逻辑；背光独立供电/PWM；注意：SPIM + Zephyr display API；pin 与 CS 配置；刷新率；上电前用万用表核对 VCC-GND 不短路。
9. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉；易错点：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07；电气要求：3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27；施工提示：nRF Connect SDK 用 devicetree i2c 节点与 `display_ssd1306`；确认引脚 pinctrl。
11. **LED/蜂鸣器/PWM** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：3.3V GPIO 驱动有限；感性负载加二极管；注意：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光；上电前用万用表核对 VCC-GND 不短路。
12. **MPU6050** — VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立供电；3.3V PWM | Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07 | 3.3V；地址 0x76/0x77 | Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发） | 5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦 | 强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07 | 3.3V；地址可配 | TWIM 读写；Zephyr sensor；输入量程 |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L | 3.3V；120Ω 终端 | nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD） |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率 |

## 命令 / 代码片段

```c
/* nRF54 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：SG90/MG996R 舵机；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF54 的「SG90/MG996R 舵机」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF54H20 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
- 边界条件：3.3V；地址 0x76/0x77。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-nrf54-wiring-002](./r01-nrf54-wiring-002.md)

---

**上一篇**：[nRF54 模块接线速查表：NRF24L01+（nRF54L05）](./r01-nrf54-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列 API 对照速查表：UART 收发（nRF52840 vs nR](./r01-nrf-cross-api-001.md)
