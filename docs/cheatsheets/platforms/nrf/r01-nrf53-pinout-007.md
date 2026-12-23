---
title: "nRF5340 引脚映射速查表：P0.11 / P0.12 / P0.24 / P0.25（nRF5340-DK (PCA10095)）"
description: "nRF5340 引脚映射速查表：P0.11 / P0.12 / P0.24 / P0.25；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 引脚映射速查表：P0.11 / P0.12 / P0.24 / P0.25（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P0.11 / P0.12 / P0.24 / P0.25**：复用/功能为 DK 按键 Button1–4；电气与使用约束：按键接地 + 内部上拉；GPIO 中断需配置 SENSE。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P2.xx（按封装）**（网络核/应用核扩展 GPIO（按 QKAA 封装））：网络核引脚由 cpunet 设备树管理；不要与应用核同时配置同一物理引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P0.25 / P0.26 / P0.27** 支持 Button4 / TWI SDA / TWI SCL（DK 默认）；边界条件：TWI 需 4.7kΩ 上拉；按键按下接地；避免同一引脚复用冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **USB / VDD / VBUS / NFC**：复用/功能为电源与 USB；电气与使用约束：nRF5340 供电范围 1.7–5.5V；USB 5V 经稳压；RF 天线匹配按参考设计。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P0.28–P0.31**（GPIO / 模拟输入（按封装））：nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P0.09 / P0.10** 支持 NFC1/NFC2（按 DK 配置）；边界条件：使用 NFC 时不可作 GPIO；配置 NFCT 外设；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.06**：复用/功能为 UART TXD（应用核，DK 默认）；电气与使用约束：控制台串口常用；注意网络核也有 UART，别选错 cpuapp/cpunet。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（nRF5340）**（1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.08–P1.15** 支持 GPIO 扩展（应用核）；边界条件：外部 Flash/RAM、传感器接口；注意引脚复用与电源域；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（nRF5340）**：复用/功能为 RESET / SWDIO/SWCLK；电气与使用约束：记录 nRF5340 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P0.00–P0.07**（GPIO / 模拟输入 / 串口（按 DK 引脚表））：nRF5340-DK 3.3V 逻辑；应用核与网络核 GPIO 分属各自网络，需在设备树指定；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **外部存储/QSPI** 支持 QSPI Flash/RAM（按 DK 与封装）；边界条件：QSPI 引脚配置/pinctrl；XIP/存储驱动按 NCS 版本；分区表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P0.11 / P0.12 / P0.24 / P0.25 | DK 按键 Button1–4 | 按键接地 + 内部上拉；GPIO 中断需配置 SENSE | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P2.xx（按封装） | 网络核/应用核扩展 GPIO（按 QKAA 封装） | 网络核引脚由 cpunet 设备树管理；不要与应用核同时配置同一物理引脚 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.25 / P0.26 / P0.27 | Button4 / TWI SDA / TWI SCL（DK 默认） | TWI 需 4.7kΩ 上拉；按键按下接地；避免同一引脚复用冲突 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| USB / VDD / VBUS / NFC | 电源与 USB | nRF5340 供电范围 1.7–5.5V；USB 5V 经稳压；RF 天线匹配按参考设计 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.28–P0.31 | GPIO / 模拟输入（按封装） | nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.09 / P0.10 | NFC1/NFC2（按 DK 配置） | 使用 NFC 时不可作 GPIO；配置 NFCT 外设 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P0.11 / P0.12 / P0.24 / P0.25；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

用于 nRF5340 项目评审时，可按「P0.11 / P0.12 / P0.24 / P0.25」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 nRF5340-DK (PCA10095) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：按键接地 + 内部上拉；GPIO 中断需配置 SENSE。
- 边界条件：网络核引脚由 cpunet 设备树管理；不要与应用核同时配置同一物理引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「P0.11 / P0.12 / P0.24 / P0.25」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P0.11 / P0.12 / P0.24 / P0.25」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf53-pinout-008](./r01-nrf53-pinout-008.md)

---

**上一篇**：[nRF5340 引脚映射速查表：P0.00–P0.07（nRF5340 SoC (QKAA)](./r01-nrf53-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340 Audio D](./r01-nrf53-pinout-008.md)
