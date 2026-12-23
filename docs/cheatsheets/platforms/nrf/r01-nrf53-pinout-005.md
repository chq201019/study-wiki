---
title: "nRF5340 引脚映射速查表：低功耗/唤醒（nRF5340）（nRF5340 Audio DK）"
description: "nRF5340 引脚映射速查表：低功耗/唤醒（nRF5340）；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF5340 引脚映射速查表：低功耗/唤醒（nRF5340）（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（nRF5340）**：复用/功能为 1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P0.26 / P0.27**（TWI SDA/SCL 常用）：4.7kΩ 上拉至 3.3V；TWIM 可映射到其他引脚；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P2.xx（按封装）** 支持网络核/应用核扩展 GPIO（按 QKAA 封装）；边界条件：网络核引脚由 cpunet 设备树管理；不要与应用核同时配置同一物理引脚；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **应用核 SAADC**：复用/功能为 AIN0–AIN7（按封装/DK 引出）；电气与使用约束：应用核 SAADC 通道与增益/参考配置查 nRF5340 PS；输入不可超 VDD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P0.11 / P0.12 / P0.24 / P0.25**（DK 按键 Button1–4）：按键接地 + 内部上拉；GPIO 中断需配置 SENSE；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **调试 SWD/JTAG** 支持 SWDIO/SWCLK/RESET（应用核/网络核调试）；边界条件：nRF5340-DK 板载调试器；west flash 需指定 cpuapp/cpunet；APPROTECT 恢复；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.00–P0.07**：复用/功能为 GPIO / 模拟输入 / 串口（按 DK 引脚表）；电气与使用约束：nRF5340-DK 3.3V 逻辑；应用核与网络核 GPIO 分属各自网络，需在设备树指定。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P0.19 / P0.23 / P0.24**（SPI SCK/MOSI/MISO（DK 默认））：SPIM 引脚由设备树 pinctrl 配置；P0.24 与按键冲突时改映射；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **应用核专用** 支持 Cortex-M33 128MHz、TrustZone、IPC 服务；边界条件：设备树需区分 cpuapp/cpunet；时钟与电源域配置查 nRF5340 PS；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **网络核专用**：复用/功能为 RADIO / 802.15.4 / BLE 控制器运行在 cpunet；电气与使用约束：应用核不能直接访问 RADIO 寄存器，需通过 hci_ipc/802154 等驱动接口。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电气与驱动能力（nRF5340）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P1.00–P1.07** 支持 GPIO 扩展（应用核）；边界条件：可用于 SPIM/TWIM/UARTE 重映射；Zephyr pinctrl 节点配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（nRF5340） | 1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.26 / P0.27 | TWI SDA/SCL 常用 | 4.7kΩ 上拉至 3.3V；TWIM 可映射到其他引脚 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P2.xx（按封装） | 网络核/应用核扩展 GPIO（按 QKAA 封装） | 网络核引脚由 cpunet 设备树管理；不要与应用核同时配置同一物理引脚 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 应用核 SAADC | AIN0–AIN7（按封装/DK 引出） | 应用核 SAADC 通道与增益/参考配置查 nRF5340 PS；输入不可超 VDD | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.11 / P0.12 / P0.24 / P0.25 | DK 按键 Button1–4 | 按键接地 + 内部上拉；GPIO 中断需配置 SENSE | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 调试 SWD/JTAG | SWDIO/SWCLK/RESET（应用核/网络核调试） | nRF5340-DK 板载调试器；west flash 需指定 cpuapp/cpunet；APPROTECT 恢复 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：低功耗/唤醒（nRF5340）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

在 nRF5340 Audio DK 上落实「低功耗/唤醒（nRF5340）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：4.7kΩ 上拉至 3.3V；TWIM 可映射到其他引脚。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（nRF5340）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（nRF5340）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf53-pinout-003](./r01-nrf53-pinout-003.md)

---

**上一篇**：[nRF5340 引脚映射速查表：P0.28–P0.31（nRF5340-DK (PCA10095](./r01-nrf53-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：P0.00–P0.07（nRF5340 SoC (QKAA)](./r01-nrf53-pinout-006.md)
