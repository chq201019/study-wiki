---
title: "跨平台引脚复用与电气工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气工具链命令速查表：反汇编/尺寸；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台引脚复用与电气工具链命令速查表：反汇编/尺寸（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；适用/版本：GNU Arm Embedded 13.x；说明：各平台前缀不同；查 Flash/RAM/崩溃 PC。
2. **8051 编译下载** — 执行 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`（SDCC 4.4.0 / stcgal 1.6）；操作要点：冷启动握手；P3.0/P3.1；型号/选项；执行前确认端口/目标/权限与环境变量。
3. **ESP32 构建/烧录**：`idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；版本边界：ESP-IDF v5.5.x；备注：target/串口/BOOT/权限；USB Serial-JTAG vs UART0；失败时先看首个 error/日志，不要反复盲目重试。
4. **RP2040/RP2350 构建/烧录**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`；适用/版本：pico-sdk v2.1.x / picotool 2.x；说明：BOOTSEL/UF2；RP2350 平台/架构选择；family ID。
5. **内存/栈使用分析** — 执行 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`（各工具链）；操作要点：Flash/RAM 余量/栈高水位；大库裁剪；执行前确认端口/目标/权限与环境变量。
6. **RP2040/RP2350 UF2**：`cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2 family ID；RP2350 平台/架构；失败时先看首个 error/日志，不要反复盲目重试。
7. **万用表检查**：命令 `通断/电压/电流/二极管档/电阻（断电）`；适用/版本：万用表；说明：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨。
8. **GDB/调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同；执行前确认端口/目标/权限与环境变量。
9. **固件格式/地址**：`.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`；版本边界：各平台工具链；备注：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；失败时先看首个 error/日志，不要反复盲目重试。
10. **烧录前检查**：命令 `读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`；适用/版本：各平台工具；说明：防止烧错板/覆盖校准/安全位；量产记录。
11. **nRF Connect SDK 构建/烧录** — 执行 `west build -b nrf52840dk/nrf52840 app && west flash`（nRF Connect SDK v3.0.x）；操作要点：Zephyr/devicetree；板名格式；APPROTECT/recover；nRF53 双核；执行前确认端口/目标/权限与环境变量。
12. **固件格式**：`.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`；版本边界：各平台工具链；备注：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |
| 8051 编译下载 | sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex | SDCC 4.4.0 / stcgal 1.6 | 冷启动握手；P3.0/P3.1；型号/选项 |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| RP2040/RP2350 构建/烧录 | cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2 | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2；RP2350 平台/架构选择；family ID |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |
| RP2040/RP2350 UF2 | cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2 family ID；RP2350 平台/架构 |

## 命令 / 代码片段

```bash
# 跨平台引脚复用与电气 常用命令片段（按本表顺序执行）
# 反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm
# 8051 编译下载 | SDCC 4.4.0 / stcgal 1.6
sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# RP2040/RP2350 构建/烧录 | pico-sdk v2.1.x / picotool 2.x
cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2
# 内存/栈使用分析 | 各工具链
arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size
```

## 使用与核验建议

用于跨平台引脚复用与电气项目评审时，可按「反汇编/尺寸」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：各平台前缀不同；查 Flash/RAM/崩溃 PC。
- 边界条件：冷启动握手；P3.0/P3.1；型号/选项。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「反汇编/尺寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「反汇编/尺寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台引脚复用与电气工具链命令速查表：MSP430 构建/烧录（ESP32-S3 / STM3](./r01-cross-pin-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气工具链命令速查表：ESP32 构建/烧录（ESP32-S3 / STM32](./r01-cross-pin-toolchain-006.md)
