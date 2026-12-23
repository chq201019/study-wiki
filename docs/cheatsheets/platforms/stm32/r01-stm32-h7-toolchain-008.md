---
title: "STM32H7 工具链命令速查表：STM32CubeMX 生成（Nucleo-H743ZI2）"
description: "STM32H7 工具链命令速查表：STM32CubeMX 生成；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32H7 工具链命令速查表：STM32CubeMX 生成（Nucleo-H743ZI2）

> **适用型号/版本**：STM32H7（代表型号：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32CubeMX 生成**：命令 `STM32CubeMX -q project.ioc`；适用/版本：STM32CubeMX v6.14.x；说明：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
2. **读保护/选项字节** — 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`（STM32CubeProgrammer v2.18+）；操作要点：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；执行前确认端口/目标/权限与环境变量。
3. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
4. **USB DFU 烧录**：命令 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；适用/版本：dfu-util 0.11；说明：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
5. **生成 bin/hex** — 执行 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`（GNU Arm Embedded 13.x）；操作要点：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf；执行前确认端口/目标/权限与环境变量。
6. **probe-rs 烧录**：`probe-rs flash --chip STM32H743ZITx build/app.elf && probe-rs run --chip STM32H743ZITx build/app.elf`；版本边界：probe-rs 0.26+；备注：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；失败时先看首个 error/日志，不要反复盲目重试。
7. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
8. **pyocd 烧录** — 执行 `pyocd flash -t STM32H743ZITx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD 连接诊断**：`openocd -f interface/stlink.cfg -f target/stm32h7x.cfg -c "init; reset halt; flash probe 0; exit"`；版本边界：OpenOCD 0.12+；备注：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；失败时先看首个 error/日志，不要反复盲目重试。
10. **Clangd/静态检查**：命令 `bear -- make -j && clangd --check=build/compile_commands.json`；适用/版本：clangd 18.x；说明：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
11. **查看尺寸/段** — 执行 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`（GNU Arm Embedded 13.x）；操作要点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；执行前确认端口/目标/权限与环境变量。
12. **STM32CubeProgrammer DFU/UART**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| USB DFU 烧录 | dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | dfu-util 0.11 | 需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节 |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| probe-rs 烧录 | probe-rs flash --chip STM32H743ZITx build/app.elf && probe-rs run --chip STM32H743ZITx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |

## 命令 / 代码片段

```bash
# STM32H7 常用命令片段（按本表顺序执行）
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
# 读保护/选项字节 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# USB DFU 烧录 | dfu-util 0.11
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32H7「STM32CubeMX 生成」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Nucleo-H743ZI2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
- 边界条件：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「STM32CubeMX 生成」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32CubeMX 生成」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-stm32-h7-toolchain-005](./r01-stm32-h7-toolchain-005.md)

---

**上一篇**：[STM32H7 工具链命令速查表：串口监控（STM32H723ZGT6）](./r01-stm32-h7-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 模块接线速查表：继电器模块（STM32H743ZIT6）](./r01-stm32-h7-wiring-001.md)
