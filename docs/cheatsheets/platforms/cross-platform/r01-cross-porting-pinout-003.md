---
title: "跨平台移植指南+验证清单引脚映射速查表：AVR RESET / SPIEN（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：AVR RESET / SPIEN；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台移植指南+验证清单引脚映射速查表：AVR RESET / SPIEN（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR RESET / SPIEN**：复用/功能为 RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试；电气与使用约束：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **8051 P0 开漏**（经典 8051 P0 口开漏，其他端口准双向弱上拉）：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（跨平台移植指南+验证清单）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **STM32 BOOT0** 支持 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；边界条件：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（跨平台移植指南+验证清单）**：复用/功能为源平台→目标平台迁移步骤、差异对照与验收清单的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **驱动电流/灌电流**（MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED）：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **USB D+/D-** 支持 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；边界条件：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **上电默认状态**：复用/功能为 STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入；电气与使用约束：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **RP2040/RP2350 BOOTSEL**（BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式）：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（跨平台移植指南+验证清单）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号；迁移前先核对供电/电平/引脚耐压与调试接口；按源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| AVR RESET / SPIEN | RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试 | 保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 8051 P0 开漏 | 经典 8051 P0 口开漏，其他端口准双向弱上拉 | P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 跨平台迁移检查表 | 列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试 | 逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（跨平台移植指南+验证清单） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0 | BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动 | BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：AVR RESET / SPIEN
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台移植指南+验证清单项目评审时，可按「AVR RESET / SPIEN」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse。
- 边界条件：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「AVR RESET / SPIEN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「AVR RESET / SPIEN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-porting-pinout-008](./r01-cross-porting-pinout-008.md)

---

**上一篇**：[跨平台移植指南+验证清单引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC](./r01-cross-porting-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单引脚映射速查表：电气与驱动能力（跨平台移植指南+验证清单）（ESP32](./r01-cross-porting-pinout-004.md)
