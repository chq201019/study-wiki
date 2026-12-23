---
title: "跨平台工具链命令引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令引脚映射速查表：RP2040/RP2350 BOOTSEL/Flash CS（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 BOOTSEL/Flash CS**：复用/功能为 BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2；电气与使用约束：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派）**（GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注））：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **RK3568 GPIO 全局编号公式** 支持 bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49；边界条件：Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **AVR RESET 复用 / RSTDISBL**：复用/功能为 RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO；电气与使用约束：启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（跨平台工具链命令）**（按目标板供电与调试器电平）：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **模拟输入范围** 支持 ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V；边界条件：分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **开漏总线（I2C/1-Wire）**：复用/功能为 I2C 需外部上拉 1.8k–10k；1-Wire 需 4.7k；开漏不可直接并联推挽输出；电气与使用约束：上拉电压必须等于逻辑电平（3.3V 平台拉到 3.3V，不可拉到 5V）。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BeagleBone ADC 1.8V 上限** 支持 P9_39–P9_33 AIN0–AIN7，最大输入 1.8V；边界条件：3.3V/5V 传感器必须分压/运放；不要直连 3.3V；BBB 模拟输入损坏风险高；其他平台 ADC 多为 3.3V 量程；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **STM32 FT 引脚**：复用/功能为 5V 容忍（FT）仅指定引脚，ADC 引脚/ VDDA 域不 5V 容忍；电气与使用约束：查数据手册 Pin Definitions 的 I/O level 列；不要假设整排都 5V 容忍。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Linux SBC 3.3V 与 5V 容忍**（树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍）：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电平转换选型** 支持单向 5V→3.3V：电阻分压（低速）/二极管钳位/电平转换芯片；双向：TXS0108/BSS138 MOSFET；边界条件：I2C 用 MOSFET 电平转换或有源芯片，不能只串电阻；高速 SPI/UART 选有源转换；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RP2040/RP2350 BOOTSEL/Flash CS | BOOTSEL 拉低 QSPI CS（GPIO_QSPI_SS）进入 Bootrom UF2 | 上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 3.3V 逻辑平台（ESP32/STM32/RP2040/nRF/MSP430/树莓派） | GPIO 均为 3.3V，非 5V 容忍（例外需查 FT 标注） | 5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| RK3568 GPIO 全局编号公式 | bank*32 + (A=0,B=8,C=16,D=24)+index，如 GPIO0_A0=0、GPIO1_C1=49 | Linux 用户态 libgpiod 用 line offset；设备树用 bank/pin 宏；注意 1.8V/3.3V 电源域；不同 SoC bank 数/引脚域不同；不要照搬树莓派 BCM 编号 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| AVR RESET 复用 / RSTDISBL | RESET 兼 ISP 与 debugWIRE；RSTDISBL 使 RESET 变 GPIO | 启用 RSTDISBL 后普通 ISP 失效需高压编程；DWEN 同样高风险；量产/开发样机保留 ISP；用 fuse 计算器核对；先备份 fuse | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（跨平台工具链命令） | 按目标板供电与调试器电平 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |
| 模拟输入范围 | ESP32/STM32/RP2040 3.3V 级；AVR 5V 级；MSP430 3.3V；BBB 1.8V | 分压/钳位保护；高阻抗信号加运放缓冲；ADC 参考电压决定满量程 | 按跨平台工具链命令数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：RP2040/RP2350 BOOTSEL/Flash CS
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

用于跨平台工具链命令项目评审时，可按「RP2040/RP2350 BOOTSEL/Flash CS」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：上电时拉低；Flash 损坏仍可进 Bootrom；自定义板需保证 CS 可控；Pico W/Pico 2 W 按键/CS 电路不同；UF2 family ID 与芯片匹配。
- 边界条件：5V 传感器输出必须经电平转换/分压；禁直接接 5V 到 3.3V GPIO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 BOOTSEL/Flash CS」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 BOOTSEL/Flash CS」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-cross-toolchain-pinout-004](./r01-cross-toolchain-pinout-004.md)

---

**上一篇**：[跨平台工具链命令引脚映射速查表：串口电平（ESP-IDF / STM32CubeIDE / P](./r01-cross-toolchain-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令引脚映射速查表：电平转换选型（ESP-IDF / STM32CubeIDE /](./r01-cross-toolchain-pinout-006.md)
