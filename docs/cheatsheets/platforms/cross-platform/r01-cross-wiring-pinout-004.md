---
title: "跨平台模块接线引脚映射速查表：电平转换选型（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线引脚映射速查表：电平转换选型；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线引脚映射速查表：电平转换选型（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换选型**：复用/功能为单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；电气与使用约束：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **串口/总线默认引脚（跨平台模块接线）**（UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **8051 P0 开漏**：复用/功能为经典 8051 P0 口开漏，其他端口准双向弱上拉；电气与使用约束：P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ESP32-S3 GPIO45/46 strapping**（GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置）：上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **MSP430 RST/NMI 与 TEST（SBW）** 支持 TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动；边界条件：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **8051 复位极性**：复用/功能为 8051 高电平复位；STC 冷启动下载需断电重新上电；电气与使用约束：复位电路 10uF+10k；下载工具先点下载再上电。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）**（GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注））：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电气与驱动能力（跨平台模块接线）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **5V 逻辑平台（AVR/ATmega、8051/STC）**：复用/功能为 GPIO 5V 逻辑；部分引脚可 3.3V 输入但阈值需查 datasheet；电气与使用约束：3.3V 模块输入高电平可能不够（VIH 典型 0.6VCC=3.0V 边缘）；建议电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **引脚分配与 strapping 检查（跨平台模块接线）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派；3.3V 与 5V 模块共存：共地、电平转换、上拉电阻、限流；按模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash/PSRAM/存储占用（跨平台模块接线）** 支持按平台；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电平转换选型 | 单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET | I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（跨平台模块接线） | UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 跨平台迁移检查表 | 列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试 | 逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 8051 P0 开漏 | 经典 8051 P0 口开漏，其他端口准双向弱上拉 | P0 作输出高电平必须外接上拉电阻；驱动 LED 用低电平灌电流 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| ESP32-S3 GPIO45/46 strapping | GPIO45=VDD_SPI 电压选择；GPIO46=ROM 日志/启动配置 | 上电不可被外设拉成错误电平；外部下拉/上拉需核对 esp32-s3 datasheet；迁移到 S3 时原 classic 的 GPIO12/15 strapping 功能变化，但 45/46 仍敏感；按键/模块上电电平要检查 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电平转换选型
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派上落实「电平转换选型」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换。
- 边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「电平转换选型」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电平转换选型」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-wiring-pinout-001](./r01-cross-wiring-pinout-001.md)

---

**上一篇**：[跨平台模块接线引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（E](./r01-cross-wiring-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3](./r01-cross-wiring-pinout-005.md)
