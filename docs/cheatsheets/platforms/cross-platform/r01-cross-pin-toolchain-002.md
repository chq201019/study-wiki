---
title: "跨平台引脚复用与电气工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：STM32 构建/烧录；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台引脚复用与电气工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32 构建/烧录**：命令 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；适用/版本：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；说明：SWD/BOOT0/目标供电；RDP 解锁会擦除。
2. **通用 GDB/调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver；执行前确认端口/目标/权限与环境变量。
3. **静态检查/格式化**：`clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`；版本边界：按项目工具链；备注：嵌入式编译数据库/交叉宏；不要忽略真实警告；失败时先看首个 error/日志，不要反复盲目重试。
4. **AVR 编译烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份。
5. **逻辑分析仪抓包** — 执行 `Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART`（硬件/软件工具）；操作要点：共地；通道数/采样率足够；解码设置匹配（地址/速率/位序）；执行前确认端口/目标/权限与环境变量。
6. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同。
8. **功耗测量** — 执行 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`（仪器）；操作要点：断开调试器/LED；不同模式平均/峰值电流；执行前确认端口/目标/权限与环境变量。
9. **ESP-IDF 构建/烧录**：`idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor`；版本边界：ESP-IDF v5.5.x；备注：对应平台 ESP32 系列；target/串口/权限/驱动；失败时先看首个 error/日志，不要反复盲目重试。
10. **MSP430 构建/烧录**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug 0.25；说明：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动。
11. **库管理/离线构建** — 执行 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`（各工具链）；操作要点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit；执行前确认端口/目标/权限与环境变量。
12. **RP2040/RP2350 构建/烧录**：`cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2；RP2350 平台/架构选择；family ID；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| 通用 GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver |
| 静态检查/格式化 | clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck | 按项目工具链 | 嵌入式编译数据库/交叉宏；不要忽略真实警告 |
| AVR 编译烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份 |
| 逻辑分析仪抓包 | Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART | 硬件/软件工具 | 共地；通道数/采样率足够；解码设置匹配（地址/速率/位序） |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 通用 GDB/调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'
# 静态检查/格式化 | 按项目工具链
clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck
# AVR 编译烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
# 逻辑分析仪抓包 | 硬件/软件工具
Saleae/DSLogic/低成本 24MHz 分析仪；PulseView/协议解码 I2C/SPI/UART
```

## 使用与核验建议

把本表当作跨平台引脚复用与电气的「STM32 构建/烧录」检查单：硬件上先查 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：SWD/BOOT0/目标供电；RDP 解锁会擦除。
- 边界条件：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「STM32 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-pin-toolchain-004](./r01-cross-pin-toolchain-004.md)

---

**上一篇**：[跨平台引脚复用与电气工具链命令速查表：RP2040/RP2350 UF2（ESP32-S3 /](./r01-cross-pin-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气工具链命令速查表：通用反汇编/尺寸（ESP32-S3 / STM32 /](./r01-cross-pin-toolchain-003.md)
