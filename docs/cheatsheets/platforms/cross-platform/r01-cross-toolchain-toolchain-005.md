---
title: "跨平台工具链命令工具链命令速查表：8051 编译下载（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令工具链命令速查表：8051 编译下载；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台工具链命令工具链命令速查表：8051 编译下载（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **8051 编译下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6；说明：冷启动握手；P3.0/P3.1；型号/选项。
2. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
3. **ESP32 构建/烧录**：`idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；版本边界：ESP-IDF v5.5.x；备注：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；失败时先看首个 error/日志，不要反复盲目重试。
4. **调试接口**：命令 `ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART`；适用/版本：各平台文档；说明：共地/电平/驱动/权限；调试锁定风险。
5. **固件格式/地址** — 执行 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`（各平台工具链）；操作要点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；执行前确认端口/目标/权限与环境变量。
6. **通用 GDB/调试**：`arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver；失败时先看首个 error/日志，不要反复盲目重试。
7. **版本固定/CI**：命令 `# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；适用/版本：各平台工具链；说明：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test。
8. **CAN/RS485 调试** — 执行 `candump/cansend；RS485 USB 转换器；逻辑分析仪`（can-utils/硬件）；操作要点：120Ω 终端；波特率；DE 切换；双绞线；执行前确认端口/目标/权限与环境变量。
9. **RP2040/RP2350 构建/烧录**：`cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2；RP2350 平台/架构选择；family ID；失败时先看首个 error/日志，不要反复盲目重试。
10. **8051 构建/下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6 / STC-ISP v6.92；说明：冷启动下载；P3.0/P3.1 TX/RX 交叉；型号/协议/波特率。
11. **ESP-IDF 构建/烧录** — 执行 `idf.py set-target esp32s3 && idf.py build && idf.py -p PORT flash monitor`（ESP-IDF v5.5.x）；操作要点：对应平台 ESP32 系列；target/串口/权限/驱动；执行前确认端口/目标/权限与环境变量。
12. **AVR 编译烧录**：`avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；版本边界：avr-gcc 7.3.0 / avrdude 8.0；备注：F_CPU/CKDIV8/波特率；USB-TTL 交叉；fuse 备份；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 8051 编译下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 | 冷启动握手；P3.0/P3.1；型号/选项 |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 调试接口 | ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART | 各平台文档 | 共地/电平/驱动/权限；调试锁定风险 |
| 固件格式/地址 | .elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族） | 各平台工具链 | 烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM |
| 通用 GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver |

## 命令 / 代码片段

```bash
# 跨平台工具链命令 常用命令片段（按本表顺序执行）
# 8051 编译下载 | SDCC 4.4.0 / stcgal 1.6
sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex
# 内存/栈使用分析 | 各工具链
arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 调试接口 | 各平台文档
ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART
# 固件格式/地址 | 各平台工具链
.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台工具链命令「8051 编译下载」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：冷启动握手；P3.0/P3.1；型号/选项。
- 边界条件：Flash/RAM 余量/栈高水位；大库裁剪。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「8051 编译下载」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「8051 编译下载」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-toolchain-toolchain-002](./r01-cross-toolchain-toolchain-002.md)

---

**上一篇**：[跨平台工具链命令工具链命令速查表：RP2040/RP2350 UF2（ESP-IDF / ST](./r01-cross-toolchain-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令工具链命令速查表：调试接口对比（ESP-IDF / STM32CubeIDE](./r01-cross-toolchain-toolchain-006.md)
