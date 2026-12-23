---
title: "跨平台引脚复用与电气引脚映射速查表：USB D+/D-（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气引脚映射速查表：USB D+/D-；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气引脚映射速查表：USB D+/D-（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB D+/D-**：复用/功能为 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；电气与使用约束：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **开漏总线（I2C/1-Wire）**（I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出）：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **树莓派 40-pin ID EEPROM 引脚** 支持 GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用；边界条件：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（跨平台引脚复用与电气）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **调试接口与引脚保留**（SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留）：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **I2C 上拉电压选择** 支持上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容；边界条件：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（跨平台引脚复用与电气）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568；3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流；按各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Linux SBC GPIO 编号**（树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同）：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **RP2040/RP2350 BOOTSEL/Flash CS** 支持 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；边界条件：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（跨平台引脚复用与电气）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **STM32 FT 引脚**（5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍）：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（跨平台引脚复用与电气）** 支持 3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 开漏总线（I2C/1-Wire） | I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出 | 上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V） | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 树莓派 40-pin ID EEPROM 引脚 | GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用 | 一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台引脚复用与电气） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| I2C 上拉电压选择 | 上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容 | 3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：USB D+/D-
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台引脚复用与电气的「USB D+/D-」往往牵涉时钟、复用与电平三处约束，ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。
- 边界条件：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「USB D+/D-」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB D+/D-」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-pin-pinout-005](./r01-cross-pin-pinout-005.md)

---

**上一篇**：[跨平台引脚复用与电气引脚映射速查表：串口/总线默认引脚（跨平台引脚复用与电气）（ESP32-S](./r01-cross-pin-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气引脚映射速查表：电气与驱动能力（跨平台引脚复用与电气）（ESP32-S3](./r01-cross-pin-pinout-003.md)
