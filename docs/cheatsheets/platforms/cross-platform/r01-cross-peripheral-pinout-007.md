---
title: "跨平台外设/寄存器对照引脚映射速查表：AVR RESET / SPIEN（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照引脚映射速查表：AVR RESET / SPIEN；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台外设/寄存器对照引脚映射速查表：AVR RESET / SPIEN（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR RESET / SPIEN**：复用/功能为 RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试；电气与使用约束：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（跨平台外设/寄存器对照）**（多平台外设寄存器模型对照的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **STM32 FT 引脚** 支持 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；边界条件：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（跨平台外设/寄存器对照）**：复用/功能为按平台；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **模拟输入范围汇总**（ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考）：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电气与驱动能力（跨平台外设/寄存器对照）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **nRF APPROTECT / reset**：复用/功能为 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；电气与使用约束：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电平转换方案选择**（单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换）：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **1-Wire / DS18B20 上拉** 支持 DQ 线上 4.7kΩ 上拉到逻辑电压（3.3V 或 5V）；边界条件：长线需减小上拉/屏蔽/降低速率；寄生供电需强上拉；上拉过小增加功耗/拉不动；过大导致上升沿慢/通信失败；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **I2C 上拉电压选择**：复用/功能为上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容；电气与使用约束：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ESP32 strapping 引脚**（ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15）：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **驱动电流/灌电流** 支持 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| AVR RESET / SPIEN | RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试 | 保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（跨平台外设/寄存器对照） | 多平台外设寄存器模型对照的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| STM32 FT 引脚 | 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍 | 查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（跨平台外设/寄存器对照） | 按平台 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围汇总 | ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考 | 分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（跨平台外设/寄存器对照） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：AVR RESET / SPIEN
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台外设/寄存器对照的「AVR RESET / SPIEN」检查单：硬件上先查 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「AVR RESET / SPIEN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「AVR RESET / SPIEN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-peripheral-pinout-004](./r01-cross-peripheral-pinout-004.md)

---

**上一篇**：[跨平台外设/寄存器对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4](./r01-cross-peripheral-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引](./r01-cross-peripheral-porting-001.md)
