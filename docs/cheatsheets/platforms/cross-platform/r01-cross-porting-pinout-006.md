---
title: "跨平台移植指南+验证清单引脚映射速查表：模拟输入范围汇总（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单引脚映射速查表：模拟输入范围汇总；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单引脚映射速查表：模拟输入范围汇总（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟输入范围汇总**：复用/功能为 ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考；电气与使用约束：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **上电默认状态**（STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入）：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（跨平台移植指南+验证清单）** 支持迁移前先核对供电/电平/引脚耐压与调试接口；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **STM32 BOOT0**：复用/功能为 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；电气与使用约束：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BeagleBone ADC 1.8V 上限**（P9_39–P9_33 AIN0–AIN7，最大输入 1.8V）：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **8051 复位极性** 支持 8051 高电平复位；STC 冷启动下载需断电重新上电；边界条件：复位电路 10uF+10k；下载工具先点下载再上电；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（跨平台移植指南+验证清单）**：复用/功能为源平台→目标平台迁移步骤、差异对照与验收清单的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ESP32-S3 GPIO45/46 strapping**（GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置）：上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（跨平台移植指南+验证清单）** 支持 UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC/模拟输入（跨平台移植指南+验证清单）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚占用与扩展 IO 方案**（GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键）：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **nRF APPROTECT / reset** 支持 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；边界条件：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 模拟输入范围汇总 | ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考 | 分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 上电默认状态 | STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入 | 上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（跨平台移植指南+验证清单） | 迁移前先核对供电/电平/引脚耐压与调试接口 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0 | BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动 | BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | P9_39–P9_33 AIN0–AIN7，最大输入 1.8V | 3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台移植指南+验证清单数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：模拟输入范围汇总
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台移植指南+验证清单的「模拟输入范围汇总」往往牵涉时钟、复用与电平三处约束，ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认。
- 边界条件：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「模拟输入范围汇总」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟输入范围汇总」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-porting-pinout-007](./r01-cross-porting-pinout-007.md)

---

**上一篇**：[跨平台移植指南+验证清单引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32 ↔ ST](./r01-cross-porting-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单引脚映射速查表：ADC/模拟输入（跨平台移植指南+验证清单）（ESP3](./r01-cross-porting-pinout-007.md)
