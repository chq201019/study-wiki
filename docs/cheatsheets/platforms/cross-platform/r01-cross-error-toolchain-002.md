---
title: "跨平台错误码对照工具链命令速查表：调试接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：调试接口；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照工具链命令速查表：调试接口（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试接口**：命令 `ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART`；适用/版本：各平台文档；说明：共地/电平/驱动/权限；调试锁定风险。
2. **nRF west 构建烧录** — 执行 `west build -b nrf52840dk/nrf52840 app && west flash`（nRF Connect SDK v3.0.x）；操作要点：board target 格式；nRF53 双核；APPROTECT recover；执行前确认端口/目标/权限与环境变量。
3. **串口监控统一**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致；失败时先看首个 error/日志，不要反复盲目重试。
4. **CI 构建产物**：命令 `矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名`；适用/版本：GitHub Actions/本地脚本；说明：缓存工具链；失败阻断；产物归档可追溯。
5. **通用 GDB/调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver；执行前确认端口/目标/权限与环境变量。
6. **内存/栈使用分析**：`arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；版本边界：各工具链；备注：Flash/RAM 余量/栈高水位；大库裁剪；失败时先看首个 error/日志，不要反复盲目重试。
7. **USB 抓包**：命令 `Wireshark/USBPcap 或硬件 USB 分析仪`；适用/版本：软件/硬件工具；说明：USB 枚举/描述符/CDC 数据；D+/D- 物理层。
8. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；执行前确认端口/目标/权限与环境变量。
9. **擦除/恢复**：`esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；版本边界：各平台官方工具；备注：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；失败时先看首个 error/日志，不要反复盲目重试。
10. **通用反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；适用/版本：GNU Arm Embedded 13.x；说明：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址。
11. **调试接口对比** — 执行 `ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`（各平台文档）；操作要点：接线/电平/驱动/权限/目标供电；先共地再接信号；执行前确认端口/目标/权限与环境变量。
12. **版本固定/CI**：`# 记录 SDK/工具链/板卡配置；使用 lockfile/容器/固定 tag`；版本边界：各平台工具链；备注：避免环境漂移；CI 中实现 build+size+lint+烧录 smoke test；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 调试接口 | ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART | 各平台文档 | 共地/电平/驱动/权限；调试锁定风险 |
| nRF west 构建烧录 | west build -b nrf52840dk/nrf52840 app && west flash | nRF Connect SDK v3.0.x | board target 格式；nRF53 双核；APPROTECT recover |
| 串口监控统一 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | 3.3V/5V TTL 电平匹配；TX/RX 交叉 + 共地；波特率一致 |
| CI 构建产物 | 矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名 | GitHub Actions/本地脚本 | 缓存工具链；失败阻断；产物归档可追溯 |
| 通用 GDB/调试 | arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333' | GNU Arm Embedded 13.x + OpenOCD | Cortex-M 系列通用；RP2040/nRF/STM32 用 SWD；Linux 可 gdbserver |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 调试接口 | 各平台文档
ESP32 JTAG/USB-JTAG；STM32 SWD；RP2040 SWD；nRF SWD；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/UART
# nRF west 构建烧录 | nRF Connect SDK v3.0.x
west build -b nrf52840dk/nrf52840 app && west flash
# 串口监控统一 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# CI 构建产物 | GitHub Actions/本地脚本
矩阵构建（多 target/board）；自动 size 检查；产物校验和；固件签名
# 通用 GDB/调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex 'target extended-remote :3333'
```

## 使用与核验建议

用于跨平台错误码对照项目评审时，可按「调试接口」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：共地/电平/驱动/权限；调试锁定风险。
- 边界条件：board target 格式；nRF53 双核；APPROTECT recover。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「调试接口」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试接口」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-error-toolchain-004](./r01-cross-error-toolchain-004.md)

---

**上一篇**：[跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040](./r01-cross-error-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：功耗测量（ESP32 / STM32 / RP2040 /](./r01-cross-error-toolchain-003.md)
