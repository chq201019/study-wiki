---
title: "跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 BOOTSEL**：复用/功能为 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；电气与使用约束：无需外部串口芯片；UF2 family ID 两代不同，不可互刷。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **RK3568 GPIO 全局编号公式**（bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49）：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **AVR RESET 复用 / RSTDISBL** 支持 RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO；边界条件：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **调试接口与引脚保留**：复用/功能为 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；电气与使用约束：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **模拟输入范围**（ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V）：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **STM32 BOOT0** 支持 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；边界条件：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（跨平台 API 对照）**：复用/功能为跨平台统一 3.3V 逻辑（AVR/8051 为 5V，需电平转换）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **上电默认状态** 支持 STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入；边界条件：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（跨平台 API 对照）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派；跨平台统一 3.3V 逻辑（AVR/8051 为 5V，需电平转换）；按各平台官方 SDK 与 API 参考文档（2026-12 核验版） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **BeagleBone ADC 1.8V 上限**（BBB AIN0–AIN7 最大 1.8V）：3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **8051 P0 开漏** 支持经典 8051 P0 口开漏，其他端口准双向弱上拉；边界条件：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RP2040/RP2350 BOOTSEL | BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式 | 无需外部串口芯片；UF2 family ID 两代不同，不可互刷 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| RK3568 GPIO 全局编号公式 | bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49 | Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| AVR RESET 复用 / RSTDISBL | RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO | 启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0 | BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动 | BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：RP2040/RP2350 BOOTSEL
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台 API 对照「RP2040/RP2350 BOOTSEL」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：无需外部串口芯片；UF2 family ID 两代不同，不可互刷。
- 边界条件：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 BOOTSEL」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 BOOTSEL」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-api-pinout-005](./r01-cross-api-pinout-005.md)

---

**上一篇**：[跨平台 API 对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32](./r01-cross-api-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F](./r01-cross-api-pinout-007.md)
