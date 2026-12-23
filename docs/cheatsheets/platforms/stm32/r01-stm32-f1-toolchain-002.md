---
title: "STM32F1 工具链命令速查表：GDB 调试（STM32F103RCT6）"
description: "STM32F1 工具链命令速查表：GDB 调试；适用 STM32F103RCT6 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103RCT6 / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F1 工具链命令速查表：GDB 调试（STM32F103RCT6）

> **适用型号/版本**：STM32F1（代表型号：STM32F103RCT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103RCT6（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GDB 调试**：命令 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯。
2. **STM32CubeProgrammer CLI** — 执行 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；执行前确认端口/目标/权限与环境变量。
3. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
4. **BluePill 串口烧录**：命令 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：需 BOOT0=1 进 ROM bootloader；USART1 PA9/PA10；烧录后 BOOT0=0 复位。
5. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；执行前确认端口/目标/权限与环境变量。
6. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
7. **pyocd 烧录**：命令 `pyocd flash -t STM32F103C8Tx build/app.hex`；适用/版本：pyOCD 0.36+；说明：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
8. **OpenOCD 连接诊断** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; reset halt; flash probe 0; exit"`（OpenOCD 0.12+）；操作要点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；执行前确认端口/目标/权限与环境变量。
9. **STM32CubeProgrammer DFU/UART**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；失败时先看首个 error/日志，不要反复盲目重试。
10. **USB DFU 烧录**：命令 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；适用/版本：dfu-util 0.11；说明：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
11. **擦除整片** — 执行 `STM32_Programmer_CLI -c port=SWD -e all`（STM32CubeProgrammer v2.18+）；操作要点：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；执行前确认端口/目标/权限与环境变量。
12. **st-info 探测**：`st-info --probe`；版本边界：stlink-tools 1.8.0；备注：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| GDB 调试 | arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt" | GNU Arm Embedded 13.x + OpenOCD | 先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| BluePill 串口烧录 | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 需 BOOT0=1 进 ROM bootloader；USART1 PA9/PA10；烧录后 BOOT0=0 复位 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |

## 命令 / 代码片段

```bash
# STM32F1 常用命令片段（按本表顺序执行）
# GDB 调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# BluePill 串口烧录 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
```

## 使用与核验建议

本表用于 STM32F1 的「GDB 调试」核对：先确认供电/共地与 STM32F103RCT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯。
- 边界条件：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「GDB 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GDB 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions
- ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation
- STM32F1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f1-toolchain-005](./r01-stm32-f1-toolchain-005.md)

---

**上一篇**：[STM32F1 工具链命令速查表：OpenOCD 烧录（STM32F103C8T6 (BlueP](./r01-stm32-f1-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 工具链命令速查表：st-flash 烧录（STM32F103ZET6](./r01-stm32-f1-toolchain-003.md)
