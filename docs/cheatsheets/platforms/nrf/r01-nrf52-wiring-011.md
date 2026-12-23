---
title: "nRF52 模块接线速查表：SG90/MG996R 舵机（nRF52-DK (PCA10040)）"
description: "nRF52 模块接线速查表：SG90/MG996R 舵机；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52-DK (PCA10040) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF52 模块接线速查表：SG90/MG996R 舵机（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM；施工提示：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
2. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉；注意：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485** — VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MAX3485 3.3V；MAX485 5V 需电平转换；易错点：UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V UART；有源天线；施工提示：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率。
5. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27；注意：nRF Connect SDK 用 devicetree i2c 节点与 `display_ssd1306`；确认引脚 pinctrl；上电前用万用表核对 VCC-GND 不短路。
6. **NFC 天线/标签** — P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；边界条件：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；易错点：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属；首次接线先只接电源与地，确认无发热再接入信号线。
7. **WS2812B 灯带**：推荐接线 VDD→5V，GND→GND，DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电；数据 3.3V 可能需电平转换；大电流独立供电；施工提示：Zephyr led_strip API / PWM / SPI；PWM 实例按型号；电源去耦。
8. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；地址可配；注意：TWIM 读写；Zephyr sensor；输入量程；上电前用万用表核对 VCC-GND 不短路。
9. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认触发）；边界条件：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；易错点：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；电气要求：3.3V；120Ω 终端；施工提示：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→P0.17，SCK→P0.19，MOSI→P0.23，MISO→P0.24，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大；注意：SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑按供电；AVDD 噪声；易错点：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立供电；3.3V PWM | Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 | Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX3485 3.3V；MAX485 5V 需电平转换 | UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27 | nRF Connect SDK 用 devicetree i2c 节点与 'display_ssd1306'；确认引脚 pinctrl |
| NFC 天线/标签 | P0.09/P0.10→NFC 线圈（按型号），并联调谐电容 | NFC-A 13.56MHz；线圈电感/电容匹配按参考设计 | 使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属 |

## 命令 / 代码片段

```c
/* nRF52 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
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

本表用于 nRF52 的「SG90/MG996R 舵机」核对：先确认供电/共地与 nRF52-DK (PCA10040) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
- 边界条件：3.3V；1-Wire 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SG90/MG996R 舵机」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SG90/MG996R 舵机」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- nRF52 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-nrf52-wiring-001](./r01-nrf52-wiring-001.md)

---

**上一篇**：[nRF52 模块接线速查表：WS2812B 灯带（nRF52840 Dongle (PCA100](./r01-nrf52-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：DHT22/DHT11（nRF52832 / nRF52810](./r01-nrf52-wiring-012.md)
