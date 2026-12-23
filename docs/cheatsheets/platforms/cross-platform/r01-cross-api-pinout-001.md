---
title: "跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 BOOTSEL/Flash CS**：复用/功能为 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；电气与使用约束：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB D+/D-**（ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB）：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BeagleBone ADC 1.8V 上限**：复用/功能为 P9_39–P9_33 AIN0–AIN7，最大输入 1.8V；电气与使用约束：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **STM32 BOOT0/BOOT1 与 SWD**（BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK）：BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **nRF APPROTECT / NFC 引脚** 支持 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；边界条件：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **USB 5V 供电与 D+/D-**：复用/功能为 USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线；电气与使用约束：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 驱动能力与感性负载**（MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发）：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **驱动电流/灌电流** 支持 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（跨平台 API 对照）**：复用/功能为 ESP32 GPIO0/S3 GPIO0 / STM32 BOOT0 / RP2040 BOOTSEL / AVR RESET / ESP32 JTAG / STM32 PA13-14 / RP2040 SWD / 8051 ISP / MSP430 SBW / Linux SSH+UART；电气与使用约束：记录跨平台 API 对照下载/调试引脚、电平与工具链（各平台官方 SDK 2026-12 核验版本）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（跨平台 API 对照）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派；跨平台统一 3.3V 逻辑（AVR/8051 为 5V，需电平转换）；按各平台官方 SDK 与 API 参考文档（2026-12 核验版） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **AVR RESET / SPIEN** 支持 RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试；边界条件：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RP2040/RP2350 BOOTSEL/Flash CS | BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2 | 上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 跨平台迁移检查表 | 列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试 | 逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | P9_39–P9_33 AIN0–AIN7，最大输入 1.8V | 3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0/BOOT1 与 SWD | BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK | BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| nRF APPROTECT / NFC 引脚 | P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试 | NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：RP2040/RP2350 BOOTSEL/Flash CS
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台 API 对照的「RP2040/RP2350 BOOTSEL/Flash CS」检查单：硬件上先查 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。
- 边界条件：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 BOOTSEL/Flash CS」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 BOOTSEL/Flash CS」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-api-pinout-004](./r01-cross-api-pinout-004.md)

---

**上一篇**：[跨平台 API 对照外设/寄存器速查表：低功耗定时 / RTC 唤醒（ESP32-S3 / S](./r01-cross-api-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：电平转换方案选择（ESP32-S3 / STM32F4 /](./r01-cross-api-pinout-002.md)
