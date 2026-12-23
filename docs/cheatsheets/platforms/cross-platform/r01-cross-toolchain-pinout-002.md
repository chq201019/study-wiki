---
title: "跨平台工具链命令引脚映射速查表：调试接口与引脚保留（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令引脚映射速查表：调试接口与引脚保留；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台工具链命令引脚映射速查表：调试接口与引脚保留（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试接口与引脚保留**：复用/功能为 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；电气与使用约束：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **驱动电流/灌电流**（MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED）：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **RS485/CAN 终端与共地** 支持 RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端；边界条件：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **STM32 FT 引脚**：复用/功能为 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；电气与使用约束：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚占用与扩展 IO 方案**（GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键）：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **全志 H3/H6/D1 引脚复用** 支持 PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用；边界条件：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（跨平台工具链命令）**：复用/功能为 ESP32 GPIO0/S3 GPIO0 / STM32 BOOT0 / RP2040 BOOTSEL / AVR RESET / ESP32 JTAG / STM32 PA13-14 / RP2040 SWD / 8051 ISP / MSP430 SBW / Linux SSH+UART；电气与使用约束：记录跨平台工具链命令下载/调试引脚、电平与工具链（各工具链 2026-12 核验版本）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **5V 逻辑平台（AVR/ATmega、8051/STC）**（GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet）：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ESP32 strapping 引脚** 支持 ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15；边界条件：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **开漏总线（I2C/1-Wire）**：复用/功能为 I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出；电气与使用约束：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **1-Wire / DS18B20 上拉**（DQ 线上 4.7kΩ 上拉到逻辑电压（3.3V 或 5V））：长线需减小上拉/屏蔽/降低速率；寄生供电需强上拉；上拉过小增加功耗/拉不动；过大导致上升沿慢/通信失败；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RP2040/RP2350 BOOTSEL** 支持 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；边界条件：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 驱动电流/灌电流 | MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED | 用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| RS485/CAN 终端与共地 | RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端 | 收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| STM32 FT 引脚 | 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍 | 查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 引脚占用与扩展 IO 方案 | GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键 | 扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 全志 H3/H6/D1 引脚复用 | PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用 | 设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：调试接口与引脚保留
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台工具链命令的「调试接口与引脚保留」检查单：硬件上先查 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。
- 边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「调试接口与引脚保留」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试接口与引脚保留」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-toolchain-pinout-004](./r01-cross-toolchain-pinout-004.md)

---

**上一篇**：[跨平台工具链命令引脚映射速查表：nRF APPROTECT / reset（ESP-IDF /](./r01-cross-toolchain-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令引脚映射速查表：ESP32-S3 GPIO45/46 strapping（ES](./r01-cross-toolchain-pinout-003.md)
