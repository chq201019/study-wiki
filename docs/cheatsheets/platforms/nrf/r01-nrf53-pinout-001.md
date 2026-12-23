---
title: "nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340-DK (PCA10095)）"
description: "nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（nRF5340）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.00–P1.15**（GPIO 扩展端口（应用核））：nRF5340 应用核与网络核有独立 GPIO 网络；跨核控制需 IPC/共享内存或引脚中断；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（nRF5340）** 支持 1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P0.13–P0.16**：复用/功能为 DK LED1–LED4（低电平点亮）；电气与使用约束：可作 PWM/GPIO；外接负载注意 LED 电路；应用核 dts 配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **时钟与低功耗**（32MHz HFCLK + 32.768kHz LFCLK；System OFF）：应用核/网络核时钟与电源域分开；低功耗配置需两核协同；测电流断调试器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **USB** 支持 nRF5340 内置 USB 2.0 Full-Speed（应用核）；边界条件：USB 供电/D+/D- 走线；设备栈/CDC；并非所有封装都引出 USB；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.28–P0.31**：复用/功能为 GPIO / 模拟输入（按封装）；电气与使用约束：nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P0.00–P0.05**（GPIO / 模拟输入 / 外设复用（应用核））：nRF5340-DK 引出；3.3V 逻辑；模拟输入按 PS 配置；不能超 VDD；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **外部存储/QSPI** 支持 QSPI Flash/RAM（按 DK 与封装）；边界条件：QSPI 引脚配置/pinctrl；XIP/存储驱动按 NCS 版本；分区表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P0.26 / P0.27**：复用/功能为 TWI SDA/SCL 常用；电气与使用约束：4.7kΩ 上拉至 3.3V；TWIM 可映射到其他引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（nRF5340）**（UART TX=P0.06、RX=P0.08；I2C SDA=P0.26、SCL=P0.27；SPI MOSI=P1.04、SCK=P1.06）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与去耦（nRF5340）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（nRF5340） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P1.00–P1.15 | GPIO 扩展端口（应用核） | nRF5340 应用核与网络核有独立 GPIO 网络；跨核控制需 IPC/共享内存或引脚中断 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（nRF5340） | 1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.13–P0.16 | DK LED1–LED4（低电平点亮） | 可作 PWM/GPIO；外接负载注意 LED 电路；应用核 dts 配置 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 时钟与低功耗 | 32MHz HFCLK + 32.768kHz LFCLK；System OFF | 应用核/网络核时钟与电源域分开；低功耗配置需两核协同；测电流断调试器 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| USB | nRF5340 内置 USB 2.0 Full-Speed（应用核） | USB 供电/D+/D- 走线；设备栈/CDC；并非所有封装都引出 USB | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电气与驱动能力（nRF5340）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF5340「电气与驱动能力（nRF5340）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF5340-DK (PCA10095) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：nRF5340 应用核与网络核有独立 GPIO 网络；跨核控制需 IPC/共享内存或引脚中断。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（nRF5340）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（nRF5340）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-nrf53-pinout-005](./r01-nrf53-pinout-005.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF5340](./r01-nrf53-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：P1.08–P1.15（nRF5340 Audio DK · R](./r01-nrf53-pinout-002.md)
