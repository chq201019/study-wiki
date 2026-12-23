---
title: "跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：固件格式/地址；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件格式/地址**：命令 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；适用/版本：各平台工具链；说明：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM。
2. **库管理/离线构建** — 执行 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`（各工具链）；操作要点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；执行前确认端口/目标/权限与环境变量。
3. **串口监控统一**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致；失败时先看首个 error/日志，不要反复盲目重试。
4. **通用反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；适用/版本：GNU Arm Embedded 13.x；说明：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
5. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；执行前确认端口/目标/权限与环境变量。
6. **MSP430 编译烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线；tilib 驱动；先停 WDT；失败时先看首个 error/日志，不要反复盲目重试。
7. **静态检查/格式化**：命令 `clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`；适用/版本：按项目工具链；说明：嵌入式编译数据库/交叉宏；不要忽略真实警告。
8. **AVR 编译烧录** — 执行 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`（avr-gcc 7.3.0 / avrdude 8.0）；操作要点：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；执行前确认端口/目标/权限与环境变量。
9. **内存/栈使用分析**：`arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；版本边界：各工具链；备注：Flash/RAM 余量/栈高水位；大库裁剪；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `picocom -b 115200 /dev/ttyUSB0`；适用/版本：picocom 3.1 / minicom 2.9；说明：TX/RX 交叉+GND；3.3V TTL；console 占用。
11. **擦除恢复** — 执行 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`（各平台官方工具）；操作要点：提前备份与演练；保留恢复模式；执行前确认端口/目标/权限与环境变量。
12. **AVR 构建/烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 固件格式/地址 | .elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族） | 各平台工具链 | 烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM |
| 库管理/离线构建 | arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定 | 各工具链 | 版本固定/lockfile；离线镜像/缓存；记录 SDK commit |
| 串口监控统一 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | 3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致 |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本 |
| MSP430 编译烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线；tilib 驱动；先停 WDT |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 固件格式/地址 | 各平台工具链
.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）
# 库管理/离线构建 | 各工具链
arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定
# 串口监控统一 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# 通用反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
```

## 使用与核验建议

本页聚焦跨平台错误码对照的「固件格式/地址」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM。
- 边界条件：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「固件格式/地址」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件格式/地址」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-error-toolchain-002](./r01-cross-error-toolchain-002.md)

---

**上一篇**：[跨平台错误码对照移植/验证速查表：从 ATmega328P 迁到 RP2040：工具链与烧录（](./r01-cross-error-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：调试接口（ESP32 / STM32 / RP2040 /](./r01-cross-error-toolchain-002.md)
