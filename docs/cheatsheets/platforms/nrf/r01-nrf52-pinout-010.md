---
title: "nRF52 引脚映射速查表：电气与驱动能力（nRF52）（nRF52840 Dongle (PCA10059)）"
description: "nRF52 引脚映射速查表：电气与驱动能力（nRF52）；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle (PCA10059) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF52 引脚映射速查表：电气与驱动能力（nRF52）（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（nRF52）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P0.20**（GPIO / SPI 按 DK 引脚表）：具体功能以 nRF52840-DK Hardware Guide 为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P0.19** 支持 GPIO / SPI SCK（DK 默认）；边界条件：SPIM 时钟；高速 SPI 缩短走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P1.00–P1.15**：复用/功能为 GPIO（nRF52840 扩展端口）；电气与使用约束：SPIM/TWIM/UARTE 可映射到 P1 端口；PSEL 寄存器配置引脚号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P0.13**（GPIO / LED1（DK）/ AIN 按型号）：DK LED 低电平点亮；PWM 常用引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源与去耦（nRF52）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.12**：复用/功能为 GPIO / Button2（DK）；电气与使用约束：DK 按键；外部中断配置 SENSE 边沿。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P0.17**（GPIO / SPI CSN（DK 默认））：SPIM 片选；低有效，上拉 10k 防误选；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P0.11** 支持 GPIO / Button1（DK）/ AIN 按型号；边界条件：DK 上按键到 GND，内部上拉；作普通 GPIO 时注意按键负载；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P0.04**：复用/功能为 GPIO / AIN2/AIN4 / 通用；电气与使用约束：通用；低功耗域保持由 POWER 寄存器配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（nRF52）**（UART TX=P0.06、RX=P0.08；I2C SDA=P0.26、SCL=P0.27；SPI MOSI=P0.23、SCK=P0.19）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（nRF52）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（nRF52） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.20 | GPIO / SPI 按 DK 引脚表 | 具体功能以 nRF52840-DK Hardware Guide 为准 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.19 | GPIO / SPI SCK（DK 默认） | SPIM 时钟；高速 SPI 缩短走线 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P1.00–P1.15 | GPIO（nRF52840 扩展端口） | SPIM/TWIM/UARTE 可映射到 P1 端口；PSEL 寄存器配置引脚号 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.13 | GPIO / LED1（DK）/ AIN 按型号 | DK LED 低电平点亮；PWM 常用引脚 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（nRF52） | VDD/GND/VDDA/IO 电压域与去耦 | 1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电气与驱动能力（nRF52）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52「电气与驱动能力（nRF52）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840 Dongle (PCA10059) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：具体功能以 nRF52840-DK Hardware Guide 为准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（nRF52）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（nRF52）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- nRF52 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-nrf52-pinout-002](./r01-nrf52-pinout-002.md)

---

**上一篇**：[nRF52 引脚映射速查表：P0.18（nRF52840-DK (PCA10056)](./r01-nrf52-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：引脚分配与 strapping 检查（nRF52）（nRF52-DK](./r01-nrf52-pinout-011.md)
