---
title: "nRF5340 引脚映射速查表：P0.28–P0.31（nRF5340-DK (PCA10095)）"
description: "nRF5340 引脚映射速查表：P0.28–P0.31；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 引脚映射速查表：P0.28–P0.31（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P0.28–P0.31**：复用/功能为 GPIO / 模拟输入（按封装）；电气与使用约束：nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P0.06**（UART TXD（应用核，DK 默认））：控制台串口常用；注意网络核也有 UART，别选错 cpuapp/cpunet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P0.13–P0.16** 支持 DK LED1–LED4（低电平点亮）；边界条件：可作 PWM/GPIO；外接负载注意 LED 电路；应用核 dts 配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（nRF5340）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 nRF5340-DK (PCA10095)；1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（nRF5340）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（nRF5340）** 支持应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P0.17–P0.22**：复用/功能为 GPIO / SPI / 通用外设（按 DK）；电气与使用约束：pinctrl/设备树配置；与按键/外设冲突查 Hardware Guide。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **应用核专用**（Cortex-M33 128MHz、TrustZone、IPC 服务）：设备树需区分 cpuapp/cpunet；时钟与电源域配置查 nRF5340 PS；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **调试 SWD/JTAG** 支持 SWDIO/SWCLK/RESET（应用核/网络核调试）；边界条件：nRF5340-DK 板载调试器；west flash 需指定 cpuapp/cpunet；APPROTECT 恢复；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **外部存储/QSPI**：复用/功能为 QSPI Flash/RAM（按 DK 与封装）；电气与使用约束：QSPI 引脚配置/pinctrl；XIP/存储驱动按 NCS 版本；分区表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（nRF5340）**（RESET / SWDIO/SWCLK）：记录 nRF5340 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **USB / VDD / VBUS / NFC** 支持电源与 USB；边界条件：nRF5340 供电范围 1.7–5.5V；USB 5V 经稳压；RF 天线匹配按参考设计；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P0.28–P0.31 | GPIO / 模拟输入（按封装） | nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.06 | UART TXD（应用核，DK 默认） | 控制台串口常用；注意网络核也有 UART，别选错 cpuapp/cpunet | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| P0.13–P0.16 | DK LED1–LED4（低电平点亮） | 可作 PWM/GPIO；外接负载注意 LED 电路；应用核 dts 配置 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（nRF5340） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 nRF5340-DK (PCA10095)；1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（nRF5340） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（nRF5340） | 应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 nRF5340 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P0.28–P0.31；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF5340 的「P0.28–P0.31」检查单：硬件上先查 nRF5340-DK (PCA10095) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：nRF5340 应用核端口；网络核另有 GPIO 网络；不要跨核配置同一物理引脚。
- 边界条件：控制台串口常用；注意网络核也有 UART，别选错 cpuapp/cpunet。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「P0.28–P0.31」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P0.28–P0.31」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-nrf53-pinout-001](./r01-nrf53-pinout-001.md)

---

**上一篇**：[nRF5340 引脚映射速查表：电气与驱动能力（nRF5340）（nRF5340 SoC (QK](./r01-nrf53-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：低功耗/唤醒（nRF5340）（nRF5340 Audio DK](./r01-nrf53-pinout-005.md)
