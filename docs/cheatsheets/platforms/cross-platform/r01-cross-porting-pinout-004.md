---
title: "跨平台移植指南+验证清单引脚映射速查表：电气与驱动能力（跨平台移植指南+验证清单）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：电气与驱动能力（跨平台移植指南+验证清单）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单引脚映射速查表：电气与驱动能力（跨平台移植指南+验证清单）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（跨平台移植指南+验证清单）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **BeagleBone ADC 1.8V 上限**（P9_39–P9_33 AIN0–AIN7，最大输入 1.8V）：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **USB 5V 供电与 D+/D-** 支持 USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线；边界条件：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **STM32 FT 引脚**：复用/功能为 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；电气与使用约束：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **STM32 BOOT0/BOOT1 与 SWD**（BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK）：BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电平转换方案选择** 支持单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换；边界条件：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **全志 H3/H6/D1 引脚复用**：复用/功能为 PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用；电气与使用约束：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **模拟输入范围汇总**（ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考）：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **驱动电流/灌电流** 支持 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **MSP430 SBW 引脚**：复用/功能为 TEST + RST/NMI 两线调试；默认 WDT 开启；电气与使用约束：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **I2C 上拉电压选择**（上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容）：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **引脚分配与 strapping 检查（跨平台移植指南+验证清单）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号；迁移前先核对供电/电平/引脚耐压与调试接口；按源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（跨平台移植指南+验证清单） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | P9_39–P9_33 AIN0–AIN7，最大输入 1.8V | 3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| USB 5V 供电与 D+/D- | USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线 | USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| STM32 FT 引脚 | 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍 | 查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0/BOOT1 与 SWD | BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK | BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 电平转换方案选择 | 单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换 | 确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电气与驱动能力（跨平台移植指南+验证清单）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台移植指南+验证清单的「电气与驱动能力（跨平台移植指南+验证清单）」问题时，先对照本表确认 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（跨平台移植指南+验证清单）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（跨平台移植指南+验证清单）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-porting-pinout-002](./r01-cross-porting-pinout-002.md)

---

**上一篇**：[跨平台移植指南+验证清单引脚映射速查表：AVR RESET / SPIEN（ESP32 ↔ S](./r01-cross-porting-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32 ↔ ST](./r01-cross-porting-pinout-005.md)
