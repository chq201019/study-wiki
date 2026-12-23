---
title: "nRF54 模块接线速查表：DHT22/DHT11（nRF54L15-DK (PCA10156)）"
description: "nRF54 模块接线速查表：DHT22/DHT11；适用 nRF54L15-DK (PCA10156) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15-DK (PCA10156) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF54 模块接线速查表：DHT22/DHT11（nRF54L15-DK (PCA10156)）

> **适用型号/版本**：nRF54（代表型号：nRF54L15-DK (PCA10156)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15-DK (PCA10156)（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：3.3V 更安全；5V 输出需分压；施工提示：软件时序/定时器；读间隔；Zephyr sensor 自定义。
2. **HX711 称重** 接线：VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：模块逻辑按供电；AVDD 噪声；注意：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒；上电前用万用表核对 VCC-GND 不短路。
3. **HC-SR04** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；边界条件：ECHO 5V 需分压；3.3V 版本可直接；易错点：GPIO 中断/定时器测脉宽；Zephyr sensor 自定义驱动；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机噪声；施工提示：Zephyr PWM/GPIO；nRF52 PWM 实例；电池供电电流预算。
5. **LED/蜂鸣器/PWM** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：3.3V GPIO 驱动有限；感性负载加二极管；注意：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光；上电前用万用表核对 VCC-GND 不短路。
6. **NFC 天线/标签** — P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；边界条件：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；易错点：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；电气要求：3.3V；120Ω 终端；施工提示：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）。
8. **WS2812B 灯带** 接线：VDD→5V，GND→GND，DIN→GPIO（经 330Ω/电平转换）；电平/上拉/供电约束：5V 供电；数据 3.3V 可能需电平转换；大电流独立供电；注意：Zephyr led_strip API / PWM / SPI；PWM 实例按型号；电源去耦；上电前用万用表核对 VCC-GND 不短路。
9. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→P1.06，SCL→P1.07；边界条件：3.3V；地址可配；易错点：TWIM 读写；Zephyr sensor；输入量程；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P1.10，SDA→P1.08，CS→P1.11，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：SPIM + Zephyr display API；pin 与 CS 配置；刷新率。
11. **SG90/MG996R 舵机** 接线：5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立供电；3.3V PWM；注意：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：Zephyr input 子系统/gpio 中断；DK 板载按键低有效；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 3.3V 更安全；5V 输出需分压 | 软件时序/定时器；读间隔；Zephyr sensor 自定义 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑按供电；AVDD 噪声 | GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 需分压；3.3V 版本可直接 | GPIO 中断/定时器测脉宽；Zephyr sensor 自定义驱动 |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机噪声 | Zephyr PWM/GPIO；nRF52 PWM 实例；电池供电电流预算 |
| LED/蜂鸣器/PWM | GPIO→限流电阻/MOSFET→负载，GND→GND | 3.3V GPIO 驱动有限；感性负载加二极管 | Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光 |
| NFC 天线/标签 | P0.09/P0.10→NFC 线圈（按型号），并联调谐电容 | NFC-A 13.56MHz；线圈电感/电容匹配按参考设计 | 使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属 |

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
    // 备注：DHT22/DHT11；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF54 的「DHT22/DHT11」核对：先确认供电/共地与 nRF54L15-DK (PCA10156) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：软件时序/定时器；读间隔；Zephyr sensor 自定义。
- 边界条件：模块逻辑按供电；AVDD 噪声。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/DHT11」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/DHT11」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-nrf54-wiring-003](./r01-nrf54-wiring-003.md)

---

**上一篇**：[nRF54 工具链命令速查表：Zephyr 环境导出（nRF54L15）](./r01-nrf54-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 模块接线速查表：I2C OLED SSD1306（nRF54L15](./r01-nrf54-wiring-002.md)
