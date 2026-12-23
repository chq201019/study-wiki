---
title: "STM32G0 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32G071RB）"
description: "STM32G0 工具链命令速查表：STM32CubeProgrammer DFU/UART；适用 STM32G071RB 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G071RB / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "STM32G0 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32G0 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32G071RB）

> **适用型号/版本**：STM32G0（代表型号：STM32G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G071RB（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32CubeProgrammer DFU/UART**：命令 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
2. **复位/运行控制** — 执行 `STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`（STM32CubeProgrammer v2.18+）；操作要点：调试后保持运行；检查 BOOT0 与复位电路；执行前确认端口/目标/权限与环境变量。
3. **OpenOCD 连接诊断**：`openocd -f interface/stlink.cfg -f target/stm32g0x.cfg -c "init; reset halt; flash probe 0; exit"`；版本边界：OpenOCD 0.12+；备注：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；失败时先看首个 error/日志，不要反复盲目重试。
4. **工具链版本**：命令 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`；适用/版本：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；说明：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
5. **pyocd 烧录** — 执行 `pyocd flash -t STM32G071RBTx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
6. **STM32CubeMX 生成**：`STM32CubeMX -q project.ioc`；版本边界：STM32CubeMX v6.14.x；备注：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；失败时先看首个 error/日志，不要反复盲目重试。
7. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
8. **probe-rs 烧录** — 执行 `probe-rs flash --chip STM32G071RBTx build/app.elf && probe-rs run --chip STM32G071RBTx build/app.elf`（probe-rs 0.26+）；操作要点：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；执行前确认端口/目标/权限与环境变量。
9. **USB DFU 烧录**：`dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；版本边界：dfu-util 0.11；备注：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
11. **GDB 调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 烧录**：`openocd -f interface/stlink.cfg -f target/stm32g0x.cfg -c "program build/app.elf verify reset exit"`；版本边界：OpenOCD 0.12+；备注：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32g0x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| pyocd 烧录 | pyocd flash -t STM32G071RBTx build/app.hex | pyOCD 0.36+ | CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项 |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |

## 命令 / 代码片段

```bash
# STM32G0 常用命令片段（按本表顺序执行）
# STM32CubeProgrammer DFU/UART | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
# 复位/运行控制 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg -c "init; reset halt; flash probe 0; exit"
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# pyocd 烧录 | pyOCD 0.36+
pyocd flash -t STM32G071RBTx build/app.hex
```

## 使用与核验建议

本表用于 STM32G0 的「STM32CubeProgrammer DFU/UART」核对：先确认供电/共地与 STM32G071RB 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
- 边界条件：调试后保持运行；检查 BOOT0 与复位电路。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「STM32CubeProgrammer DFU/UART」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32CubeProgrammer DFU/UART」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions
- ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation
- STM32G0 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-g0-toolchain-004](./r01-stm32-g0-toolchain-004.md)

---

**上一篇**：[STM32G0 工具链命令速查表：st-flash 烧录（STM32G030F6P6](./r01-stm32-g0-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 工具链命令速查表：Clangd/静态检查（STM32G0B1RET6](./r01-stm32-g0-toolchain-003.md)
