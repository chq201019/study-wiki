---
title: "跨平台工具链命令引脚映射速查表：ESP32-S3 GPIO45/46 strapping（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令引脚映射速查表：ESP32-S3 GPIO45/46 strapping；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令引脚映射速查表：ESP32-S3 GPIO45/46 strapping（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ESP32-S3 GPIO45/46 strapping**：复用/功能为 GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置；电气与使用约束：上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Linux SBC GPIO 编号**（树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同）：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（跨平台工具链命令）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux；按目标板供电与调试器电平；按 ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **调试接口与引脚保留**：复用/功能为 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；电气与使用约束：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **串口/总线默认引脚（跨平台工具链命令）**（UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Linux SBC 3.3V 与 5V 容忍** 支持树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍；边界条件：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **8051 P0 开漏**：复用/功能为经典 8051 P0 口开漏，其他端口准双向弱上拉；电气与使用约束：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **STM32 FT 引脚**（5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍）：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（跨平台工具链命令）** 支持构建、烧录、调试、串口、擦除、恢复命令对照的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ESP32 strapping 引脚**：复用/功能为 ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15；电气与使用约束：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **RP2040/RP2350 BOOTSEL**（BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式）：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ESP32-S3 GPIO45/46 strapping | GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置 | 上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| Linux SBC GPIO 编号 | 树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同 | 不要跨板硬编码编号；用 'gpioinfo'/设备树 label 查，改板先重查映射 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（跨平台工具链命令） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux；按目标板供电与调试器电平；按 ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（跨平台工具链命令） | UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| Linux SBC 3.3V 与 5V 容忍 | 树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍 | 外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：ESP32-S3 GPIO45/46 strapping
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 上落实「ESP32-S3 GPIO45/46 strapping」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查。
- 边界条件：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ESP32-S3 GPIO45/46 strapping」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ESP32-S3 GPIO45/46 strapping」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-toolchain-pinout-006](./r01-cross-toolchain-pinout-006.md)

---

**上一篇**：[跨平台工具链命令引脚映射速查表：调试接口与引脚保留（ESP-IDF / STM32CubeID](./r01-cross-toolchain-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令引脚映射速查表：串口电平（ESP-IDF / STM32CubeIDE / P](./r01-cross-toolchain-pinout-004.md)
