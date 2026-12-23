---
title: "跨平台引脚复用与电气引脚映射速查表：引脚占用与扩展 IO 方案（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气引脚映射速查表：引脚占用与扩展 IO 方案；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气引脚映射速查表：引脚占用与扩展 IO 方案（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚占用与扩展 IO 方案**：复用/功能为 GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键；电气与使用约束：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **驱动电流/灌电流**（MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED）：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **串口电平** 支持 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换；边界条件：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **USB D+/D-**：复用/功能为 ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB；电气与使用约束：USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **RK3568 GPIO 全局编号公式**（bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49）：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **MSP430 SBW 引脚** 支持 TEST + RST/NMI 两线调试；默认 WDT 开启；边界条件：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（跨平台引脚复用与电气）**：复用/功能为引脚复用、strapping、电平与驱动能力对照的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **AVR RESET / SPIEN**（RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试）：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO 驱动能力与感性负载** 支持 MCU GPIO 一般数 mA–20mA，不能直接驱动继电器/电机/大功率 LED；5V 继电器模块在 3.3V GPIO 下可能不触发；边界条件：用 MOSFET/三极管/达林顿/驱动芯片；感性负载并续流二极管；共地；独立供电；GPIO 过流会损坏芯片/复位；继电器模块高/低触发差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（跨平台引脚复用与电气）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **AVR RESET 复用 / RSTDISBL**（RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO）：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **跨平台迁移检查表** 支持列 12 项：逻辑电平、引脚复用、strapping/BOOT、调试接口、时钟、ADC 参考、驱动电流、上拉、电源时序、封装、SDK 版本、回归测试；边界条件：逐项打勾后再焊接/改板；每项给出目标平台手册章节作为验收依据；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚占用与扩展 IO 方案 | GPIO 不够时用 I2C/SPI IO 扩展（PCF8574/MCP23017/74HC595）、矩阵按键、ADC 分压按键 | 扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 驱动电流/灌电流 | MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED | 用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 串口电平 | 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换 | USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| USB D+/D- | ESP32-S2/S3、RP2040、nRF52840、STM32 部分型号、树莓派均有 USB | USB 差分对走线 90Ω、等长、少过孔；USB 5V 供电加 ESD 防护与去耦 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| RK3568 GPIO 全局编号公式 | bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49 | Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| MSP430 SBW 引脚 | TEST + RST/NMI 两线调试；默认 WDT 开启 | 只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00） | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：引脚占用与扩展 IO 方案
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 上落实「引脚占用与扩展 IO 方案」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：扩展 IO 驱动能力有限/延迟；I2C 地址冲突；上电默认状态；扩展芯片上电默认高阻/输入需上下拉；中断合并/轮询延迟；不要用于高速/精确定时信号。
- 边界条件：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「引脚占用与扩展 IO 方案」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚占用与扩展 IO 方案」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-pin-pinout-004](./r01-cross-pin-pinout-004.md)

---

**上一篇**：[跨平台引脚复用与电气引脚映射速查表：全志 H3/H6/D1 引脚复用（ESP32-S3 / S](./r01-cross-pin-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32 / R](./r01-cross-pin-pinout-006.md)
