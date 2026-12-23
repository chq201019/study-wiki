---
title: "STM32L5 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32L562QEI6）"
description: "STM32L5 工具链命令速查表：STM32CubeProgrammer DFU/UART；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0432 STM32L552xx/562xx Reference Manual Rev 8"
  - "ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32L5 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32L5 工具链命令速查表：STM32CubeProgrammer DFU/UART（STM32L562QEI6）

> **适用型号/版本**：STM32L5（代表型号：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.0 / HAL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L562QEI6（STM32L5）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone）
- 存储/SDK 版本：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32CubeProgrammer DFU/UART**：命令 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
2. **USB DFU 烧录** — 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`（dfu-util 0.11）；操作要点：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；执行前确认端口/目标/权限与环境变量。
3. **工具链版本**：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；版本边界：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；备注：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
4. **擦除整片**：命令 `STM32_Programmer_CLI -c port=SWD -e all`；适用/版本：STM32CubeProgrammer v2.18+；说明：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除。
5. **CubeIDE 无头构建** — 执行 `stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`（STM32CubeIDE v1.19.x）；操作要点：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；执行前确认端口/目标/权限与环境变量。
6. **读保护/选项字节**：`STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`；版本边界：STM32CubeProgrammer v2.18+；备注：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；失败时先看首个 error/日志，不要反复盲目重试。
7. **复位/运行控制**：命令 `STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；适用/版本：STM32CubeProgrammer v2.18+；说明：调试后保持运行；检查 BOOT0 与复位电路。
8. **STM32CubeMX 生成** — 执行 `STM32CubeMX -q project.ioc`（STM32CubeMX v6.14.x）；操作要点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD 烧录**：`openocd -f interface/stlink.cfg -f target/stm32l5x.cfg -c "program build/app.elf verify reset exit"`；版本边界：OpenOCD 0.12+；备注：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；失败时先看首个 error/日志，不要反复盲目重试。
10. **OpenOCD 连接诊断**：命令 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg -c "init; reset halt; flash probe 0; exit"`；适用/版本：OpenOCD 0.12+；说明：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
11. **STM32CubeProgrammer CLI** — 执行 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；执行前确认端口/目标/权限与环境变量。
12. **probe-rs 烧录**：`probe-rs flash --chip STM32L552ZETx build/app.elf && probe-rs run --chip STM32L552ZETx build/app.elf`；版本边界：probe-rs 0.26+；备注：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |
| USB DFU 烧录 | dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | dfu-util 0.11 | 需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| 擦除整片 | STM32_Programmer_CLI -c port=SWD -e all | STM32CubeProgrammer v2.18+ | 会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |

## 命令 / 代码片段

```bash
# STM32L5 常用命令片段（按本表顺序执行）
# STM32CubeProgrammer DFU/UART | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
# USB DFU 烧录 | dfu-util 0.11
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# 擦除整片 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -e all
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
```

## 使用与核验建议

在 STM32L562QEI6 上落实「STM32CubeProgrammer DFU/UART」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
- 边界条件：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「STM32CubeProgrammer DFU/UART」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32CubeProgrammer DFU/UART」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions
- ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation
- STM32L5 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-l5-toolchain-003](./r01-stm32-l5-toolchain-003.md)

---

**上一篇**：[STM32L5 工具链命令速查表：GDB 调试（STM32L552ZET6）](./r01-stm32-l5-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 工具链命令速查表：读保护/选项字节（Nucleo-L552ZE-Q ·](./r01-stm32-l5-toolchain-003.md)
