---
title: "nRF52 引脚映射速查表：P0.20（nRF52840-DK (PCA10056)）"
description: "nRF52 引脚映射速查表：P0.20；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF52 引脚映射速查表：P0.20（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P0.20**：复用/功能为 GPIO / SPI 按 DK 引脚表；电气与使用约束：具体功能以 nRF52840-DK Hardware Guide 为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **VDD / GND / VBUS / NFC**（电源与模拟地）：nRF52840 供电 1.7–5.5V；USB 5V 经板载稳压；NFC 天线需匹配网络；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P0.18** 支持 RESET / GPIO（DK 复位脚）；边界条件：nRF52840-DK RESET 按钮；作 GPIO 需修改 UICR/熔丝配置，慎用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P0.06**：复用/功能为 GPIO / UART TXD（DK 虚拟串口）；电气与使用约束：nRF52840-DK 默认 TX 到板载 J-Link VCOM；接外部模块时避免冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P0.03**（GPIO / AIN1/AIN3 / 通用）：外接 5V 需电平转换；驱动能力可配 PIN_CNF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P0.09** 支持 NFC1 / GPIO（NFC 天线引脚）；边界条件：使用 NFC 时不可作 GPIO；作 GPIO 需配置 NFCT 关闭；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（nRF52）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（nRF52）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P0.23** 支持 GPIO / SPI MOSI（DK 默认）；边界条件：SPIM MOSI；与主控 3.3V 电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P0.19**：复用/功能为 GPIO / SPI SCK（DK 默认）；电气与使用约束：SPIM 时钟；高速 SPI 缩短走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P0.29 / P0.30 / P0.31**（GPIO / AIN5/AIN6/AIN7（按型号封装））：模拟输入；DK 排针部分引出，查 pin map；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P0.24** 支持 GPIO / SPI MISO（DK 默认）/ Button4；边界条件：DK 上 Button4 占用？以 DK 原理图为准；SPIM MISO 常用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P0.20 | GPIO / SPI 按 DK 引脚表 | 具体功能以 nRF52840-DK Hardware Guide 为准 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| VDD / GND / VBUS / NFC | 电源与模拟地 | nRF52840 供电 1.7–5.5V；USB 5V 经板载稳压；NFC 天线需匹配网络 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.18 | RESET / GPIO（DK 复位脚） | nRF52840-DK RESET 按钮；作 GPIO 需修改 UICR/熔丝配置，慎用 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.06 | GPIO / UART TXD（DK 虚拟串口） | nRF52840-DK 默认 TX 到板载 J-Link VCOM；接外部模块时避免冲突 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.03 | GPIO / AIN1/AIN3 / 通用 | 外接 5V 需电平转换；驱动能力可配 PIN_CNF | 按 nRF52 数据手册确认默认功能/上下拉后使用 |
| P0.09 | NFC1 / GPIO（NFC 天线引脚） | 使用 NFC 时不可作 GPIO；作 GPIO 需配置 NFCT 关闭 | 按 nRF52 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P0.20；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF52 的「P0.20」检查单：硬件上先查 nRF52840-DK (PCA10056) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：具体功能以 nRF52840-DK Hardware Guide 为准。
- 边界条件：nRF52840 供电 1.7–5.5V；USB 5V 经板载稳压；NFC 天线需匹配网络。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「P0.20」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P0.20」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf52-pinout-019](./r01-nrf52-pinout-019.md)

---

**上一篇**：[nRF52 引脚映射速查表：Flash/PSRAM/存储占用（nRF52）（nRF52832 /](./r01-nrf52-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：P0.07（nRF52840 Dongle (PCA10059)](./r01-nrf52-pinout-006.md)
