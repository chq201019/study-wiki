---
title: "跨平台错误码对照引脚映射速查表：Linux SBC 3.3V 与 5V 容忍（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照引脚映射速查表：Linux SBC 3.3V 与 5V 容忍；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台错误码对照引脚映射速查表：Linux SBC 3.3V 与 5V 容忍（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Linux SBC 3.3V 与 5V 容忍**：复用/功能为树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍；电气与使用约束：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 驱动能力与感性负载**（MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发）：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **驱动电流/灌电流** 支持 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（跨平台错误码对照）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC；常见根因：供电不足、电平不匹配、共地缺失、上拉缺失；按各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **I2C 上拉电压选择**（上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容）：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Linux SBC GPIO 编号** 支持树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；边界条件：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电平转换选型**：复用/功能为单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；电气与使用约束：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **树莓派 40-pin ID EEPROM 引脚**（GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用）：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **RP2040/RP2350 BOOTSEL** 支持 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；边界条件：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB D+/D-**：复用/功能为 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；电气与使用约束：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **RK3568 GPIO 全局编号公式**（bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49）：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **MSP430 SBW 引脚** 支持 TEST + RST/NMI 两线调试；默认 WDT 开启；边界条件：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Linux SBC 3.3V 与 5V 容忍 | 树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍 | 外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |
| GPIO 驱动能力与感性负载 | MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发 | 用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异 | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |
| 驱动电流/灌电流 | MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED | 用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地 | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（跨平台错误码对照） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC；常见根因：供电不足、电平不匹配、共地缺失、上拉缺失；按各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |
| I2C 上拉电压选择 | 上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容 | 3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压 | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |
| Linux SBC GPIO 编号 | 树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同 | 不要跨板硬编码编号；用 'gpioinfo'/设备树 label 查，改板先重查映射 | 按跨平台错误码对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：Linux SBC 3.3V 与 5V 容忍
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台错误码对照的「Linux SBC 3.3V 与 5V 容忍」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout。
- 边界条件：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「Linux SBC 3.3V 与 5V 容忍」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Linux SBC 3.3V 与 5V 容忍」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-error-pinout-001](./r01-cross-error-pinout-001.md)

---

**上一篇**：[跨平台错误码对照引脚映射速查表：BeagleBone ADC 1.8V 上限（ESP32 /](./r01-cross-error-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照引脚映射速查表：PWM/定时器资源（跨平台错误码对照）（ESP32 / STM](./r01-cross-error-pinout-004.md)
