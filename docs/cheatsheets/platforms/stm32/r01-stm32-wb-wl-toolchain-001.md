---
title: "STM32WB/WL 工具链命令速查表：st-info 探测（STM32WB55CGU6）"
description: "STM32WB/WL 工具链命令速查表：st-info 探测；适用 STM32WB55CGU6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：st-info 探测（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **st-info 探测**：命令 `st-info --probe`；适用/版本：stlink-tools 1.8.0；说明：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序。
2. **工具链版本** — 执行 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）；操作要点：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；执行前确认端口/目标/权限与环境变量。
3. **STM32CubeMX 生成**：`STM32CubeMX -q project.ioc`；版本边界：STM32CubeMX v6.14.x；备注：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；失败时先看首个 error/日志，不要反复盲目重试。
4. **CMake 配置构建**：命令 `cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`；适用/版本：CMake 3.25+ / Ninja 1.11+；说明：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx。
5. **USB DFU 烧录** — 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`（dfu-util 0.11）；操作要点：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；执行前确认端口/目标/权限与环境变量。
6. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
7. **pyocd 烧录**：命令 `pyocd flash -t STM32WB55CGUx build/app.hex`；适用/版本：pyOCD 0.36+；说明：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
8. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
9. **STM32CubeProgrammer DFU/UART**：`STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
11. **OpenOCD 烧录** — 执行 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg -c "program build/app.elf verify reset exit"`（OpenOCD 0.12+）；操作要点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；执行前确认端口/目标/权限与环境变量。
12. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| st-info 探测 | st-info --probe | stlink-tools 1.8.0 | 查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| STM32CubeMX 生成 | STM32CubeMX -q project.ioc | STM32CubeMX v6.14.x | 脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证 |
| CMake 配置构建 | cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j | CMake 3.25+ / Ninja 1.11+ | CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx |
| USB DFU 烧录 | dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | dfu-util 0.11 | 需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节 |
| CubeIDE 无头构建 | stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug | STM32CubeIDE v1.19.x | CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex |

## 命令 / 代码片段

```bash
# STM32WB/WL 常用命令片段（按本表顺序执行）
# st-info 探测 | stlink-tools 1.8.0
st-info --probe
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeMX 生成 | STM32CubeMX v6.14.x
STM32CubeMX -q project.ioc
# CMake 配置构建 | CMake 3.25+ / Ninja 1.11+
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
# USB DFU 烧录 | dfu-util 0.11
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
```

## 使用与核验建议

把本表当作 STM32WB/WL 的「st-info 探测」检查单：硬件上先查 STM32WB55CGU6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序。
- 边界条件：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「st-info 探测」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「st-info 探测」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-stm32-wb-wl-toolchain-003](./r01-stm32-wb-wl-toolchain-003.md)

---

**上一篇**：[STM32WB/WL 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I](./r01-stm32-wb-wl-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 工具链命令速查表：STM32CubeProgrammer CLI（STM3](./r01-stm32-wb-wl-toolchain-002.md)
