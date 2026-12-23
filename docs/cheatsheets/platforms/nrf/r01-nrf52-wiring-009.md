---
title: "nRF52 模块接线速查表：NFC 天线/标签（nRF52840-DK (PCA10056)）"
description: "nRF52 模块接线速查表：NFC 天线/标签；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF52 模块接线速查表：NFC 天线/标签（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NFC 天线/标签**：推荐接线 P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；电气要求：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；施工提示：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属。
2. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX3485 3.3V；MAX485 5V 需电平转换；注意：UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认触发）；边界条件：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；易错点：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **LED/蜂鸣器/PWM**：推荐接线 GPIO→限流电阻/MOSFET→负载，GND→GND；电气要求：3.3V GPIO 驱动有限；感性负载加二极管；施工提示：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光。
5. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 更安全；5V 输出需分压；注意：软件时序/定时器；读间隔；Zephyr sensor 自定义；上电前用万用表核对 VCC-GND 不短路。
6. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P0.17，SCK→P0.19，MOSI→P0.23，MISO→P0.24；边界条件：3.3V；10uF+100nF 去耦；易错点：SPIM + GPIO；注意 nRF52 自身已有 2.4GHz Radio，通常不叠加 NRF24L01；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P0.19，SDA→P0.23，CS→P0.17，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：SPIM + Zephyr display API；pin 与 CS 配置；刷新率。
8. **SG90/MG996R 舵机** 接线：5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立供电；3.3V PWM；注意：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V；首次接线先只接电源与地，确认无发热再接入信号线。
10. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电气要求：3.3V；地址可配；施工提示：TWIM 读写；Zephyr sensor；输入量程。
11. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→P0.17，MOSI→P0.23，MISO→P0.24，SCK→P0.19；电平/上拉/供电约束：3.3V；SD 卡电流峰值大；注意：Zephyr `sdhc`/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa** — VCC→3V3，GND→GND，NSS→P0.17，SCK→P0.19，MOSI→P0.23，MISO→P0.24，DIO0/RESET→GPIO；边界条件：3.3V；发射电流大；易错点：SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| NFC 天线/标签 | P0.09/P0.10→NFC 线圈（按型号），并联调谐电容 | NFC-A 13.56MHz；线圈电感/电容匹配按参考设计 | 使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX3485 3.3V；MAX485 5V 需电平转换 | UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发） | 5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦 | 强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流 |
| LED/蜂鸣器/PWM | GPIO→限流电阻/MOSFET→负载，GND→GND | 3.3V GPIO 驱动有限；感性负载加二极管 | Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 3.3V 更安全；5V 输出需分压 | 软件时序/定时器；读间隔；Zephyr sensor 自定义 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→P0.17，SCK→P0.19，MOSI→P0.23，MISO→P0.24 | 3.3V；10uF+100nF 去耦 | SPIM + GPIO；注意 nRF52 自身已有 2.4GHz Radio，通常不叠加 NRF24L01 |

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
    // 备注：NFC 天线/标签；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52「NFC 天线/标签」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840-DK (PCA10056) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属。
- 边界条件：MAX3485 3.3V；MAX485 5V 需电平转换。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「NFC 天线/标签」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NFC 天线/标签」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[nRF52 模块接线速查表：HC-SR04（nRF52832 / nRF52810 ·](./r01-nrf52-wiring-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：WS2812B 灯带（nRF52840 Dongle (PCA100](./r01-nrf52-wiring-010.md)
