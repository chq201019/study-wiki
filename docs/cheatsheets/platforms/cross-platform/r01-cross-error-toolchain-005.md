---
title: "跨平台错误码对照工具链命令速查表：反汇编/尺寸（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照工具链命令速查表：反汇编/尺寸；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照工具链命令速查表：反汇编/尺寸（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **反汇编/尺寸**：命令 `arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；适用/版本：GNU Arm Embedded 13.x；说明：各平台前缀不同；查 Flash/RAM/崩溃 PC。
2. **性能测量** — 执行 `GPIO 翻转+示波器；DWT CYCCNT（Cortex-M）；perf/ftrace（Linux）；msp430 EnergyTrace`（工具/仪器）；操作要点：避免优化掉测量代码；中断延迟/功耗实测；执行前确认端口/目标/权限与环境变量。
3. **Linux SBC 部署**：`scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'`；版本边界：OpenSSH 9.x；备注：架构/libc 匹配；权限/组；systemd 服务；串口 console 备用；失败时先看首个 error/日志，不要反复盲目重试。
4. **STM32 构建/烧录**：命令 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；适用/版本：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；说明：SWD/BOOT0/目标供电；RDP 解锁会擦除。
5. **静态检查/格式化** — 执行 `clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck`（按项目工具链）；操作要点：嵌入式编译数据库/交叉宏；不要忽略真实警告；执行前确认端口/目标/权限与环境变量。
6. **通用反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf | head -80`；版本边界：GNU Arm Embedded 13.x；备注：各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址；失败时先看首个 error/日志，不要反复盲目重试。
7. **8051 编译下载**：命令 `sdcc -mmcs51 main.c && stcgal -P stc8 -p /dev/ttyUSB0 main.hex`；适用/版本：SDCC 4.4.0 / stcgal 1.6；说明：冷启动握手；P3.0/P3.1；型号/选项。
8. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；执行前确认端口/目标/权限与环境变量。
9. **调试接口对比**：`ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`；版本边界：各平台文档；备注：接线/电平/驱动/权限/目标供电；先共地再接信号；失败时先看首个 error/日志，不要反复盲目重试。
10. **万用表检查**：命令 `通断/电压/电流/二极管档/电阻（断电）`；适用/版本：万用表；说明：带电测电阻危险；共地/短路检查；5V/3.3V 电源轨。
11. **RP2040/RP2350 UF2** — 执行 `cmake --build build && picotool load -f build/blink.uf2 && picotool reboot -f -u`（pico-sdk v2.1.x / picotool 2.x）；操作要点：BOOTSEL/UF2 family ID；RP2350 平台/架构；执行前确认端口/目标/权限与环境变量。
12. **Linux 部署**：`scp app user@host:/home/user/ && ssh user@host './app'`；版本边界：OpenSSH 9.x；备注：架构/libc；systemd；权限/组；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |
| 性能测量 | GPIO 翻转+示波器；DWT CYCCNT（Cortex-M）；perf/ftrace（Linux）；msp430 EnergyTrace | 工具/仪器 | 避免优化掉测量代码；中断延迟/功耗实测 |
| Linux SBC 部署 | scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app' | OpenSSH 9.x | 架构/libc 匹配；权限/组；systemd 服务；串口 console 备用 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |
| 静态检查/格式化 | clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck | 按项目工具链 | 嵌入式编译数据库/交叉宏；不要忽略真实警告 |
| 通用反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf \| head -80 | GNU Arm Embedded 13.x | 各平台交叉工具前缀不同；查看 Flash/RAM/符号/崩溃地址 |

## 命令 / 代码片段

```bash
# 跨平台错误码对照 常用命令片段（按本表顺序执行）
# 反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm
# 性能测量 | 工具/仪器
GPIO 翻转+示波器；DWT CYCCNT（Cortex-M）；perf/ftrace（Linux）；msp430 EnergyTrace
# Linux SBC 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host 'chmod +x app && ./app'
# STM32 构建/烧录 | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+
cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst
# 静态检查/格式化 | 按项目工具链
clang-tidy/clang-format/cppcheck / cargo clippy / python ruff / shellcheck
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台错误码对照的「反汇编/尺寸」往往牵涉时钟、复用与电平三处约束，ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：各平台前缀不同；查 Flash/RAM/崩溃 PC。
- 边界条件：避免优化掉测量代码；中断延迟/功耗实测。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「反汇编/尺寸」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「反汇编/尺寸」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-cross-error-toolchain-003](./r01-cross-error-toolchain-003.md)

---

**上一篇**：[跨平台错误码对照工具链命令速查表：固件格式/地址（ESP32 / STM32 / RP2040](./r01-cross-error-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照工具链命令速查表：烧录前检查（ESP32 / STM32 / RP2040 /](./r01-cross-error-toolchain-006.md)
