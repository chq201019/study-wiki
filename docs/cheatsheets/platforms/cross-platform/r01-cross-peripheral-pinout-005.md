---
title: "跨平台外设/寄存器对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照引脚映射速查表：AVR RESET 复用 / RSTDISBL；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台外设/寄存器对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AVR RESET 复用 / RSTDISBL**：复用/功能为 RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO；电气与使用约束：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC/模拟输入（跨平台外设/寄存器对照）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（跨平台外设/寄存器对照）** 支持 ESP32 GPIO0/S3 GPIO0 / STM32 BOOT0 / RP2040 BOOTSEL / AVR RESET / ESP32 JTAG / STM32 PA13-14 / RP2040 SWD / 8051 ISP / MSP430 SBW / Linux SSH+UART；边界条件：记录跨平台外设/寄存器对照下载/调试引脚、电平与工具链（官方 TRM / Reference Manual 2026-12 核验版）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **8051 P0 开漏**：复用/功能为经典 8051 P0 口开漏，其他端口准双向弱上拉；电气与使用约束：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **8051 EA/VPP 与 P0 开漏**（EA 高=内部 Flash（STC 需接高）；P0 开漏输出）：P0 高电平需外接上拉；EA 接地会取外部 ROM；经典 8051 最小系统常见错误：EA 悬空/P0 无上拉导致不运行/无高电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Linux SBC GPIO 编号** 支持树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；边界条件：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **低功耗/唤醒（跨平台外设/寄存器对照）**：复用/功能为 3.3V 逻辑为主；AVR/8051 5V；BeagleBone ADC 1.8V 上限；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电平转换选型**（单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET）：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **5V 逻辑平台（AVR/ATmega、8051/STC）** 支持 GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet；边界条件：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **树莓派 40-pin ID EEPROM 引脚**：复用/功能为 GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用；电气与使用约束：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **STM32 BOOT0**（BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动）：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **MSP430 RST/NMI 与 TEST（SBW）** 支持 TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动；边界条件：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| AVR RESET 复用 / RSTDISBL | RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO | 启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台外设/寄存器对照） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（跨平台外设/寄存器对照） | ESP32 GPIO0/S3 GPIO0 / STM32 BOOT0 / RP2040 BOOTSEL / AVR RESET / ESP32 JTAG / STM32 PA13-14 / RP2040 SWD / 8051 ISP / MSP430 SBW / Linux SSH+UART | 记录跨平台外设/寄存器对照下载/调试引脚、电平与工具链（官方 TRM / Reference Manual 2026-12 核验版）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 8051 P0 开漏 | 经典 8051 P0 口开漏，其他端口准双向弱上拉 | P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| 8051 EA/VPP 与 P0 开漏 | EA 高=内部 Flash（STC 需接高）；P0 开漏输出 | P0 高电平需外接上拉；EA 接地会取外部 ROM；经典 8051 最小系统常见错误：EA 悬空/P0 无上拉导致不运行/无高电平 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |
| Linux SBC GPIO 编号 | 树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同 | 不要跨板硬编码编号；用 'gpioinfo'/设备树 label 查，改板先重查映射 | 按跨平台外设/寄存器对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台外设/寄存器对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：AVR RESET 复用 / RSTDISBL
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台外设/寄存器对照的「AVR RESET 复用 / RSTDISBL」往往牵涉时钟、复用与电平三处约束，ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse。
- 边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「AVR RESET 复用 / RSTDISBL」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「AVR RESET 复用 / RSTDISBL」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-peripheral-pinout-007](./r01-cross-peripheral-pinout-007.md)

---

**上一篇**：[跨平台外设/寄存器对照引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP3](./r01-cross-peripheral-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4](./r01-cross-peripheral-pinout-006.md)
