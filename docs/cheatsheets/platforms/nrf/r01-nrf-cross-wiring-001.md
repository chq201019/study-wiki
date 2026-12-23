---
title: "nRF52/53/54 跨系列模块接线速查表：DS18B20（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列模块接线速查表：DS18B20；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 硬件设计指南与模块数据手册（2026-12 核验）"
---

# nRF52/53/54 跨系列模块接线速查表：DS18B20（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DS18B20**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 上拉；施工提示：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽。
2. **NFC 天线/标签** 接线：P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；电平/上拉/供电约束：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；注意：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属；上电前用万用表核对 VCC-GND 不短路。
3. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电；数据 3.3V 可能需电平转换；大电流独立供电；易错点：Zephyr led_strip API / PWM / SPI；PWM 实例按型号；电源去耦；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大独立供电；3.3V PWM；施工提示：Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落。
5. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉，公共端→GND；电平/上拉/供电约束：3.3V 上拉；RC 消抖；注意：Zephyr input 子系统/gpio 中断；DK 板载按键低有效；上电前用万用表核对 VCC-GND 不短路。
6. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；边界条件：3.3V；地址 0x76/0x77；易错点：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用；首次接线先只接电源与地，确认无发热再接入信号线。
7. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→P0.17，MOSI→P0.23，MISO→P0.24，SCK→P0.19；电气要求：3.3V；SD 卡电流峰值大；施工提示：Zephyr `sdhc`/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突。
8. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电平/上拉/供电约束：3.3V；地址可配；注意：TWIM 读写；Zephyr sensor；输入量程；上电前用万用表核对 VCC-GND 不短路。
9. **ST7789/ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCL→P0.19，SDA→P0.23，CS→P0.17，DC/RST→GPIO；边界条件：3.3V 逻辑；背光独立供电/PWM；易错点：SPIM + Zephyr display API；pin 与 CS 配置；刷新率；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HX711 称重**：推荐接线 VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：模块逻辑按供电；AVDD 噪声；施工提示：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒。
11. **MAX485 RS485** 接线：VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX3485 3.3V；MAX485 5V 需电平转换；注意：UARTE + GPIO DE 控制；120Ω 终端；nRF UARTE DMA 缓冲；上电前用万用表核对 VCC-GND 不短路。
12. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；边界条件：3.3V；120Ω 终端；易错点：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 | Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽 |
| NFC 天线/标签 | P0.09/P0.10→NFC 线圈（按型号），并联调谐电容 | NFC-A 13.56MHz；线圈电感/电容匹配按参考设计 | 使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO（经 330Ω/电平转换） | 5V 供电；数据 3.3V 可能需电平转换；大电流独立供电 | Zephyr led_strip API / PWM / SPI；PWM 实例按型号；电源去耦 |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大独立供电；3.3V PWM | Zephyr PWM API；注意 nRF52 PWM 外设实例/引脚；电源跌落 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 3.3V 上拉；RC 消抖 | Zephyr input 子系统/gpio 中断；DK 板载按键低有效 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；地址 0x76/0x77 | Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用 |

## 命令 / 代码片段

```c
/* nRF52/53/54 跨系列 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：DS18B20；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52/53/54 跨系列「DS18B20」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840 vs nRF5340 vs nRF54L15 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽。
- 边界条件：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「DS18B20」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DS18B20」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-nrf-cross-wiring-002](./r01-nrf-cross-wiring-002.md)

---

**上一篇**：[nRF52/53/54 跨系列工具链命令速查表：J-Link 命令（nRF52840 vs n](./r01-nrf-cross-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列模块接线速查表：HX711 称重（nRF52-DK vs nRF](./r01-nrf-cross-wiring-002.md)
