---
title: "跨平台 API 对照工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照工具链命令速查表：RP2040/RP2350 UF2；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台 API 对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派 / 各平台官方 SDK 2026-12 核验版本"
sources:
  - "各平台官方 SDK 与 API 参考文档（2026-12 核验版）"
  - "Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x"
  - "Linux libgpiod v2.x / MicroPython v1.24+ 文档"
  - "跨平台 API 对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台 API 对照工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 UF2**：命令 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：pico-sdk v2.1.x / picotool 2.x；说明：BOOTSEL/UF2 family ID；RP2350 平台/架构。
2. **RP2040/RP2350 构建/烧录** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2；RP2350 平台/架构选择；family ID；执行前确认端口/目标/权限与环境变量。
3. **MSP430 构建/烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；失败时先看首个 error/日志，不要反复盲目重试。
4. **nRF west 构建烧录**：命令 `west build -b nrf52840dk/nrf52840 app && west flash`；适用/版本：nRF Connect SDK v3.0.x；说明：board target 格式；nRF53 双核；APPROTECT recover。
5. **AVR 编译烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；执行前确认端口/目标/权限与环境变量。
6. **擦除恢复**：`esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；版本边界：各平台官方工具；备注：提前备份与演练；保留恢复模式；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同。
8. **Linux 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host './app'`（OpenSSH 9.x）；操作要点：架构/libc；systemd；权限/组；执行前确认端口/目标/权限与环境变量。
9. **固件格式/地址**：`.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；版本边界：各平台工具链；备注：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；失败时先看首个 error/日志，不要反复盲目重试。
10. **STM32 构建/烧录**：命令 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；适用/版本：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；说明：SWD/BOOT0/目标供电；RDP 解锁会擦除。
11. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
12. **库管理/离线构建**：`arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；版本边界：各工具链；备注：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| RP2040/RP2350 UF2 | cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2 family ID；RP2350 平台/架构 |
| RP2040/RP2350 构建/烧录 | cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2 | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2；RP2350 平台/架构选择；family ID |
| MSP430 构建/烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动 |
| nRF west 构建烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | board target 格式；nRF53 双核；APPROTECT recover |
| AVR 编译烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份 |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |

## 命令 / 代码片段

```bash
# 跨平台 API 对照 常用命令片段（按本表顺序执行）
# RP2040/RP2350 UF2 | pico-sdk v2.1.x / picotool 2.x
cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u
# RP2040/RP2350 构建/烧录 | pico-sdk v2.1.x / picotool 2.x
cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2
# MSP430 构建/烧录 | MSP430-GCC 9.3.1.11 / mspdebug 0.25
msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"
# nRF west 构建烧录 | nRF Connect SDK v3.0.x
west build -b nrf52840dk/nrf52840 app && west flash
# AVR 编译烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
```

## 使用与核验建议

本页聚焦跨平台 API 对照的「RP2040/RP2350 UF2」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：BOOTSEL/UF2 family ID；RP2350 平台/架构。
- 边界条件：BOOTSEL/UF2；RP2350 平台/架构选择；family ID。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 UF2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 UF2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- Arduino Reference / ESP-IDF v5.5 / STM32Cube HAL v1.28 / Pico SDK v2.1 / Zephyr 4.x
- Linux libgpiod v2.x / MicroPython v1.24+ 文档
- 跨平台 API 对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-api-toolchain-008](./r01-cross-api-toolchain-008.md)

---

**上一篇**：[跨平台 API 对照移植/验证速查表：从 STM32L0 迁到 MSP430G2 Launch](./r01-cross-api-porting-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照工具链命令速查表：8051 编译下载（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-002.md)
