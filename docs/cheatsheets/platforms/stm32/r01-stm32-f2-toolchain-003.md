---
title: "STM32F2 工具链命令速查表：查看尺寸/段（STM32F217ZGT6）"
description: "STM32F2 工具链命令速查表：查看尺寸/段；适用 STM32F217ZGT6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F217ZGT6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "STM32F2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F2 工具链命令速查表：查看尺寸/段（STM32F217ZGT6）

> **适用型号/版本**：STM32F2（代表型号：STM32F217ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F217ZGT6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看尺寸/段**：命令 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`；适用/版本：GNU Arm Embedded 13.x；说明：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段。
2. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
3. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。
4. **STM32CubeMX 生成**：命令 `STM32CubeMX -q project.ioc`；适用/版本：STM32CubeMX v6.14.x；说明：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
5. **工具链版本** — 执行 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）；操作要点：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；执行前确认端口/目标/权限与环境变量。
6. **擦除整片**：`STM32_Programmer_CLI -c port=SWD -e all`；版本边界：STM32CubeProgrammer v2.18+；备注：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **OpenOCD 连接诊断**：命令 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg -c "init; reset halt; flash probe 0; exit"`；适用/版本：OpenOCD 0.12+；说明：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
8. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；执行前确认端口/目标/权限与环境变量。
9. **st-info 探测**：`st-info --probe`；版本边界：stlink-tools 1.8.0；备注：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；失败时先看首个 error/日志，不要反复盲目重试。
10. **STM32CubeProgrammer DFU/UART**：命令 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
11. **CubeIDE 无头构建** — 执行 `stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`（STM32CubeIDE v1.19.x）；操作要点：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 烧录**：`openocd -f interface/stlink.cfg -f target/stm32f2x.cfg -c "program build/app.elf verify reset exit"`；版本边界：OpenOCD 0.12+；备注：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看尺寸/段 | arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf \| tail -20 | GNU Arm Embedded 13.x | 确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段 |
| Clangd/静态检查 | bear -- make -j && clangd --check=build/compile_commands.json | clangd 18.x | 生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| 擦除整片 | STM32_Programmer_CLI -c port=SWD -e all | STM32CubeProgrammer v2.18+ | 会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除 |

## 命令 / 代码片段

```bash
# STM32F2 常用命令片段（按本表顺序执行）
# 查看尺寸/段 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20
# Clangd/静态检查 | clangd 18.x
bear -- make -j && clangd --check=build/compile_commands.json
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
```

## 使用与核验建议

在 STM32F217ZGT6 上落实「查看尺寸/段」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段。
- 边界条件：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「查看尺寸/段」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看尺寸/段」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation
- STM32F2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f2-toolchain-004](./r01-stm32-f2-toolchain-004.md)

---

**上一篇**：[STM32F2 工具链命令速查表：CMake 配置构建（STM32F207ZGT6 ·](./r01-stm32-f2-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 工具链命令速查表：OpenOCD 烧录（STM32F205RGT6 ·](./r01-stm32-f2-toolchain-004.md)
