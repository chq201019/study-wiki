---
title: "nRF5340 模块接线速查表：SX1278 LoRa（nRF5340-DK (PCA10095)）"
description: "nRF5340 模块接线速查表：SX1278 LoRa；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF5340 模块接线速查表：SX1278 LoRa（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05，DIO0/RESET→GPIO；电气要求：3.3V；发射电流大；施工提示：SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；地址可配；注意：TWIM 读写；Zephyr sensor；输入量程；上电前用万用表核对 VCC-GND 不短路。
3. **LED/蜂鸣器/PWM** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：3.3V GPIO 驱动有限；感性负载加二极管；易错点：Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ST7789/ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→P1.06，SDA→P1.04，CS→P1.07，DC/RST→GPIO；电气要求：3.3V 逻辑；背光独立供电/PWM；施工提示：SPIM + Zephyr display API；pin 与 CS 配置；刷新率。
5. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；电平/上拉/供电约束：3.3V UART；有源天线；注意：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率；上电前用万用表核对 VCC-GND 不短路。
6. **NFC 天线/标签** — P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；边界条件：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；易错点：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 需分压；3.3V 版本可直接；施工提示：GPIO 中断/定时器测脉宽；Zephyr sensor 自定义驱动。
8. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉，公共端→GND；电平/上拉/供电约束：3.3V 上拉；RC 消抖；注意：Zephyr input 子系统/gpio 中断；DK 板载按键低有效；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑按供电；AVDD 噪声；易错点：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM；施工提示：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
11. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→P1.07，MOSI→P1.04，MISO→P1.05，SCK→P1.06；电平/上拉/供电约束：3.3V；SD 卡电流峰值大；注意：Zephyr `sdhc`/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突；上电前用万用表核对 VCC-GND 不短路。
12. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05；边界条件：3.3V；10uF+100nF 去耦；易错点：SPIM + GPIO；注意 nRF52 自身已有 2.4GHz Radio，通常不叠加 NRF24L01；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→P1.07，SCK→P1.06，MOSI→P1.04，MISO→P1.05，DIO0/RESET→GPIO | 3.3V；发射电流大 | SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；地址可配 | TWIM 读写；Zephyr sensor；输入量程 |
| LED/蜂鸣器/PWM | GPIO→限流电阻/MOSFET→负载，GND→GND | 3.3V GPIO 驱动有限；感性负载加二极管 | Zephyr pwm-leds/gpio-leds；DK LED 低电平点亮；低功耗调光 |
| ST7789/ILI9341 SPI TFT | VCC→3V3，GND→GND，SCL→P1.06，SDA→P1.04，CS→P1.07，DC/RST→GPIO | 3.3V 逻辑；背光独立供电/PWM | SPIM + Zephyr display API；pin 与 CS 配置；刷新率 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率 |
| NFC 天线/标签 | P0.09/P0.10→NFC 线圈（按型号），并联调谐电容 | NFC-A 13.56MHz；线圈电感/电容匹配按参考设计 | 使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属 |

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
    // 备注：SX1278 LoRa；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF5340 的「SX1278 LoRa」往往牵涉时钟、复用与电平三处约束，nRF5340-DK (PCA10095) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：SPIM + GPIO；nRF52840 可用；nRF54L 供电与 radio 共存需评估。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SX1278 LoRa」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SX1278 LoRa」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-nrf53-wiring-004](./r01-nrf53-wiring-004.md)

---

**上一篇**：[nRF5340 工具链命令速查表：板卡列表（nRF5340 Audio DK](./r01-nrf53-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 模块接线速查表：SG90/MG996R 舵机（nRF5340 Audio DK](./r01-nrf53-wiring-002.md)
