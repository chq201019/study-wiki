---
title: "STM32F1 工具链命令速查表：probe-rs 烧录（STM32F103C8T6 (BluePill)）"
description: "STM32F1 工具链命令速查表：probe-rs 烧录；适用 STM32F103C8T6 (BluePill) 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 (BluePill) / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F1 工具链命令速查表：probe-rs 烧录（STM32F103C8T6 (BluePill)）

> **适用型号/版本**：STM32F1（代表型号：STM32F103C8T6 (BluePill)）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6 (BluePill)（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **probe-rs 烧录**：命令 `probe-rs flash --chip STM32F103C8Tx build/app.elf && probe-rs run --chip STM32F103C8Tx build/app.elf`；适用/版本：probe-rs 0.26+；说明：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
2. **OpenOCD 目标配置** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; targets; flash info 0; exit"`（OpenOCD 0.12+）；操作要点：F1 目标配置 stm32f1x；BOOT0/复位；读保护/Flash 大小；执行前确认端口/目标/权限与环境变量。
3. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
4. **生成 bin/hex**：命令 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`；适用/版本：GNU Arm Embedded 13.x；说明：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
5. **STM32CubeMX 生成** — 执行 `STM32CubeMX -q project.ioc`（STM32CubeMX v6.14.x）；操作要点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；执行前确认端口/目标/权限与环境变量。
6. **ST-LINK 固件/信息**：`STM32_Programmer_CLI -c port=SWD -list`；版本边界：STM32CubeProgrammer v2.18+；备注：查看 ST-LINK 固件/目标/电压；升级固件；连接失败查线序/供电；失败时先看首个 error/日志，不要反复盲目重试。
7. **STM32CubeProgrammer CLI**：命令 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
8. **OpenOCD 连接诊断** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; reset halt; flash probe 0; exit"`（OpenOCD 0.12+）；操作要点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；执行前确认端口/目标/权限与环境变量。
9. **读保护/选项字节**：`STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`；版本边界：STM32CubeProgrammer v2.18+；备注：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；失败时先看首个 error/日志，不要反复盲目重试。
10. **GDB 调试**：命令 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯。
11. **st-flash 烧录** — 执行 `st-flash --reset write build/app.bin 0x08000000`（stlink-tools 1.8.0）；操作要点：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证；执行前确认端口/目标/权限与环境变量。
12. **BluePill 串口烧录**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：需 BOOT0=1 进 ROM bootloader；USART1 PA9/PA10；烧录后 BOOT0=0 复位；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| probe-rs 烧录 | probe-rs flash --chip STM32F103C8Tx build/app.elf && probe-rs run --chip STM32F103C8Tx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |
| OpenOCD 目标配置 | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; targets; flash info 0; exit" | OpenOCD 0.12+ | F1 目标配置 stm32f1x；BOOT0/复位；读保护/Flash 大小 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| ST-LINK 固件/信息 | STM32_Programmer_CLI -c port=SWD -list | STM32CubeProgrammer v2.18+ | 查看 ST-LINK 固件/目标/电压；升级固件；连接失败查线序/供电 |

## 命令 / 代码片段

```bash
# STM32F1 常用命令片段（按本表顺序执行）
# probe-rs 烧录 | probe-rs 0.26+
probe-rs flash --chip STM32F103C8Tx build/app.elf && probe-rs run --chip STM32F103C8Tx build/app.elf
# OpenOCD 目标配置 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; targets; flash info 0; exit"
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
```

## 使用与核验建议

本页聚焦 STM32F1 的「probe-rs 烧录」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32F103C8T6 (BluePill) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度。
- 边界条件：F1 目标配置 stm32f1x；BOOT0/复位；读保护/Flash 大小。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「probe-rs 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「probe-rs 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions
- ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation
- STM32F1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f1-toolchain-004](./r01-stm32-f1-toolchain-004.md)

---

**上一篇**：[STM32F1 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo](./r01-stm32-f1-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 工具链命令速查表：生成 bin/hex（STM32F103RCT6 ·](./r01-stm32-f1-toolchain-006.md)
