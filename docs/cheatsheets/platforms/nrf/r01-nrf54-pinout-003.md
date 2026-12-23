---
title: "nRF54 引脚映射速查表：电源与去耦（nRF54）（nRF54L05）"
description: "nRF54 引脚映射速查表：电源与去耦（nRF54）；适用 nRF54L05 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF54 引脚映射速查表：电源与去耦（nRF54）（nRF54L05）

> **适用型号/版本**：nRF54（代表型号：nRF54L05）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L05（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（nRF54）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（nRF54）**（RESET / SWDIO/SWCLK）：记录 nRF54 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（nRF54）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 nRF54L15-DK (PCA10156)；1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SAADC**：复用/功能为模拟输入通道（AIN0–AINx）；电气与使用约束：参照电压与增益配置查 PS；输入电压不可超 VDD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P1.08–P1.11**（SPI MOSI/MISO/SCK/CS（常用））：SPIM 设备树 pinctrl 配置；片选上拉 10k 防误选；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（nRF54）** 支持 Cortex-M33 128 MHz（nRF54H20 多核） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P1.12**：复用/功能为 PWM / GPIO 常用；电气与使用约束：LED/PWM 输出；nRF54 低功耗定时器/PWM 资源更多。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（nRF54）**（1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **NFCT 天线引脚** 支持 NFC-A 天线（按型号是否支持）；边界条件：nRF54 系列 NFC 支持情况按型号；使用 NFCT 时引脚不可 GPIO；天线调谐；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P1.16–P1.25**：复用/功能为 GPIO 扩展（nRF54L15 高端封装）；电气与使用约束：引脚数随封装变化；画板前核对 PS pin assignments。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **VDD / VBUS / GND**（电源与地）：nRF54L15 供电 1.8–3.6V（按型号）；USB 5V 经板载稳压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P2.00–P2.10** 支持 GPIO（nRF54L15 高端封装 / nRF54H20）；边界条件：nRF54H20 有更多端口；引脚功能/电源域按 PS 与封装；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（nRF54） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（nRF54） | RESET / SWDIO/SWCLK | 记录 nRF54 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（nRF54） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 nRF54L15-DK (PCA10156)；1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| SAADC | 模拟输入通道（AIN0–AINx） | 参照电压与增益配置查 PS；输入电压不可超 VDD | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.08–P1.11 | SPI MOSI/MISO/SCK/CS（常用） | SPIM 设备树 pinctrl 配置；片选上拉 10k 防误选 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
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
    // 备注：电源与去耦（nRF54）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF54 的「电源与去耦（nRF54）」检查单：硬件上先查 nRF54L05 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：记录 nRF54 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（nRF54）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（nRF54）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[nRF54 引脚映射速查表：P1.26–P1.31（nRF54L15）](./r01-nrf54-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：P1.06 / P1.07（nRF54H20）](./r01-nrf54-pinout-004.md)
