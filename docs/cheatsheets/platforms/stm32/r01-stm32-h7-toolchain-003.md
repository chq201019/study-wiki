---
title: "STM32H7 工具链命令速查表：查看尺寸/段（STM32H723ZGT6）"
description: "STM32H7 工具链命令速查表：查看尺寸/段；适用 STM32H723ZGT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32H7 工具链命令速查表：查看尺寸/段（STM32H723ZGT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H723ZGT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看尺寸/段**：命令 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`；适用/版本：GNU Arm Embedded 13.x；说明：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段。
2. **CMake 配置构建** — 执行 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`（CMake 3.25+ / Ninja 1.11+）；操作要点：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；执行前确认端口/目标/权限与环境变量。
3. **复位/运行控制**：`STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；版本边界：STM32CubeProgrammer v2.18+；备注：调试后保持运行；检查 BOOT0 与复位电路；失败时先看首个 error/日志，不要反复盲目重试。
4. **生成 bin/hex**：命令 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`；适用/版本：GNU Arm Embedded 13.x；说明：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
5. **STM32CubeMX 生成** — 执行 `STM32CubeMX -q project.ioc`（STM32CubeMX v6.14.x）；操作要点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；执行前确认端口/目标/权限与环境变量。
6. **pyocd 烧录**：`pyocd flash -t STM32H743ZITx build/app.hex`；版本边界：pyOCD 0.36+；备注：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；失败时先看首个 error/日志，不要反复盲目重试。
7. **Clangd/静态检查**：命令 `bear -- make -j && clangd --check=build/compile_commands.json`；适用/版本：clangd 18.x；说明：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
8. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；执行前确认端口/目标/权限与环境变量。
9. **STM32CubeProgrammer DFU/UART**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；失败时先看首个 error/日志，不要反复盲目重试。
10. **工具链版本**：命令 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`；适用/版本：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；说明：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
11. **GDB 调试** — 执行 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`（GNU Arm Embedded 13.x + OpenOCD）；操作要点：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 烧录**：`openocd -f interface/stlink.cfg -f target/stm32h7x.cfg -c "program build/app.elf verify reset exit"`；版本边界：OpenOCD 0.12+；备注：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看尺寸/段 | arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf \| tail -20 | GNU Arm Embedded 13.x | 确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段 |
| CMake 配置构建 | cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j | CMake 3.25+ / Ninja 1.11+ | CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| pyocd 烧录 | pyocd flash -t STM32H743ZITx build/app.hex | pyOCD 0.36+ | CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项 |

## 命令 / 代码片段

```bash
# STM32H7 常用命令片段（按本表顺序执行）
# 查看尺寸/段 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20
# CMake 配置构建 | CMake 3.25+ / Ninja 1.11+
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
# 复位/运行控制 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
```

## 使用与核验建议

把本表当作 STM32H7 的「查看尺寸/段」检查单：硬件上先查 STM32H723ZGT6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段。
- 边界条件：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「查看尺寸/段」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看尺寸/段」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- STM32H7 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-h7-toolchain-002](./r01-stm32-h7-toolchain-002.md)

---

**上一篇**：[STM32H7 工具链命令速查表：USB DFU 烧录（STM32H750VBT6 ·](./r01-stm32-h7-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo](./r01-stm32-h7-toolchain-004.md)
