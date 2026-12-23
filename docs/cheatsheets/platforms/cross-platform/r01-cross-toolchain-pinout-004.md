---
title: "跨平台工具链命令引脚映射速查表：串口电平（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令引脚映射速查表：串口电平；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台工具链命令引脚映射速查表：串口电平（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口电平**：复用/功能为 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换；电气与使用约束：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ESP32 strapping 引脚**（ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15）：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电气与驱动能力（跨平台工具链命令）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **驱动电流/灌电流**：复用/功能为 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；电气与使用约束：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **STM32 BOOT0/BOOT1 与 SWD**（BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK）：BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **PWM/定时器资源（跨平台工具链命令）** 支持构建、烧录、调试、串口、擦除、恢复命令对照的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Linux SBC GPIO 编号**：复用/功能为树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；电气与使用约束：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Linux SBC 3.3V 与 5V 容忍**（树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍）：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（跨平台工具链命令）** 支持按平台；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电平转换方案选择**：复用/功能为单向/低速：电阻分压+钳位；双向 I2C：BSS138 MOSFET/TXS0108；高速 SPI/UART：有源电平转换；电气与使用约束：确认方向/速率/上拉/使能；电平转换芯片电源两侧去耦；I2C 不能只串电阻；5V→3.3V 分压电阻影响上升沿/功耗；高速信号选专用转换芯片。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（跨平台工具链命令）**（UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **nRF APPROTECT / NFC 引脚** 支持 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；边界条件：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口电平 | 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换 | USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| ESP32 strapping 引脚 | ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15 | 迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（跨平台工具链命令） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 驱动电流/灌电流 | MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED | 用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| STM32 BOOT0/BOOT1 与 SWD | BOOT0 高=System Memory bootloader，低=Flash；PA13/PA14=SWDIO/SWCLK | BOOT0 10k 下拉；SWD 上拉/复位连接；用 SWD 时保留 PA13/PA14 可调试；固件把 PA13/PA14 配成普通 GPIO 后 ST-LINK 无法连接，需复位/BOOT0 擦除 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（跨平台工具链命令） | 构建、烧录、调试、串口、擦除、恢复命令对照的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：串口电平
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台工具链命令的「串口电平」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND。
- 边界条件：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「串口电平」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口电平」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-toolchain-pinout-002](./r01-cross-toolchain-pinout-002.md)

---

**上一篇**：[跨平台工具链命令引脚映射速查表：ESP32-S3 GPIO45/46 strapping（ES](./r01-cross-toolchain-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（](./r01-cross-toolchain-pinout-005.md)
