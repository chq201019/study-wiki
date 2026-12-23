---
title: "跨平台外设/寄存器对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照引脚映射速查表：USB D+/D-；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "跨平台外设/寄存器对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台外设/寄存器对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB D+/D-**：复用/功能为 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；电气与使用约束：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **开漏总线（I2C/1-Wire）**（I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出）：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **上电默认状态** 支持 STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入；边界条件：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BeagleBone ADC 1.8V 上限**：复用/功能为 BBB AIN0–AIN7 最大 1.8V；电气与使用约束：3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **全志 H3/H6/D1 引脚复用**（PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用）：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **8051 P0 开漏** 支持经典 8051 P0 口开漏，其他端口准双向弱上拉；边界条件：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **nRF APPROTECT / reset**：复用/功能为 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；电气与使用约束：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **STM32 FT 引脚**（5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍）：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚占用与扩展 IO 方案** 支持 GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键；边界条件：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **MSP430 SBW 引脚**：复用/功能为 TEST + RST/NMI 两线调试；默认 WDT 开启；电气与使用约束：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 驱动能力与感性负载**（MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发）：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）** 支持 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 开漏总线（I2C/1-Wire） | I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出 | 上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V） | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 上电默认状态 | STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入 | 上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | BBB AIN0–AIN7 最大 1.8V | 3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 全志 H3/H6/D1 引脚复用 | PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用 | 设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 8051 P0 开漏 | 经典 8051 P0 口开漏，其他端口准双向弱上拉 | P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：USB D+/D-
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台外设/寄存器对照的「USB D+/D-」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。
- 边界条件：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「USB D+/D-」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB D+/D-」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 跨平台外设/寄存器对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-peripheral-pinout-002](./r01-cross-peripheral-pinout-002.md)

---

**上一篇**：[跨平台外设/寄存器对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP3](./r01-cross-peripheral-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照引脚映射速查表：AVR RESET / SPIEN（ESP32-S3 /](./r01-cross-peripheral-pinout-007.md)
