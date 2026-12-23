---
title: "STM32F3 工具链命令速查表：st-info 探测（Nucleo-F303RE）"
description: "STM32F3 工具链命令速查表：st-info 探测；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F3 工具链命令速查表：st-info 探测（Nucleo-F303RE）

> **适用型号/版本**：STM32F3（代表型号：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F303RE（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **st-info 探测**：命令 `st-info --probe`；适用/版本：stlink-tools 1.8.0；说明：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序。
2. **GDB 调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；执行前确认端口/目标/权限与环境变量。
3. **STM32CubeMX 生成**：`STM32CubeMX -q project.ioc`；版本边界：STM32CubeMX v6.14.x；备注：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；失败时先看首个 error/日志，不要反复盲目重试。
4. **读保护/选项字节**：命令 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`；适用/版本：STM32CubeProgrammer v2.18+；说明：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作。
5. **OpenOCD 烧录** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg -c "program build/app.elf verify reset exit"`（OpenOCD 0.12+）；操作要点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；执行前确认端口/目标/权限与环境变量。
6. **OpenOCD 连接诊断**：`openocd -f interface/stlink.cfg -f target/stm32f3x.cfg -c "init; reset halt; flash probe 0; exit"`；版本边界：OpenOCD 0.12+；备注：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；失败时先看首个 error/日志，不要反复盲目重试。
7. **probe-rs 烧录**：命令 `probe-rs flash --chip STM32F303CCTx build/app.elf && probe-rs run --chip STM32F303CCTx build/app.elf`；适用/版本：probe-rs 0.26+；说明：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
8. **CMake 配置构建** — 执行 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`（CMake 3.25+ / Ninja 1.11+）；操作要点：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；执行前确认端口/目标/权限与环境变量。
9. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
10. **工具链版本**：命令 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`；适用/版本：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；说明：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
11. **pyocd 烧录** — 执行 `pyocd flash -t STM32F303CCTx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
12. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| st-info 探测 | st-info --probe | stlink-tools 1.8.0 | 查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序 |
| GDB 调试 | arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt" | GNU Arm Embedded 13.x + OpenOCD | 先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯 |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |
| OpenOCD 烧录 | openocd -f interface/stlink.cfg -f target/stm32f3x.cfg -c "program build/app.elf verify reset exit" | OpenOCD 0.12+ | ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32f3x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |

## 命令 / 代码片段

```bash
# STM32F3 常用命令片段（按本表顺序执行）
# st-info 探测 | stlink-tools 1.8.0
st-info --probe
# GDB 调试 | GNU Arm Embedded 13.x + OpenOCD
arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
# 读保护/选项字节 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA
# OpenOCD 烧录 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg -c "program build/app.elf verify reset exit"
```

## 使用与核验建议

用于 STM32F3 项目评审时，可按「st-info 探测」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Nucleo-F303RE 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序。
- 边界条件：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「st-info 探测」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「st-info 探测」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f3-toolchain-003](./r01-stm32-f3-toolchain-003.md)

---

**上一篇**：[STM32F3 工具链命令速查表：STM32CubeProgrammer CLI（STM32F3](./r01-stm32-f3-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 工具链命令速查表：CMake 配置构建（STM32F303CCT6 ·](./r01-stm32-f3-toolchain-005.md)
