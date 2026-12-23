---
title: "跨平台模块接线引脚映射速查表：电气与驱动能力（跨平台模块接线）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线引脚映射速查表：电气与驱动能力（跨平台模块接线）；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台模块接线引脚映射速查表：电气与驱动能力（跨平台模块接线）（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（跨平台模块接线）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **跨平台迁移检查表**（列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试）：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **RS485/CAN 终端与共地** 支持 RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端；边界条件：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **AVR RESET 复用 / RSTDISBL**：复用/功能为 RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO；电气与使用约束：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **上电默认状态**（STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入）：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BeagleBone ADC 1.8V 上限** 支持 P9_39–P9_33 AIN0–AIN7，最大输入 1.8V；边界条件：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（跨平台模块接线）**：复用/功能为 UART TX=ESP32-S3 GPIO43 / STM32 PA9 / RP2040 GP0 / Linux UART TX、RX=ESP32-S3 GPIO44 / STM32 PA10 / RP2040 GP1 / Linux UART RX；I2C SDA=ESP32-S3 GPIO8 / STM32 PB7 / RP2040 GP0 / Linux I2C SDA、SCL=ESP32-S3 GPIO9 / STM32 PB6 / RP2040 GP1 / Linux I2C SCL；SPI MOSI=ESP32-S3 GPIO11 / STM32 PA7 / RP2040 GP3 / Linux SPI MOSI、SCK=ESP32-S3 GPIO12 / STM32 PA5 / RP2040 GP2 / Linux SPI SCLK；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **I2C 上拉电压选择**（上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容）：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源与去耦（跨平台模块接线）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：3.3V 与 5V 模块共存：共地、电平转换、上拉电阻、限流；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **MSP430 SBW 引脚**：复用/功能为 TEST + RST/NMI 两线调试；默认 WDT 开启；电气与使用约束：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电平转换选型**（单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET）：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）** 支持 GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注）；边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（跨平台模块接线） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 跨平台迁移检查表 | 列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试 | 逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| RS485/CAN 终端与共地 | RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端 | 收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| AVR RESET 复用 / RSTDISBL | RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO | 启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| 上电默认状态 | STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入 | 上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC 1.8V 上限 | P9_39–P9_33 AIN0–AIN7，最大输入 1.8V | 3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：电气与驱动能力（跨平台模块接线）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台模块接线项目评审时，可按「电气与驱动能力（跨平台模块接线）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（跨平台模块接线）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（跨平台模块接线）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-wiring-pinout-005](./r01-cross-wiring-pinout-005.md)

---

**上一篇**：[跨平台模块接线引脚映射速查表：树莓派 40-pin ID EEPROM 引脚（ESP32-S3](./r01-cross-wiring-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（](./r01-cross-wiring-porting-001.md)
