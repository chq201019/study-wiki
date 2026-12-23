---
title: "跨平台引脚复用与电气引脚映射速查表：Linux SBC GPIO 编号（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气引脚映射速查表：Linux SBC GPIO 编号；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台引脚复用与电气引脚映射速查表：Linux SBC GPIO 编号（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Linux SBC GPIO 编号**：复用/功能为树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；电气与使用约束：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **1-Wire / DS18B20 上拉** 支持 DQ 线上 4.7kΩ 上拉到逻辑电压（3.3V 或 5V）；边界条件：长线需减小上拉/屏蔽/降低速率；寄生供电需强上拉；上拉过小增加功耗/拉不动；过大导致上升沿慢/通信失败；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **模拟输入范围**：复用/功能为 ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V；电气与使用约束：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **5V 逻辑平台（AVR/ATmega、8051/STC）**（GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet）：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **模拟输入范围汇总** 支持 ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考；边界条件：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（跨平台引脚复用与电气）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568；3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流；按各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **AVR RESET / SPIEN**（RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试）：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **STM32 FT 引脚** 支持 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；边界条件：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **RP2040/RP2350 BOOTSEL/Flash CS**：复用/功能为 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；电气与使用约束：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Linux SBC 3.3V 与 5V 容忍**（树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍）：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **8051 P0 开漏** 支持经典 8051 P0 口开漏，其他端口准双向弱上拉；边界条件：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Linux SBC GPIO 编号 | 树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同 | 不要跨板硬编码编号；用 'gpioinfo'/设备树 label 查，改板先重查映射 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 1-Wire / DS18B20 上拉 | DQ 线上 4.7kΩ 上拉到逻辑电压（3.3V 或 5V） | 长线需减小上拉/屏蔽/降低速率；寄生供电需强上拉；上拉过小增加功耗/拉不动；过大导致上升沿慢/通信失败 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 5V 逻辑平台（AVR/ATmega、8051/STC） | GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet | 3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围汇总 | ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考 | 分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：Linux SBC GPIO 编号
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台引脚复用与电气项目评审时，可按「Linux SBC GPIO 编号」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。
- 边界条件：复位电路 10uF+10k；下载工具先点下载再上电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「Linux SBC GPIO 编号」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Linux SBC GPIO 编号」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-pin-pinout-002](./r01-cross-pin-pinout-002.md)

---

**上一篇**：[跨平台引脚复用与电气引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32 / R](./r01-cross-pin-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚](./r01-cross-pin-porting-001.md)
