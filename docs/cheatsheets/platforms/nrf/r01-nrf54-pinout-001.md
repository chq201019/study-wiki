---
title: "nRF54 引脚映射速查表：NFC / RF（nRF54L15-DK (PCA10156)）"
description: "nRF54 引脚映射速查表：NFC / RF；适用 nRF54L15-DK (PCA10156) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15-DK (PCA10156) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF54 引脚映射速查表：NFC / RF（nRF54L15-DK (PCA10156)）

> **适用型号/版本**：nRF54（代表型号：nRF54L15-DK (PCA10156)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15-DK (PCA10156)（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **NFC / RF**：复用/功能为 NFC 天线与 2.4GHz 射频；电气与使用约束：注意天线净空与匹配网络；NFC 引脚使用 NFCT 时不可作 GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（nRF54）**（VDD/GND/VDDA/IO 电压域与去耦）：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（nRF54）** 支持 nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **调试 SWD / RESET**：复用/功能为 SWDIO/SWCLK/RESET（nRF54L15-DK）；电气与使用约束：板载调试器/外部 J-Link；使用 west flash/probe-rs；APPROTECT/安全配置影响调试。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P1.00–P1.07**（GPIO / 模拟输入 / 串口（nRF54L15-DK 引脚表））：nRF54 使用 P1/P2 端口为主；3.3V 逻辑非 5V 容忍；按 DK Hardware Guide 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P1.08–P1.11** 支持 SPI MOSI/MISO/SCK/CS（常用）；边界条件：SPIM 设备树 pinctrl 配置；片选上拉 10k 防误选；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P1.08–P1.11**：复用/功能为 SPI MOSI/MISO/SCK/CS（常用）；电气与使用约束：SPIM 设备树 pinctrl；CS 上拉 10k；SPI 模式/频率按从机。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P1.12**（PWM / GPIO 常用）：LED/PWM 输出；nRF54 低功耗定时器/PWM 资源更多；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **SWDIO / SWCLK / RESET** 支持调试接口；边界条件：nRF54L15-DK 板载调试器；使用 west flash/probe-rs；确认板名 nrf54l15dk/nrf54l15/cpuapp；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P1.06 / P1.07**：复用/功能为 TWI SDA/SCL（常用）；电气与使用约束：4.7kΩ 上拉至 3.3V；TWIM 引脚可在 pinctrl 重映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC/模拟输入（nRF54）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P1.13–P1.15** 支持 GPIO 扩展 / 模拟输入（按封装）；边界条件：不同封装/DK 引出不同；核对 nRF54L15-DK Hardware Guide；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| NFC / RF | NFC 天线与 2.4GHz 射频 | 注意天线净空与匹配网络；NFC 引脚使用 NFCT 时不可作 GPIO | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（nRF54） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（nRF54） | nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 调试 SWD / RESET | SWDIO/SWCLK/RESET（nRF54L15-DK） | 板载调试器/外部 J-Link；使用 west flash/probe-rs；APPROTECT/安全配置影响调试 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.00–P1.07 | GPIO / 模拟输入 / 串口（nRF54L15-DK 引脚表） | nRF54 使用 P1/P2 端口为主；3.3V 逻辑非 5V 容忍；按 DK Hardware Guide 核对 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.08–P1.11 | SPI MOSI/MISO/SCK/CS（常用） | SPIM 设备树 pinctrl 配置；片选上拉 10k 防误选 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：NFC / RF；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF54 的「NFC / RF」往往牵涉时钟、复用与电平三处约束，nRF54L15-DK (PCA10156) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：注意天线净空与匹配网络；NFC 引脚使用 NFCT 时不可作 GPIO。
- 边界条件：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「NFC / RF」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「NFC / RF」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-nrf54-pinout-007](./r01-nrf54-pinout-007.md)

---

**上一篇**：[nRF54 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF5](./r01-nrf54-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：P1.26–P1.31（nRF54L15）](./r01-nrf54-pinout-002.md)
