---
title: "跨平台 API 对照引脚映射速查表：串口/总线默认引脚（跨平台 API 对照）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：串口/总线默认引脚（跨平台 API 对照）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台 API 对照引脚映射速查表：串口/总线默认引脚（跨平台 API 对照）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（跨平台 API 对照）**：复用/功能为 UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB 5V 供电与 D+/D-**（USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线）：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **模拟输入范围** 支持 ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V；边界条件：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ESP32 strapping 引脚**：复用/功能为 ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15；电气与使用约束：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **USB D+/D-**（ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB）：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **I2C 上拉电压选择** 支持上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容；边界条件：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **RS485/CAN 终端与共地**：复用/功能为 RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端；电气与使用约束：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **AVR RESET 复用 / RSTDISBL**（RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO）：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **开漏总线（I2C/1-Wire）** 支持 I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出；边界条件：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（跨平台 API 对照）**：复用/功能为跨平台统一 3.3V 逻辑（AVR/8051 为 5V，需电平转换）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RP2040/RP2350 BOOTSEL** 支持 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；边界条件：无需外部串口芯片；UF2 family ID 两代不同，不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（跨平台 API 对照） | UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| USB 5V 供电与 D+/D- | USB 5V→板载 LDO 3.3V；D+/D- 差分 90Ω 走线 | USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| ESP32 strapping 引脚 | ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15 | 迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| I2C 上拉电压选择 | 上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容 | 3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：串口/总线默认引脚（跨平台 API 对照）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台 API 对照项目评审时，可按「串口/总线默认引脚（跨平台 API 对照）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：USB 电流能力/线材压降；ESD 防护；D+/D- 不要反接；仅充电线无数据；USB 枚举失败先查供电/时钟/描述符/走线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（跨平台 API 对照）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（跨平台 API 对照）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-api-pinout-001](./r01-cross-api-pinout-001.md)

---

**上一篇**：[跨平台 API 对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4](./r01-cross-api-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：AVR RESET 复用 / RSTDISBL（ESP32](./r01-cross-api-pinout-005.md)
