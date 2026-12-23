---
title: "跨平台 API 对照引脚映射速查表：电平转换方案选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照引脚映射速查表：电平转换方案选择；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照引脚映射速查表：电平转换方案选择（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换方案选择**：复用/功能为单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换；电气与使用约束：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **RP2040/RP2350 BOOTSEL/Flash CS**（BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2）：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **模拟输入范围汇总** 支持 ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考；边界条件：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **8051 复位极性**：复用/功能为 8051 高电平复位；STC 冷启动下载需断电重新上电；电气与使用约束：复位电路 10uF+10k；下载工具先点下载再上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **跨平台迁移检查表**（列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试）：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **5V 逻辑平台（AVR/ATmega、8051/STC）** 支持 GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet；边界条件：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **RP2040/RP2350 BOOTSEL**：复用/功能为 BOOTSEL 拉低 QSPI CS 进入 ROM UF2 模式；电气与使用约束：无需外部串口芯片；UF2 family ID 两代不同，不可互刷。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **nRF APPROTECT / NFC 引脚**（P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试）：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **RK3568 GPIO 全局编号公式** 支持 bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49；边界条件：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **驱动电流/灌电流**：复用/功能为 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；电气与使用约束：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **STM32 BOOT0**（BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动）：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **RS485/CAN 终端与共地** 支持 RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端；边界条件：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电平转换方案选择 | 单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换 | 确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| RP2040/RP2350 BOOTSEL/Flash CS | BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2 | 上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围汇总 | ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考 | 分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 跨平台迁移检查表 | 列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试 | 逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |
| 5V 逻辑平台（AVR/ATmega、8051/STC） | GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet | 3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换 | 按跨平台 API 对照数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台 API 对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电平转换方案选择
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上落实「电平转换方案选择」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片。
- 边界条件：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「电平转换方案选择」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电平转换方案选择」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-api-pinout-006](./r01-cross-api-pinout-006.md)

---

**上一篇**：[跨平台 API 对照引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash C](./r01-cross-api-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照引脚映射速查表：USB D+/D-（ESP32-S3 / STM32F4](./r01-cross-api-pinout-003.md)
