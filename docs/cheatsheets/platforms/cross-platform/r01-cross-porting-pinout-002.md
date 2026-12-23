---
title: "跨平台移植指南+验证清单引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **5V 逻辑平台（AVR/ATmega、8051/STC）**：复用/功能为 GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet；电气与使用约束：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **AVR RESET / SPIEN**（RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试）：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **开漏总线（I2C/1-Wire）** 支持 I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出；边界条件：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **调试接口与引脚保留**：复用/功能为 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；电气与使用约束：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **模拟输入范围**（ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V）：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **RP2040/RP2350 BOOTSEL** 支持 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；边界条件：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **nRF APPROTECT / NFC 引脚**：复用/功能为 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；电气与使用约束：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **低功耗/唤醒（跨平台移植指南+验证清单）**（迁移前先核对供电/电平/引脚耐压与调试接口）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BeagleBone ADC 1.8V 上限** 支持 P9_39–P9_33 AIN0–AIN7，最大输入 1.8V；边界条件：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **RP2040/RP2350 BOOTSEL/Flash CS**：复用/功能为 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；电气与使用约束：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **STM32 FT 引脚**（5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍）：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 驱动能力与感性负载** 支持 MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发；边界条件：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 5V 逻辑平台（AVR/ATmega、8051/STC） | GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet | 3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| AVR RESET / SPIEN | RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试 | 保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 开漏总线（I2C/1-Wire） | I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出 | 上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V） | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| RP2040/RP2350 BOOTSEL | BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式 | 无需外部串口芯片；UF2 family ID 两代不同，不可互刷 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：5V 逻辑平台（AVR/ATmega、8051/STC）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台移植指南+验证清单的「5V 逻辑平台（AVR/ATmega、8051/STC）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换。
- 边界条件：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「5V 逻辑平台（AVR/ATmega、8051/STC）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「5V 逻辑平台（AVR/ATmega、8051/STC）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-porting-pinout-006](./r01-cross-porting-pinout-006.md)

---

**上一篇**：[跨平台移植指南+验证清单引脚映射速查表：模拟输入范围（ESP32 ↔ STM32 / RP20](./r01-cross-porting-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单引脚映射速查表：AVR RESET / SPIEN（ESP32 ↔ S](./r01-cross-porting-pinout-003.md)
