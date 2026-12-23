---
title: "nRF52 模块接线速查表：MPU6050（nRF52-DK (PCA10040)）"
description: "nRF52 模块接线速查表：MPU6050；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 模块接线速查表：MPU6050（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V。
2. **HX711 称重** 接线：VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑按供电；AVDD 噪声；注意：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 上拉；易错点：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→P0.17，MOSI→P0.23，MISO→P0.24，SCK→P0.19；电气要求：3.3V；SD 卡电流峰值大；施工提示：Zephyr `sdhc`/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突。
5. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27；注意：nRF Connect SDK 用 devicetree i2c 节点与 `display_ssd1306`；确认引脚 pinctrl；上电前用万用表核对 VCC-GND 不短路。
6. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；边界条件：ECHO 5V 需分压；3.3V 版本可直接；易错点：GPIO 中断/定时器测脉宽；Zephyr sensor 自定义驱动；首次接线先只接电源与地，确认无发热再接入信号线。
7. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V UART；有源天线；施工提示：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 更安全；5V 输出需分压；注意：软件时序/定时器；读间隔；Zephyr sensor 自定义；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大独立供电；3.3V PWM；易错点：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NFC 天线/标签**：推荐接线 P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；电气要求：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；施工提示：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属。
11. **LED/蜂鸣器/PWM** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：3.3V GPIO 驱动有限；感性负载加二极管；注意：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；边界条件：3.3V；地址 0x76/0x77；易错点：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MPU6050 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO | 3.3V；地址 0x68/0x69 | TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑按供电；AVDD 噪声 | GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 | Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P0.17，MOSI→P0.23，MISO→P0.24，SCK→P0.19 | 3.3V；SD 卡电流峰值大 | Zephyr 'sdhc'/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27 | nRF Connect SDK 用 devicetree i2c 节点与 'display_ssd1306'；确认引脚 pinctrl |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 需分压；3.3V 版本可直接 | GPIO 中断/定时器测脉宽；Zephyr sensor 自定义驱动 |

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
    // 备注：MPU6050；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF52 的「MPU6050」核对：先确认供电/共地与 nRF52-DK (PCA10040) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V。
- 边界条件：模块逻辑按供电；AVDD 噪声。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「MPU6050」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MPU6050」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-nrf52-wiring-010](./r01-nrf52-wiring-010.md)

---

**上一篇**：[nRF52 模块接线速查表：microSD（SPI）（nRF52840 Dongle (PCA1](./r01-nrf52-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：SX1278 LoRa（nRF52832 / nRF52810](./r01-nrf52-wiring-004.md)
