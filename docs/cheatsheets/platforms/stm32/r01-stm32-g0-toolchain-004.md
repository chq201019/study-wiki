---
title: "STM32G0 工具链命令速查表：Clangd/静态检查（Nucleo-G071RB）"
description: "STM32G0 工具链命令速查表：Clangd/静态检查；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "STM32G0 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32G0 工具链命令速查表：Clangd/静态检查（Nucleo-G071RB）

> **适用型号/版本**：STM32G0（代表型号：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G071RB（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Clangd/静态检查**：命令 `bear -- make -j && clangd --check=build/compile_commands.json`；适用/版本：clangd 18.x；说明：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
2. **CubeIDE 无头构建** — 执行 `stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`（STM32CubeIDE v1.19.x）；操作要点：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；失败时先看首个 error/日志，不要反复盲目重试。
4. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
5. **查看尺寸/段** — 执行 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`（GNU Arm Embedded 13.x）；操作要点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；执行前确认端口/目标/权限与环境变量。
6. **st-info 探测**：`st-info --probe`；版本边界：stlink-tools 1.8.0；备注：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；失败时先看首个 error/日志，不要反复盲目重试。
7. **擦除整片**：命令 `STM32_Programmer_CLI -c port=SWD -e all`；适用/版本：STM32CubeProgrammer v2.18+；说明：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除。
8. **OpenOCD 烧录** — 执行 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg -c "program build/app.elf verify reset exit"`（OpenOCD 0.12+）；操作要点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；执行前确认端口/目标/权限与环境变量。
9. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
10. **STM32CubeMX 生成**：命令 `STM32CubeMX -q project.ioc`；适用/版本：STM32CubeMX v6.14.x；说明：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
11. **CMake 配置构建** — 执行 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`（CMake 3.25+ / Ninja 1.11+）；操作要点：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；执行前确认端口/目标/权限与环境变量。
12. **probe-rs 烧录**：`probe-rs flash --chip STM32G071RBTx build/app.elf && probe-rs run --chip STM32G071RBTx build/app.elf`；版本边界：probe-rs 0.26+；备注：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Clangd/静态检查 | bear -- make -j && clangd --check=build/compile_commands.json | clangd 18.x | 生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| st-flash 烧录 | st-flash --reset write build/app.bin 0x08000000 | stlink-tools 1.8.0 | 需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证 |
| 查看尺寸/段 | arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf \| tail -20 | GNU Arm Embedded 13.x | 确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段 |
| st-info 探测 | st-info --probe | stlink-tools 1.8.0 | 查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序 |

## 命令 / 代码片段

```bash
# STM32G0 常用命令片段（按本表顺序执行）
# Clangd/静态检查 | clangd 18.x
bear -- make -j && clangd --check=build/compile_commands.json
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# st-flash 烧录 | stlink-tools 1.8.0
st-flash --reset write build/app.bin 0x08000000
# 查看尺寸/段 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20
```

## 使用与核验建议

在 Nucleo-G071RB 上落实「Clangd/静态检查」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
- 边界条件：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「Clangd/静态检查」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Clangd/静态检查」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-stm32-g0-toolchain-002](./r01-stm32-g0-toolchain-002.md)

---

**上一篇**：[STM32G0 工具链命令速查表：Clangd/静态检查（STM32G0B1RET6](./r01-stm32-g0-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 工具链命令速查表：st-flash 烧录（STM32G030F6P6](./r01-stm32-g0-toolchain-005.md)
