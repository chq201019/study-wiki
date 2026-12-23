---
title: "跨平台 API 对照工具链命令速查表：RP2040/RP2350 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照工具链命令速查表：RP2040/RP2350 构建/烧录；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照工具链命令速查表：RP2040/RP2350 构建/烧录（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RP2040/RP2350 构建/烧录**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2`；适用/版本：pico-sdk v2.1.x / picotool 2.x；说明：BOOTSEL/UF2；RP2350 平台/架构选择；family ID。
2. **CI 构建产物** — 执行 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`（GitHub Actions/本地脚本）；操作要点：缓存工具链；失败阻断；产物归档可追溯；执行前确认端口/目标/权限与环境变量。
3. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。
4. **ESP32 构建/烧录**：命令 `idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor`；适用/版本：ESP-IDF v5.5.x；说明：target/串口/BOOT/权限；USB Serial-JTAG vs UART0。
5. **擦除恢复** — 执行 `esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`（各平台官方工具）；操作要点：提前备份与演练；保留恢复模式；执行前确认端口/目标/权限与环境变量。
6. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD/BOOT0/目标供电；RDP 解锁会擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
8. **擦除/恢复** — 执行 `esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`（各平台官方工具）；操作要点：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；执行前确认端口/目标/权限与环境变量。
9. **RP2040/RP2350 UF2**：`cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：pico-sdk v2.1.x / picotool 2.x；备注：BOOTSEL/UF2 family ID；RP2350 平台/架构；失败时先看首个 error/日志，不要反复盲目重试。
10. **Linux SBC 部署**：命令 `scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`；适用/版本：OpenSSH 9.x；说明：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用。
11. **固件格式/地址** — 执行 `.elf（符号）/.bin（裸二进制）/ .hex（带地址）/ .uf2（UF2 家族）`（各平台工具链）；操作要点：烧录工具需匹配格式；bin 需指定 Flash 偏移；UF2 用拖拽/BOOT ROM；执行前确认端口/目标/权限与环境变量。
12. **功耗测量**：`PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`；版本边界：仪器；备注：断开调试器/LED；不同模式平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| RP2040/RP2350 构建/烧录 | cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2 | pico-sdk v2.1.x / picotool 2.x | BOOTSEL/UF2；RP2350 平台/架构选择；family ID |
| CI 构建产物 | 矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名 | GitHub Actions/本地脚本 | 缓存工具链；失败阻断；产物归档可追溯 |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |
| ESP32 构建/烧录 | idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor | ESP-IDF v5.5.x | target/串口/BOOT/权限；USB Serial-JTAG vs UART0 |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |

## 命令 / 代码片段

```bash
# 跨平台 API 对照 常用命令片段（按本表顺序执行）
# RP2040/RP2350 构建/烧录 | pico-sdk v2.1.x / picotool 2.x
cmake -B build -G Ninja -DPICO_BOARD=pico && cmake --build build && picotool load -f build/blink.uf2
# CI 构建产物 | GitHub Actions/本地脚本
矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名
# 反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm
# ESP32 构建/烧录 | ESP-IDF v5.5.x
idf.py set-target esp32s3 && idf.py build && idf.py -p /dev/ttyACM0 flash monitor
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
```

## 使用与核验建议

本表用于跨平台 API 对照的「RP2040/RP2350 构建/烧录」核对：先确认供电/共地与 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：BOOTSEL/UF2；RP2350 平台/架构选择；family ID。
- 边界条件：缓存工具链；失败阻断；产物归档可追溯。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「RP2040/RP2350 构建/烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RP2040/RP2350 构建/烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-api-toolchain-001](./r01-cross-api-toolchain-001.md)

---

**上一篇**：[跨平台 API 对照工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-007.md)
