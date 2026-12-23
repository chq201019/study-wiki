---
title: "跨平台移植指南+验证清单引脚映射速查表：串口电平（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：串口电平；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单引脚映射速查表：串口电平（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口电平**：复用/功能为 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换；电气与使用约束：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **调试接口与引脚保留** 支持 SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留；边界条件：外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（跨平台移植指南+验证清单）**：复用/功能为源平台→目标平台迁移步骤、差异对照与验收清单的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **nRF APPROTECT / reset** 支持 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；边界条件：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **驱动电流/灌电流**：复用/功能为 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；电气与使用约束：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **STM32 BOOT0/BOOT1 与 SWD**（BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK）：BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（跨平台移植指南+验证清单）** 支持 UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电源与去耦（跨平台移植指南+验证清单）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：迁移前先核对供电/电平/引脚耐压与调试接口；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **RP2040/RP2350 BOOTSEL/Flash CS**（BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2）：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **树莓派 40-pin ID EEPROM 引脚** 支持 GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用；边界条件：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口电平 | 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换 | USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 调试接口与引脚保留 | SWD/JTAG/SBW/ISP/UART console/BOOT 按键/测试点需预留 | 外壳/结构/PCB 需留测试点/排针；量产可能禁调试口；迁移/改板时别把调试脚全占满；预留串口日志点可大幅降低调试成本 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（跨平台移植指南+验证清单） | 源平台→目标平台迁移步骤、差异对照与验收清单的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| nRF APPROTECT / reset | nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO | 量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：串口电平
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台移植指南+验证清单的「串口电平」检查单：硬件上先查 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND。
- 边界条件：复位电路 10uF+10k；下载工具先点下载再上电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「串口电平」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口电平」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-porting-pinout-003](./r01-cross-porting-pinout-003.md)

---

**上一篇**：[跨平台移植指南+验证清单引脚映射速查表：ADC/模拟输入（跨平台移植指南+验证清单）（ESP3](./r01-cross-porting-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与](./r01-cross-porting-porting-001.md)
