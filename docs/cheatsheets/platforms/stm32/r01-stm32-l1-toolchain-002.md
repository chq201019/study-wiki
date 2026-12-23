---
title: "STM32L1 工具链命令速查表：OpenOCD 连接诊断（STM32L152RET6）"
description: "STM32L1 工具链命令速查表：OpenOCD 连接诊断；适用 STM32L152RET6 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32L1 工具链命令速查表：OpenOCD 连接诊断（STM32L152RET6）

> **适用型号/版本**：STM32L1（代表型号：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L152RET6（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **OpenOCD 连接诊断**：命令 `openocd -f interface/stlink.cfg -f target/stm32l1x.cfg -c "init; reset halt; flash probe 0; exit"`；适用/版本：OpenOCD 0.12+；说明：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
2. **pyocd 烧录** — 执行 `pyocd flash -t STM32L151CBTx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
3. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
4. **STM32CubeProgrammer DFU/UART**：命令 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
5. **CMake 配置构建** — 执行 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`（CMake 3.25+ / Ninja 1.11+）；操作要点：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；执行前确认端口/目标/权限与环境变量。
6. **OpenOCD 烧录**：`openocd -f interface/stlink.cfg -f target/stm32l1x.cfg -c "program build/app.elf verify reset exit"`；版本边界：OpenOCD 0.12+；备注：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB 调试**：命令 `arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；适用/版本：GNU Arm Embedded 13.x + OpenOCD；说明：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯。
8. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；执行前确认端口/目标/权限与环境变量。
9. **擦除整片**：`STM32_Programmer_CLI -c port=SWD -e all`；版本边界：STM32CubeProgrammer v2.18+；备注：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；失败时先看首个 error/日志，不要反复盲目重试。
10. **工具链版本**：命令 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`；适用/版本：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；说明：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
11. **读保护/选项字节** — 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`（STM32CubeProgrammer v2.18+）；操作要点：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；执行前确认端口/目标/权限与环境变量。
12. **USB DFU 烧录**：`dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；版本边界：dfu-util 0.11；备注：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32l1x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| pyocd 烧录 | pyocd flash -t STM32L151CBTx build/app.hex | pyOCD 0.36+ | CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |
| CMake 配置构建 | cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j | CMake 3.25+ / Ninja 1.11+ | CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx |
| OpenOCD 烧录 | openocd -f interface/stlink.cfg -f target/stm32l1x.cfg -c "program build/app.elf verify reset exit" | OpenOCD 0.12+ | ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0 |

## 命令 / 代码片段

```bash
# STM32L1 常用命令片段（按本表顺序执行）
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32l1x.cfg -c "init; reset halt; flash probe 0; exit"
# pyocd 烧录 | pyOCD 0.36+
pyocd flash -t STM32L151CBTx build/app.hex
# CubeIDE 无头构建 | STM32CubeIDE v1.19.x
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# STM32CubeProgrammer DFU/UART | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
# CMake 配置构建 | CMake 3.25+ / Ninja 1.11+
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32L1「OpenOCD 连接诊断」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32L152RET6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
- 边界条件：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「OpenOCD 连接诊断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「OpenOCD 连接诊断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation
- STM32L1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-l1-toolchain-001](./r01-stm32-l1-toolchain-001.md)

---

**上一篇**：[STM32L1 工具链命令速查表：probe-rs 烧录（STM32L151CBT6](./r01-stm32-l1-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 工具链命令速查表：pyocd 烧录（STM32L162ZET6](./r01-stm32-l1-toolchain-003.md)
