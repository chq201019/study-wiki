---
title: "跨平台引脚复用与电气引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气引脚映射速查表：全志 H3/H6/D1 引脚复用；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **全志 H3/H6/D1 引脚复用**：复用/功能为 PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用；电气与使用约束：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（跨平台引脚复用与电气）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **USB D+/D-** 支持 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；边界条件：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **驱动电流/灌电流**：复用/功能为 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；电气与使用约束：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电平转换方案选择**（单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换）：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **8051 复位极性** 支持 8051 高电平复位；STC 冷启动下载需断电重新上电；边界条件：复位电路 10uF+10k；下载工具先点下载再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **STM32 FT 引脚**：复用/功能为 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；电气与使用约束：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电气与驱动能力（跨平台引脚复用与电气）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电平转换选型** 支持单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；边界条件：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **nRF APPROTECT / NFC 引脚**：复用/功能为 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；电气与使用约束：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **AVR RESET 复用 / RSTDISBL**（RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO）：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Linux SBC 3.3V 与 5V 容忍** 支持树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍；边界条件：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 全志 H3/H6/D1 引脚复用 | PA/PB/PC/PD/PE/PF/PG/PL 等端口；TWI/SPI/UART/PWM 复用 | 设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台引脚复用与电气） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 驱动电流/灌电流 | MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED | 用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 电平转换方案选择 | 单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换 | 确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：全志 H3/H6/D1 引脚复用
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台引脚复用与电气的「全志 H3/H6/D1 引脚复用」检查单：硬件上先查 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：设备树 sunxi-pinctrl 配置；上电默认功能可能是外设；D1 引脚功能不同；板卡 pinout 与 SoC datasheet 需同时核对；D1 RISC-V 工具链/系统不同。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「全志 H3/H6/D1 引脚复用」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「全志 H3/H6/D1 引脚复用」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台引脚复用与电气引脚映射速查表：电气与驱动能力（跨平台引脚复用与电气）（ESP32-S3](./r01-cross-pin-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气引脚映射速查表：引脚占用与扩展 IO 方案（ESP32-S3 / STM3](./r01-cross-pin-pinout-005.md)
