---
title: "STM32L4/L4+ 工具链命令速查表：读保护/选项字节（STM32L4R5ZIT6）"
description: "STM32L4/L4+ 工具链命令速查表：读保护/选项字节；适用 STM32L4R5ZIT6 与 STM32CubeL4 v1.18.1 / HAL v1.18.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L4R5ZIT6 / STM32CubeL4 v1.18.1 / HAL v1.18.x"
sources:
  - "ST RM0351 STM32L4x5/x6 Reference Manual Rev 9"
  - "ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation"
  - "STM32L4/L4+ 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32L4/L4+ 工具链命令速查表：读保护/选项字节（STM32L4R5ZIT6）

> **适用型号/版本**：STM32L4/L4+（代表型号：STM32L4R5ZIT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.1 / HAL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4R5ZIT6（STM32L4/L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz）
- 存储/SDK 版本：64 KB–2 MB Flash，16–640 KB SRAM；STM32CubeL4 v1.18.1 / HAL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **读保护/选项字节**：命令 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`；适用/版本：STM32CubeProgrammer v2.18+；说明：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作。
2. **USB DFU 烧录** — 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`（dfu-util 0.11）；操作要点：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；执行前确认端口/目标/权限与环境变量。
3. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
4. **STM32CubeProgrammer CLI**：命令 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
5. **OpenOCD 连接诊断** — 执行 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg -c "init; reset halt; flash probe 0; exit"`（OpenOCD 0.12+）；操作要点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；执行前确认端口/目标/权限与环境变量。
6. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
7. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
8. **擦除整片** — 执行 `STM32_Programmer_CLI -c port=SWD -e all`（STM32CubeProgrammer v2.18+）；操作要点：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；执行前确认端口/目标/权限与环境变量。
9. **Clangd/静态检查**：`bear -- make -j && clangd --check=build/compile_commands.json`；版本边界：clangd 18.x；备注：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；失败时先看首个 error/日志，不要反复盲目重试。
10. **CMake 配置构建**：命令 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`；适用/版本：CMake 3.25+ / Ninja 1.11+；说明：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx。
11. **GDB 调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；执行前确认端口/目标/权限与环境变量。
12. **STM32CubeMX 生成**：`STM32CubeMX -q project.ioc`；版本边界：STM32CubeMX v6.14.x；备注：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |
| USB DFU 烧录 | dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | dfu-util 0.11 | 需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节 |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32l4x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |

## 命令 / 代码片段

```bash
# STM32L4/L4+ 常用命令片段（按本表顺序执行）
# 读保护/选项字节 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA
# USB DFU 烧录 | dfu-util 0.11
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
# 复位/运行控制 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg -c "init; reset halt; flash probe 0; exit"
```

## 使用与核验建议

在 STM32L4R5ZIT6 上落实「读保护/选项字节」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作。
- 边界条件：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L4/L4+ 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「读保护/选项字节」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「读保护/选项字节」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation
- STM32L4/L4+ 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-l4-toolchain-006](./r01-stm32-l4-toolchain-006.md)

---

**上一篇**：[STM32L4/L4+ 工具链命令速查表：复位/运行控制（STM32L476RGT6](./r01-stm32-l4-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 工具链命令速查表：STM32CubeMX 生成（Nucleo-L476R](./r01-stm32-l4-toolchain-004.md)
