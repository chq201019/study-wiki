---
title: "nRF5340 引脚映射速查表：P1.08–P1.15（nRF5340 Audio DK）"
description: "nRF5340 引脚映射速查表：P1.08–P1.15；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 引脚映射速查表：P1.08–P1.15（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P1.08–P1.15**：复用/功能为 GPIO 扩展（应用核）；电气与使用约束：外部 Flash/RAM、传感器接口；注意引脚复用与电源域。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SWDIO / SWCLK / RESET**（调试接口）：nRF5340-DK 板载调试器支持应用核与网络核分别下载；west flash 需指定 --domain/board target；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PWM/定时器资源（nRF5340）** 支持应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P0.08**：复用/功能为 UART RXD（应用核，DK 默认）；电气与使用约束：与 P0.06 成对；接 USB-TTL 交叉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **应用核专用**（Cortex-M33 128MHz、TrustZone、IPC 服务）：设备树需区分 cpuapp/cpunet；时钟与电源域配置查 nRF5340 PS；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **引脚分配与 strapping 检查（nRF5340）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 nRF5340-DK (PCA10095)；1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.00–P0.05**：复用/功能为 GPIO / 模拟输入 / 外设复用（应用核）；电气与使用约束：nRF5340-DK 引出；3.3V 逻辑；模拟输入按 PS 配置；不能超 VDD。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **NFC / RF**（NFC 天线引脚、2.4GHz Radio 天线）：NFC 引脚不可 GPIO；天线匹配/净空；网络核运行无线协议栈；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.00–P1.07** 支持 GPIO 扩展（应用核）；边界条件：可用于 SPIM/TWIM/UARTE 重映射；Zephyr pinctrl 节点配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB / VDD / VBUS / NFC**：复用/功能为电源与 USB；电气与使用约束：nRF5340 供电范围 1.7–5.5V；USB 5V 经稳压；RF 天线匹配按参考设计。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P0.09 / P0.10**（NFC1/NFC2（按 DK 配置））：使用 NFC 时不可作 GPIO；配置 NFCT 外设；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **时钟与低功耗** 支持 32MHz HFCLK + 32.768kHz LFCLK；System OFF；边界条件：应用核/网络核时钟与电源域分开；低功耗配置需两核协同；测电流断调试器；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P1.08–P1.15 | GPIO 扩展（应用核） | 外部 Flash/RAM、传感器接口；注意引脚复用与电源域 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| SWDIO / SWCLK / RESET | 调试接口 | nRF5340-DK 板载调试器支持应用核与网络核分别下载；west flash 需指定 --domain/board target | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（nRF5340） | 应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.08 | UART RXD（应用核，DK 默认） | 与 P0.06 成对；接 USB-TTL 交叉 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 应用核专用 | Cortex-M33 128MHz、TrustZone、IPC 服务 | 设备树需区分 cpuapp/cpunet；时钟与电源域配置查 nRF5340 PS | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（nRF5340） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 nRF5340-DK (PCA10095)；1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P1.08–P1.15；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF5340 的「P1.08–P1.15」往往牵涉时钟、复用与电平三处约束，nRF5340 Audio DK 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：外部 Flash/RAM、传感器接口；注意引脚复用与电源域。
- 边界条件：nRF5340-DK 板载调试器支持应用核与网络核分别下载；west flash 需指定 --domain/board target。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「P1.08–P1.15」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P1.08–P1.15」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf53-pinout-007](./r01-nrf53-pinout-007.md)

---

**上一篇**：[nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340-DK (PCA](./r01-nrf53-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340 SoC (QK](./r01-nrf53-pinout-003.md)
