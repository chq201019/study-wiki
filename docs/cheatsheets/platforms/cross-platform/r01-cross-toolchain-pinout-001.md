---
title: "跨平台工具链命令引脚映射速查表：nRF APPROTECT / reset（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令引脚映射速查表：nRF APPROTECT / reset；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令引脚映射速查表：nRF APPROTECT / reset（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nRF APPROTECT / reset**：复用/功能为 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；电气与使用约束：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚占用与扩展 IO 方案**（GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键）：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **AVR RESET 复用 / RSTDISBL** 支持 RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO；边界条件：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电平转换选型**：复用/功能为单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；电气与使用约束：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）** 支持 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **nRF APPROTECT / NFC 引脚**：复用/功能为 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；电气与使用约束：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电平转换方案选择**（单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换）：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **MSP430 SBW 引脚** 支持 TEST + RST/NMI 两线调试；默认 WDT 开启；边界条件：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ESP32-S3 GPIO45/46 strapping**：复用/功能为 GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置；电气与使用约束：上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **STM32 FT 引脚**（5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍）：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 驱动能力与感性负载** 支持 MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发；边界条件：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| nRF APPROTECT / reset | nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO | 量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 引脚占用与扩展 IO 方案 | GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键 | 扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| AVR RESET 复用 / RSTDISBL | RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO | 启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 电平转换选型 | 单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET | I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派） | GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注） | 5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：nRF APPROTECT / reset
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台工具链命令的「nRF APPROTECT / reset」核对：先确认供电/共地与 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭。
- 边界条件：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「nRF APPROTECT / reset」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nRF APPROTECT / reset」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-toolchain-pinout-002](./r01-cross-toolchain-pinout-002.md)

---

**上一篇**：[跨平台工具链命令外设/寄存器速查表：跨平台调试/烧录（ESP-IDF / STM32CubeI](./r01-cross-toolchain-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令引脚映射速查表：调试接口与引脚保留（ESP-IDF / STM32CubeID](./r01-cross-toolchain-pinout-002.md)
