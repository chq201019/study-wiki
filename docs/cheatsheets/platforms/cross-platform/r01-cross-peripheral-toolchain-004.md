---
title: "跨平台外设/寄存器对照工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）"
description: "跨平台外设/寄存器对照工具链命令速查表：STM32 构建/烧录；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 与官方 TRM / Reference Manual 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台外设/寄存器对照 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 / 官方 TRM / Reference Manual 2026-12 核验版"
sources:
  - "ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet"
  - "nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet"
  - "MSP430F5xx User's Guide SLAU208Q / RK3568 TRM"
  - "跨平台外设/寄存器对照 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台外设/寄存器对照工具链命令速查表：STM32 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）

> **适用型号/版本**：跨平台外设/寄存器对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568）｜ **SDK/工具链**：官方 TRM / Reference Manual 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568（跨平台外设/寄存器对照）
- 芯片/内核：多平台外设寄存器模型对照
- 存储/SDK 版本：按平台；官方 TRM / Reference Manual 2026-12 核验版
- 文档版本：ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32 构建/烧录**：命令 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；适用/版本：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；说明：SWD/BOOT0/目标供电；RDP 解锁会擦除。
2. **通用反汇编/尺寸** — 执行 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`（GNU Arm Embedded 13.x）；操作要点：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址；执行前确认端口/目标/权限与环境变量。
3. **AVR 构建/烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置；失败时先看首个 error/日志，不要反复盲目重试。
4. **静态检查/格式化**：命令 `clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`；适用/版本：按项目工具链；说明：嵌入式编译数据库/交叉宏；不要忽略真实警告。
5. **ESP32 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`（ESP-IDF v5.5.x）；操作要点：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；执行前确认端口/目标/权限与环境变量。
6. **MSP430 构建/烧录**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug 0.25；备注：SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动；失败时先看首个 error/日志，不要反复盲目重试。
7. **反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；适用/版本：GNU Arm Embedded 13.x；说明：各平台前缀不同；查 Flash/RAM/崩溃 PC。
8. **擦除恢复** — 执行 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`（各平台官方工具）；操作要点：提前备份与演练；保留恢复模式；执行前确认端口/目标/权限与环境变量。
9. **固件格式/地址**：`.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；版本边界：各平台工具链；备注：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；失败时先看首个 error/日志，不要反复盲目重试。
10. **固件格式**：命令 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；适用/版本：各平台工具链；说明：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID。
11. **示波器测量** — 执行 `探头接地弹簧；测电源纹波/复位/时钟/PWM/总线上升沿`（示波器）；操作要点：探头带宽/衰减；地线环路；高压差分/隔离安全；执行前确认端口/目标/权限与环境变量。
12. **功耗测量**：`PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；版本边界：仪器；备注：断开调试器/LED；不同模式平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |
| AVR 构建/烧录 | avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i | avr-gcc 7.3.0 / avrdude 8.0 | F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置 |
| 静态检查/格式化 | clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck | 按项目工具链 | 嵌入式编译数据库/交叉宏；不要忽略真实警告 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| MSP430 构建/烧录 | msp430-elf-gcc -mmcu=msp430g2553 -O2 main.c -o main.elf && mspdebug tilib "prog main.hex" | MSP430-GCC 9.3.1.11 / mspdebug 0.25 | SBW 四线 TEST/RST/VCC/GND；WDT 停狗；tilib 驱动 |

## 命令 / 代码片段

```bash
# 跨平台外设/寄存器对照 常用命令片段（按本表顺序执行）
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 通用反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80
# AVR 构建/烧录 | avr-gcc 7.3.0 / avrdude 8.0
avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i
# 静态检查/格式化 | 按项目工具链
clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
```

## 使用与核验建议

本表用于跨平台外设/寄存器对照的「STM32 构建/烧录」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SWD/BOOT0/目标供电；RDP 解锁会擦除。
- 边界条件：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台外设/寄存器对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「STM32 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP32-S3 TRM v1.8 / STM32 RM0090 Rev 19 / RP2040 Datasheet
- nRF52840 PS v1.11 / ATmega328P DS40002061B / STC8H Datasheet
- MSP430F5xx User's Guide SLAU208Q / RK3568 TRM
- 跨平台外设/寄存器对照官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-peripheral-toolchain-002](./r01-cross-peripheral-toolchain-002.md)

---

**上一篇**：[跨平台外设/寄存器对照工具链命令速查表：固件格式（ESP32-S3 / STM32F4 / R](./r01-cross-peripheral-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照工具链命令速查表：CAN/RS485 调试（ESP32-S3 / STM](./r01-cross-peripheral-toolchain-005.md)
