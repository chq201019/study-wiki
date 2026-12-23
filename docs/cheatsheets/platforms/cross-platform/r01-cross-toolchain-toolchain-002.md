---
title: "跨平台工具链命令工具链命令速查表：通用 GDB/调试（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令工具链命令速查表：通用 GDB/调试；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台工具链命令工具链命令速查表：通用 GDB/调试（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **通用 GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver。
2. **ESP32 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`（ESP-IDF v5.5.x）；操作要点：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`picocom -b 115200 /dev/ttyUSB0`；版本边界：picocom 3.1 / minicom 2.9；备注：TX/RX 交叉+GND；3.3V TTL；console 占用；失败时先看首个 error/日志，不要反复盲目重试。
4. **AVR 构建/烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置。
5. **CI 构建产物** — 执行 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`（GitHub Actions/本地脚本）；操作要点：缓存工具链；失败阻断；产物归档可追溯；执行前确认端口/目标/权限与环境变量。
6. **USB 抓包**：`Wireshark/USBPcap 或硬件 USB 分析仪`；版本边界：软件/硬件工具；备注：USB 枚举/描述符/CDC 数据；D+/D- 物理层；失败时先看首个 error/日志，不要反复盲目重试。
7. **MSP430 构建/烧录**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug 0.25；说明：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
8. **库管理/离线构建** — 执行 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`（各工具链）；操作要点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；执行前确认端口/目标/权限与环境变量。
9. **万用表检查**：`通断/电压/电流/二极管档/电阻（断电）`；版本边界：万用表；备注：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨；失败时先看首个 error/日志，不要反复盲目重试。
10. **nRF west 构建烧录**：命令 `west build -b nrf52840dk/nrf52840 app && west flash`；适用/版本：nRF Connect SDK v3.0.x；说明：board target 格式；nRF53 双核；APPROTECT recover。
11. **擦除/恢复** — 执行 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`（各平台官方工具）；操作要点：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；执行前确认端口/目标/权限与环境变量。
12. **擦除恢复**：`esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；版本边界：各平台官方工具；备注：提前备份与演练；保留恢复模式；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 通用 GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 串口监控 | picocom -b 115200 /dev/ttyUSB0 | picocom 3.1 / minicom 2.9 | TX/RX 交叉+GND；3.3V TTL；console 占用 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| CI 构建产物 | 矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名 | GitHub Actions/本地脚本 | 缓存工具链；失败阻断；产物归档可追溯 |
| USB 抓包 | Wireshark/USBPcap 或硬件 USB 分析仪 | 软件/硬件工具 | USB 枚举/描述符/CDC 数据；D+/D- 物理层 |

## 命令 / 代码片段

```bash
# 跨平台工具链命令 常用命令片段（按本表顺序执行）
# 通用 GDB/调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 串口监控 | picocom 3.1 / minicom 2.9
picocom -b 115200 /dev/ttyUSB0
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
# CI 构建产物 | GitHub Actions/本地脚本
矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名
```

## 使用与核验建议

本页聚焦跨平台工具链命令的「通用 GDB/调试」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver。
- 边界条件：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「通用 GDB/调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「通用 GDB/调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-toolchain-toolchain-001](./r01-cross-toolchain-toolchain-001.md)

---

**上一篇**：[跨平台工具链命令工具链命令速查表：日志系统（ESP-IDF / STM32CubeIDE /](./r01-cross-toolchain-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令工具链命令速查表：通用反汇编/尺寸（ESP-IDF / STM32CubeID](./r01-cross-toolchain-toolchain-003.md)
