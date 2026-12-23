---
title: "STM32WB/WL 工具链命令速查表：STM32CubeProgrammer CLI（STM32WB5MMG）"
description: "STM32WB/WL 工具链命令速查表：STM32CubeProgrammer CLI；适用 STM32WB5MMG 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB5MMG / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：STM32CubeProgrammer CLI（STM32WB5MMG）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB5MMG）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB5MMG（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32CubeProgrammer CLI**：命令 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
2. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
3. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
4. **probe-rs 烧录**：命令 `probe-rs flash --chip STM32WB55CGUx build/app.elf && probe-rs run --chip STM32WB55CGUx build/app.elf`；适用/版本：probe-rs 0.26+；说明：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
5. **查看尺寸/段** — 执行 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`（GNU Arm Embedded 13.x）；操作要点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；执行前确认端口/目标/权限与环境变量。
6. **STM32CubeProgrammer DFU/UART**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **擦除整片**：命令 `STM32_Programmer_CLI -c port=SWD -e all`；适用/版本：STM32CubeProgrammer v2.18+；说明：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除。
8. **工具链版本** — 执行 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）；操作要点：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；执行前确认端口/目标/权限与环境变量。
9. **pyocd 烧录**：`pyocd flash -t STM32WB55CGUx build/app.hex`；版本边界：pyOCD 0.36+；备注：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；失败时先看首个 error/日志，不要反复盲目重试。
10. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
11. **CMake 配置构建** — 执行 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`（CMake 3.25+ / Ninja 1.11+）；操作要点：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；执行前确认端口/目标/权限与环境变量。
12. **USB DFU 烧录**：`dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；版本边界：dfu-util 0.11；备注：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| Clangd/静态检查 | bear -- make -j && clangd --check=build/compile_commands.json | clangd 18.x | 生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确 |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |
| probe-rs 烧录 | probe-rs flash --chip STM32WB55CGUx build/app.elf && probe-rs run --chip STM32WB55CGUx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |
| 查看尺寸/段 | arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf \| tail -20 | GNU Arm Embedded 13.x | 确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段 |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |

## 命令 / 代码片段

```bash
# STM32WB/WL 常用命令片段（按本表顺序执行）
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# Clangd/静态检查 | clangd 18.x
bear -- make -j && clangd --check=build/compile_commands.json
# 复位/运行控制 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run
# probe-rs 烧录 | probe-rs 0.26+
probe-rs flash --chip STM32WB55CGUx build/app.elf && probe-rs run --chip STM32WB55CGUx build/app.elf
# 查看尺寸/段 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20
```

## 使用与核验建议

在 STM32WB5MMG 上落实「STM32CubeProgrammer CLI」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
- 边界条件：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「STM32CubeProgrammer CLI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32CubeProgrammer CLI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- STM32WB/WL 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-wb-wl-toolchain-005](./r01-stm32-wb-wl-toolchain-005.md)

---

**上一篇**：[STM32WB/WL 工具链命令速查表：st-info 探测（STM32WB55CGU6 · R](./r01-stm32-wb-wl-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 工具链命令速查表：擦除整片（STM32WL55JCI6](./r01-stm32-wb-wl-toolchain-003.md)
