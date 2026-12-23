---
title: "跨平台 API 对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：USB D+/D-；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB D+/D-**：复用/功能为 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；电气与使用约束：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **全志 H3/H6/D1 引脚复用**（PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用）：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **5V 逻辑平台（AVR/ATmega、8051/STC）** 支持 GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet；边界条件：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **RS485/CAN 终端与共地**：复用/功能为 RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端；电气与使用约束：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **STM32 BOOT0/BOOT1 与 SWD**（BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK）：BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **nRF APPROTECT / reset** 支持 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；边界条件：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试接口与引脚保留**：复用/功能为 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；电气与使用约束：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **模拟输入范围**（ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V）：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **STM32 BOOT0** 支持 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；边界条件：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）**：复用/功能为 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；电气与使用约束：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **开漏总线（I2C/1-Wire）**（I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出）：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **8051 复位极性** 支持 8051 高电平复位；STC 冷启动下载需断电重新上电；边界条件：复位电路 10uF+10k；下载工具先点下载再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 全志 H3/H6/D1 引脚复用 | PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用 | 设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 5V 逻辑平台（AVR/ATmega、8051/STC） | GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet | 3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| RS485/CAN 终端与共地 | RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端 | 收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0/BOOT1 与 SWD | BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK | BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| nRF APPROTECT / reset | nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO | 量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：USB D+/D-
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台 API 对照的「USB D+/D-」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。
- 边界条件：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「USB D+/D-」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB D+/D-」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-api-pinout-008](./r01-cross-api-pinout-008.md)

---

**上一篇**：[跨平台 API 对照引脚映射速查表：电平转换方案选择（ESP32-S3 / STM32F4 /](./r01-cross-api-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：串口/总线默认引脚（跨平台 API 对照）（ESP32-S](./r01-cross-api-pinout-004.md)
