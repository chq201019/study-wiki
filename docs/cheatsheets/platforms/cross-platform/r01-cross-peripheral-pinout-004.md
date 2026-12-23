---
title: "跨平台外设/寄存器对照引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照引脚映射速查表：树莓派 40-pin ID EEPROM 引脚；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台外设/寄存器对照引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **树莓派 40-pin ID EEPROM 引脚**：复用/功能为 GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用；电气与使用约束：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）**（GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注））：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC/模拟输入（跨平台外设/寄存器对照）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **MSP430 SBW 引脚**：复用/功能为 TEST + RST/NMI 两线调试；默认 WDT 开启；电气与使用约束：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **RS485/CAN 终端与共地**（RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端）：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **8051 复位极性** 支持 8051 高电平复位；STC 冷启动下载需断电重新上电；边界条件：复位电路 10uF+10k；下载工具先点下载再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **MSP430 RST/NMI 与 TEST（SBW）**：复用/功能为 TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动；电气与使用约束：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源与去耦（跨平台外设/寄存器对照）**（VDD/GND/VDDA/IO 电压域与去耦）：3.3V 逻辑为主；AVR/8051 5V；BeagleBone ADC 1.8V 上限；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **STM32 FT 引脚** 支持 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；边界条件：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone ADC 1.8V 上限**：复用/功能为 BBB AIN0–AIN7 最大 1.8V；电气与使用约束：3.3V/5V 模拟信号必须分压或运放调理；否则损坏 SoC。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **BeagleBone ADC 1.8V 上限**（P9_39–P9_33 AIN0–AIN7，最大输入 1.8V）：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RP2040/RP2350 BOOTSEL/Flash CS** 支持 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；边界条件：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 树莓派 40-pin ID EEPROM 引脚 | GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用 | 一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派） | GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注） | 5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台外设/寄存器对照） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| MSP430 SBW 引脚 | TEST + RST/NMI 两线调试；默认 WDT 开启 | 只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00） | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| RS485/CAN 终端与共地 | RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端 | 收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：树莓派 40-pin ID EEPROM 引脚
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台外设/寄存器对照「树莓派 40-pin ID EEPROM 引脚」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别。
- 边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「树莓派 40-pin ID EEPROM 引脚」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「树莓派 40-pin ID EEPROM 引脚」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-peripheral-pinout-005](./r01-cross-peripheral-pinout-005.md)

---

**上一篇**：[跨平台外设/寄存器对照引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32F4](./r01-cross-peripheral-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP3](./r01-cross-peripheral-pinout-005.md)
