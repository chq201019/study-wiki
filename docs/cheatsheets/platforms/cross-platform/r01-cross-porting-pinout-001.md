---
title: "跨平台移植指南+验证清单引脚映射速查表：模拟输入范围（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：模拟输入范围；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单引脚映射速查表：模拟输入范围（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟输入范围**：复用/功能为 ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V；电气与使用约束：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Linux SBC 3.3V 与 5V 容忍**（树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍）：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **上电默认状态** 支持 STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入；边界条件：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Linux SBC GPIO 编号**：复用/功能为树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；电气与使用约束：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **开漏总线（I2C/1-Wire）**（I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出）：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **8051 P0 开漏** 支持经典 8051 P0 口开漏，其他端口准双向弱上拉；边界条件：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC/模拟输入（跨平台移植指南+验证清单）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（跨平台移植指南+验证清单）**（UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB 5V 供电与 D+/D-**：复用/功能为 USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线；电气与使用约束：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **nRF APPROTECT / reset**（nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO）：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）** 支持 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| Linux SBC 3.3V 与 5V 容忍 | 树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍 | 外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 上电默认状态 | STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入 | 上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| Linux SBC GPIO 编号 | 树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同 | 不要跨板硬编码编号；用 'gpioinfo'/设备树 label 查，改板先重查映射 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 开漏总线（I2C/1-Wire） | I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出 | 上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V） | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 8051 P0 开漏 | 经典 8051 P0 口开漏，其他端口准双向弱上拉 | P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：模拟输入范围
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上落实「模拟输入范围」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程。
- 边界条件：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「模拟输入范围」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟输入范围」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-porting-pinout-004](./r01-cross-porting-pinout-004.md)

---

**上一篇**：[跨平台移植指南+验证清单外设/寄存器速查表：Boot 配置 / Strapping 引脚（ES](./r01-cross-porting-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单引脚映射速查表：5V 逻辑平台（AVR/ATmega、8051/STC](./r01-cross-porting-pinout-002.md)
