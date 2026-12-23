---
title: "跨平台 API 对照引脚映射速查表：I2C 上拉电压选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：I2C 上拉电压选择；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台 API 对照引脚映射速查表：I2C 上拉电压选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 上拉电压选择**：复用/功能为上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容；电气与使用约束：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **BeagleBone ADC 1.8V 上限**（BBB AIN0–AIN7 最大 1.8V）：3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（跨平台 API 对照）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **USB 5V 供电与 D+/D-**：复用/功能为 USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线；电气与使用约束：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **STM32 BOOT0** 支持 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；边界条件：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **模拟输入范围汇总**：复用/功能为 ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考；电气与使用约束：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **模拟输入范围**（ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V）：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **AVR RESET / SPIEN** 支持 RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试；边界条件：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（跨平台 API 对照）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **5V 逻辑平台（AVR/ATmega、8051/STC）**（GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet）：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RP2040/RP2350 BOOTSEL** 支持 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；边界条件：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| I2C 上拉电压选择 | 上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容 | 3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | BBB AIN0–AIN7 最大 1.8V | 3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台 API 对照） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| USB 5V 供电与 D+/D- | USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线 | USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0 | BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动 | BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：I2C 上拉电压选择
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台 API 对照的「I2C 上拉电压选择」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压。
- 边界条件：3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「I2C 上拉电压选择」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 上拉电压选择」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-api-pinout-001](./r01-cross-api-pinout-001.md)

---

**上一篇**：[跨平台 API 对照引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F](./r01-cross-api-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：RS485/CAN 终端与共地（ESP32-S3 / ST](./r01-cross-api-pinout-009.md)
