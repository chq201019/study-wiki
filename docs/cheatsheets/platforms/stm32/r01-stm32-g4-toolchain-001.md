---
title: "STM32G4 工具链命令速查表：串口监控（STM32G431CBU6）"
description: "STM32G4 工具链命令速查表：串口监控；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32G4 工具链命令速查表：串口监控（STM32G431CBU6）

> **适用型号/版本**：STM32G4（代表型号：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G431CBU6（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
2. **STM32CubeProgrammer CLI** — 执行 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；执行前确认端口/目标/权限与环境变量。
3. **GDB 调试**：`arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；失败时先看首个 error/日志，不要反复盲目重试。
4. **OpenOCD 连接诊断**：命令 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "init; reset halt; flash probe 0; exit"`；适用/版本：OpenOCD 0.12+；说明：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
5. **probe-rs 烧录** — 执行 `probe-rs flash --chip STM32G474RETx build/app.elf && probe-rs run --chip STM32G474RETx build/app.elf`（probe-rs 0.26+）；操作要点：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；执行前确认端口/目标/权限与环境变量。
6. **擦除整片**：`STM32_Programmer_CLI -c port=SWD -e all`；版本边界：STM32CubeProgrammer v2.18+；备注：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **USB DFU 烧录**：命令 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；适用/版本：dfu-util 0.11；说明：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
8. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
9. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
10. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
11. **STM32CubeProgrammer DFU/UART** — 执行 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；执行前确认端口/目标/权限与环境变量。
12. **CMake 配置构建**：`cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`；版本边界：CMake 3.25+ / Ninja 1.11+；备注：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| GDB 调试 | arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt" | GNU Arm Embedded 13.x + OpenOCD | 先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| probe-rs 烧录 | probe-rs flash --chip STM32G474RETx build/app.elf && probe-rs run --chip STM32G474RETx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |
| 擦除整片 | STM32_Programmer_CLI -c port=SWD -e all | STM32CubeProgrammer v2.18+ | 会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除 |

## 命令 / 代码片段

```bash
# STM32G4 常用命令片段（按本表顺序执行）
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# GDB 调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "init; reset halt; flash probe 0; exit"
# probe-rs 烧录 | probe-rs 0.26+
probe-rs flash --chip STM32G474RETx build/app.elf && probe-rs run --chip STM32G474RETx build/app.elf
```

## 使用与核验建议

本页聚焦 STM32G4 的「串口监控」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32G431CBU6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
- 边界条件：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「串口监控」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口监控」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- STM32G4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-g4-toolchain-005](./r01-stm32-g4-toolchain-005.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nuc](./r01-stm32-g4-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 工具链命令速查表：CubeIDE 无头构建（STM32G474RET6 · R0](./r01-stm32-g4-toolchain-002.md)
