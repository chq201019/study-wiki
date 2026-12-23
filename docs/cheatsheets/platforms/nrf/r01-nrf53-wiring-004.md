---
title: "nRF5340 模块接线速查表：BME280/BMP280（nRF5340-DK (PCA10095)）"
description: "nRF5340 模块接线速查表：BME280/BMP280；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 模块接线速查表：BME280/BMP280（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：模块接线（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；电气要求：3.3V；地址 0x76/0x77；施工提示：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用。
2. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（确认触发）；电平/上拉/供电约束：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦；注意：强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO；边界条件：3.3V UART；有源天线；易错点：UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→P1.07，MOSI→P1.04，MISO→P1.05，SCK→P1.06；电气要求：3.3V；SD 卡电流峰值大；施工提示：Zephyr `sdhc`/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突。
5. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉；注意：Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
6. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑按供电；AVDD 噪声；易错点：GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L；电气要求：3.3V；120Ω 终端；施工提示：nRF52 无内置 CAN，需 SPI CAN 控制器（MCP2515/MCP2518FD）。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V 更安全；5V 输出需分压；注意：软件时序/定时器；读间隔；Zephyr sensor 自定义；上电前用万用表核对 VCC-GND 不短路。
9. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电；数据 3.3V 可能需电平转换；大电流独立供电；易错点：Zephyr led_strip API / PWM / SPI；PWM 实例按型号；电源去耦；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：TWIM 读写与中断；nRF52 供电 3.3V 逻辑非 5V。
11. **NFC 天线/标签** 接线：P0.09/P0.10→NFC 线圈（按型号），并联调谐电容；电平/上拉/供电约束：NFC-A 13.56MHz；线圈电感/电容匹配按参考设计；注意：使用 NFCT 时引脚不可 GPIO；Zephyr NFC API；天线远离金属；上电前用万用表核对 VCC-GND 不短路。
12. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：Zephyr input 子系统/gpio 中断；DK 板载按键低有效；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→P0.26，SCL→P0.27 | 3.3V；地址 0x76/0x77 | Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发） | 5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦 | 强电隔离；感性负载吸收；低功耗设备注意继电器线圈电流 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO | 3.3V UART；有源天线 | UARTE 接收 NMEA；Zephyr GNSS 库/custom；波特率 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→P1.07，MOSI→P1.04，MISO→P1.05，SCK→P1.06 | 3.3V；SD 卡电流峰值大 | Zephyr 'sdhc'/SPI SD 驱动或 FatFs；nRF52840 供电与卡电流；pin 冲突 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 上拉 | Zephyr w1-gpio 驱动；时序微秒级；长线屏蔽 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 模块逻辑按供电；AVDD 噪声 | GPIO 位操作/超采样；去噪校准；低功耗设备注意唤醒 |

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
    // 备注：BME280/BMP280；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

在 nRF5340-DK (PCA10095) 上落实「BME280/BMP280」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Zephyr sensor API 或自定义 TWIM 驱动；注意 DK 上 P0.26/27 是否有其他占用。
- 边界条件：5V 继电器模块；nRF GPIO 3.3V 驱动能力有限，建议 MOSFET/光耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-nrf53-wiring-001](./r01-nrf53-wiring-001.md)

---

**上一篇**：[nRF5340 模块接线速查表：HX711 称重（nRF5340 SoC (QKAA) · R0](./r01-nrf53-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 模块接线速查表：继电器模块（nRF5340 Audio DK](./r01-nrf53-wiring-005.md)
