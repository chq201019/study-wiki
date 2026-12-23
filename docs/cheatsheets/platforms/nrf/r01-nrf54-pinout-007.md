---
title: "nRF54 引脚映射速查表：电气与驱动能力（nRF54）（nRF54L05）"
description: "nRF54 引脚映射速查表：电气与驱动能力（nRF54）；适用 nRF54L05 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L05 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF54 引脚映射速查表：电气与驱动能力（nRF54）（nRF54L05）

> **适用型号/版本**：nRF54（代表型号：nRF54L05）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L05（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（nRF54）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.06 / P1.07**（TWI SDA/SCL（常用））：4.7kΩ 上拉至 3.3V；TWIM 引脚可在 pinctrl 重映射；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电源与去耦（nRF54）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P1.16–P1.25**：复用/功能为 GPIO 扩展（nRF54L15 高端封装）；电气与使用约束：引脚数随封装变化；画板前核对 PS pin assignments。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P1.00–P1.07**（GPIO / 模拟输入 / 串口（nRF54L15-DK 引脚表））：nRF54 使用 P1/P2 端口为主；3.3V 逻辑非 5V 容忍；按 DK Hardware Guide 核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（nRF54）** 支持 Cortex-M33 128 MHz（nRF54H20 多核） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试 SWD / RESET**：复用/功能为 SWDIO/SWCLK/RESET（nRF54L15-DK）；电气与使用约束：板载调试器/外部 J-Link；使用 west flash/probe-rs；APPROTECT/安全配置影响调试。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P1.13–P1.25**（GPIO 扩展（按封装与 DK 引出））：nRF54L15-DK 排针按引脚表；不同封装引出不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.13–P1.15** 支持 GPIO 扩展 / 模拟输入（按封装）；边界条件：不同封装/DK 引出不同；核对 nRF54L15-DK Hardware Guide；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（nRF54）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 nRF54L15-DK (PCA10156)；1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P1.26–P1.31**（GPIO 扩展 / 外设复用（按型号））：nRF54 系列不同型号端口数量不同；以具体型号 PS 为准；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（nRF54）** 支持 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（nRF54） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.06 / P1.07 | TWI SDA/SCL（常用） | 4.7kΩ 上拉至 3.3V；TWIM 引脚可在 pinctrl 重映射 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（nRF54） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.16–P1.25 | GPIO 扩展（nRF54L15 高端封装） | 引脚数随封装变化；画板前核对 PS pin assignments | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.00–P1.07 | GPIO / 模拟输入 / 串口（nRF54L15-DK 引脚表） | nRF54 使用 P1/P2 端口为主；3.3V 逻辑非 5V 容忍；按 DK Hardware Guide 核对 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（nRF54） | Cortex-M33 128 MHz（nRF54H20 多核） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电气与驱动能力（nRF54）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

排查 nRF54 的「电气与驱动能力（nRF54）」问题时，先对照本表确认 nRF54L05 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：4.7kΩ 上拉至 3.3V；TWIM 引脚可在 pinctrl 重映射。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（nRF54）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（nRF54）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf54-pinout-004](./r01-nrf54-pinout-004.md)

---

**上一篇**：[nRF54 引脚映射速查表：调试 SWD / RESET（nRF54L15）](./r01-nrf54-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：P1.00–P1.03（nRF54H20）](./r01-nrf54-pinout-008.md)
