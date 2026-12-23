---
title: "nRF52 模块接线速查表：GPS NEO-6M（nRF52840-DK (PCA10056)）"
description: "nRF52 模块接线速查表：GPS NEO-6M；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 模块接线速查表：GPS NEO-6M（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电气要求：3.3V UART；有源天线；施工提示：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率。
2. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；边界条件：3.3V；地址 0x76/0x77；易错点：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（确认触发）；电气要求：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；施工提示：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流。
5. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX3485 3.3V；MAX485 5V 需电平转换；注意：UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲；上电前用万用表核对 VCC-GND 不短路。
6. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：Zephyr input 子系统/gpio 中断；DK 板载按键低有效；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电气要求：3.3V；4.7kΩ 上拉；nRF52840-DK 默认 TWI P0.26/P0.27；施工提示：nRF Connect SDK 用 devicetree i2c 节点与 `display_ssd1306`；确认引脚 pinctrl。
8. **SG90/MG996R 舵机** 接线：5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电平/上拉/供电约束：堵转电流大独立供电；3.3V PWM；注意：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落；上电前用万用表核对 VCC-GND 不短路。
9. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；边界条件：3.3V；120Ω 终端；易错点：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DS18B20**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 上拉；施工提示：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽。
11. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；地址可配；注意：TWIM 读写；Zephyr sensor；输入量程；上电前用万用表核对 VCC-GND 不短路。
12. **LED/蜂鸣器/PWM** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：3.3V GPIO 驱动有限；感性负载加二极管；易错点：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率 |
| MPU6050 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO | 3.3V；地址 0x68/0x69 | TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；地址 0x76/0x77 | Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发） | 5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦 | 强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流 |
| MAX485 RS485 | VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX3485 3.3V；MAX485 5V 需电平转换 | UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 3.3V 上拉；RC 消抖 | Zephyr input 子系统/gpio 中断；DK 板载按键低有效 |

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
    // 备注：GPS NEO-6M；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52「GPS NEO-6M」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840-DK (PCA10056) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率。
- 边界条件：3.3V；地址 0x68/0x69。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-nrf52-wiring-006](./r01-nrf52-wiring-006.md)

---

**上一篇**：[nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056](./r01-nrf52-toolchain-021.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：microSD（SPI）（nRF52840 Dongle (PCA1](./r01-nrf52-wiring-002.md)
