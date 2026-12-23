---
title: "STM32 跨系列工具链命令速查表：probe-rs 烧录（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列工具链命令速查表：probe-rs 烧录；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32 跨系列工具链命令速查表：probe-rs 烧录（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **probe-rs 烧录**：命令 `probe-rs flash --chip STM32F407VGTx build/app.elf && probe-rs run --chip STM32F407VGTx build/app.elf`；适用/版本：probe-rs 0.26+；说明：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
2. **工具链版本** — 执行 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）；操作要点：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；执行前确认端口/目标/权限与环境变量。
3. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
5. **STM32CubeMX 生成** — 执行 `STM32CubeMX -q project.ioc`（STM32CubeMX v6.14.x）；操作要点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；执行前确认端口/目标/权限与环境变量。
6. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
7. **st-info 探测**：命令 `st-info --probe`；适用/版本：stlink-tools 1.8.0；说明：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序。
8. **pyocd 烧录** — 执行 `pyocd flash -t STM32F407VGTx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD 连接诊断**：`openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c "init; reset halt; flash probe 0; exit"`；版本边界：OpenOCD 0.12+；备注：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；失败时先看首个 error/日志，不要反复盲目重试。
10. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
11. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
12. **查看尺寸/段**：`arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`；版本边界：GNU Arm Embedded 13.x；备注：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| probe-rs 烧录 | probe-rs flash --chip STM32F407VGTx build/app.elf && probe-rs run --chip STM32F407VGTx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |

## 命令 / 代码片段

```bash
# STM32 跨系列 常用命令片段（按本表顺序执行）
# probe-rs 烧录 | probe-rs 0.26+
probe-rs flash --chip STM32F407VGTx build/app.elf && probe-rs run --chip STM32F407VGTx build/app.elf
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
```

## 使用与核验建议

在 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 上落实「probe-rs 烧录」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
- 边界条件：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「probe-rs 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「probe-rs 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-cross-toolchain-004](./r01-stm32-cross-toolchain-004.md)

---

**上一篇**：[STM32 跨系列移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM](./r01-stm32-cross-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列工具链命令速查表：OpenOCD 烧录（STM32 F0/F1/F2/F3/](./r01-stm32-cross-toolchain-002.md)
