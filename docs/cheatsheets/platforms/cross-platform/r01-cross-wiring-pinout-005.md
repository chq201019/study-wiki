---
title: "跨平台模块接线引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线引脚映射速查表：树莓派 40-pin ID EEPROM 引脚；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台模块接线 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 / 各平台 SDK I2C/SPI/UART/ADC API"
sources:
  - "模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）"
  - "各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）"
  - "SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图"
  - "跨平台模块接线 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台模块接线引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **树莓派 40-pin ID EEPROM 引脚**：复用/功能为 GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用；电气与使用约束：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Linux SBC 3.3V 与 5V 容忍**（树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍）：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电平转换选型** 支持单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；边界条件：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（跨平台模块接线）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派；3.3V 与 5V 模块共存：共地、电平转换、上拉电阻、限流；按模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **nRF APPROTECT / NFC 引脚** 支持 P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试；边界条件：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 驱动能力与感性负载**：复用/功能为 MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发；电气与使用约束：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（跨平台模块接线）**（UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **RP2040/RP2350 BOOTSEL/Flash CS** 支持 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；边界条件：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）**：复用/功能为 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；电气与使用约束：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **上电默认状态**（STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入）：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **USB D+/D-** 支持 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；边界条件：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 树莓派 40-pin ID EEPROM 引脚 | GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用 | 一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| Linux SBC 3.3V 与 5V 容忍 | 树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍 | 外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 电平转换选型 | 单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET | I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（跨平台模块接线） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派；3.3V 与 5V 模块共存：共地、电平转换、上拉电阻、限流；按模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| nRF APPROTECT / NFC 引脚 | P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试 | NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：树莓派 40-pin ID EEPROM 引脚
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台模块接线的「树莓派 40-pin ID EEPROM 引脚」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别。
- 边界条件：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「树莓派 40-pin ID EEPROM 引脚」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「树莓派 40-pin ID EEPROM 引脚」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）
- SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图
- 跨平台模块接线 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-wiring-pinout-003](./r01-cross-wiring-pinout-003.md)

---

**上一篇**：[跨平台模块接线引脚映射速查表：电平转换选型（ESP32-S3 / STM32F4 / RP20](./r01-cross-wiring-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线引脚映射速查表：电气与驱动能力（跨平台模块接线）（ESP32-S3 / STM3](./r01-cross-wiring-pinout-006.md)
