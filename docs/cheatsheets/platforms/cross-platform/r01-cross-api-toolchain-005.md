---
title: "跨平台 API 对照工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）"
description: "跨平台 API 对照工具链命令速查表：库管理/离线构建；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派与各平台官方 SDK 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台 API 对照工具链命令速查表：库管理/离线构建（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）

> **适用型号/版本**：跨平台 API 对照（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派）｜ **SDK/工具链**：各平台官方 SDK 2026-12 核验版本 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派（跨平台 API 对照）
- 芯片/内核：多平台 API 映射（Arduino / ESP-IDF / STM32 HAL / Pico SDK / Zephyr / 寄存器 / Linux）
- 存储/SDK 版本：按平台；各平台官方 SDK 2026-12 核验版本
- 文档版本：各平台官方 SDK 与 API 参考文档（2026-12 核验版）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **库管理/离线构建**：命令 `arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定`；适用/版本：各工具链；说明：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
2. **USB 抓包** — 执行 `Wireshark/USBPcap 或硬件 USB 分析仪`（软件/硬件工具）；操作要点：USB 枚举/描述符/CDC 数据；D+/D- 物理层；执行前确认端口/目标/权限与环境变量。
3. **擦除恢复**：`esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动`；版本边界：各平台官方工具；备注：提前备份与演练；保留恢复模式；失败时先看首个 error/日志，不要反复盲目重试。
4. **GDB/调试**：命令 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同。
5. **固件格式** — 执行 `.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex`（各平台工具链）；操作要点：烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID；执行前确认端口/目标/权限与环境变量。
6. **擦除/恢复**：`esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；版本边界：各平台官方工具；备注：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；失败时先看首个 error/日志，不要反复盲目重试。
7. **CI 构建产物**：命令 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；适用/版本：GitHub Actions/本地脚本；说明：缓存工具链；失败阻断；产物归档可追溯。
8. **云台/OTA 发布** — 执行 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`（各平台 OTA 工具）；操作要点：升级失败恢复；密钥管理；版本兼容；执行前确认端口/目标/权限与环境变量。
9. **日志系统**：`ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`；版本边界：各平台；备注：日志级别/缓冲/中断安全；生产裁剪/脱敏；失败时先看首个 error/日志，不要反复盲目重试。
10. **AVR 构建/烧录**：命令 `avr-gcc -mmcu=atmega328p -DF_CPU=16000000UL -Os -o app.elf app.c && avrdude -c arduino -p m328p -P PORT -U flash:w:app.hex:i`；适用/版本：avr-gcc 7.3.0 / avrdude 8.0；说明：F_CPU/波特率/复位；USB-TTL 交叉；fuse 配置。
11. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD/BOOT0/目标供电；RDP 解锁会擦除；执行前确认端口/目标/权限与环境变量。
12. **烧录前检查**：`读芯片 ID/MAC/Flash 容量；核对目标型号/镜像版本/供电；备份原固件`；版本边界：各平台工具；备注：防止烧错板/覆盖校准/安全位；量产记录；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 库管理/离线构建 | arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定 | 各工具链 | 版本固定/lockfile；离线镜像/缓存；记录 SDK commit |
| USB 抓包 | Wireshark/USBPcap 或硬件 USB 分析仪 | 软件/硬件工具 | USB 枚举/描述符/CDC 数据；D+/D- 物理层 |
| 擦除恢复 | esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动 | 各平台官方工具 | 提前备份与演练；保留恢复模式 |
| GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M SWD；RISC-V/AVR/8051/MSP430 工具不同 |
| 固件格式 | .elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex | 各平台工具链 | 烧录地址与格式匹配；bin 偏移/hex 地址/UF2 family ID |
| 擦除/恢复 | esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动 | 各平台官方工具 | 保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖 |

## 命令 / 代码片段

```bash
# 跨平台 API 对照 常用命令片段（按本表顺序执行）
# 库管理/离线构建 | 各工具链
arduino-cli lib install；west update；idf.py reconfigure；pip/npm 依赖锁定
# USB 抓包 | 软件/硬件工具
Wireshark/USBPcap 或硬件 USB 分析仪
# 擦除恢复 | 各平台官方工具
esptool.py erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / STC-ISP 冷启动
# GDB/调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'
# 固件格式 | 各平台工具链
.elf 符号 / .bin 裸二进制 / .hex 带地址 / .uf2 拖拽 / merged.hex
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台 API 对照的「库管理/离线构建」往往牵涉时钟、复用与电平三处约束，ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / STC8 / MSP430G2553 / 树莓派上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：版本固定/lockfile；离线镜像/缓存；记录 SDK commit。
- 边界条件：USB 枚举/描述符/CDC 数据；D+/D- 物理层。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台 API 对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「库管理/离线构建」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「库管理/离线构建」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[跨平台 API 对照工具链命令速查表：Linux 部署（ESP32-S3 / STM32F4](./r01-cross-api-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照工具链命令速查表：RP2040/RP2350 构建/烧录（ESP32-S3](./r01-cross-api-toolchain-006.md)
