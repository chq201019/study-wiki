---
title: "STM32L0 工具链命令速查表：OpenOCD 烧录（STM32L031G6U6）"
description: "STM32L0 工具链命令速查表：OpenOCD 烧录；适用 STM32L031G6U6 与 STM32CubeL0 v1.13.0 / HAL v1.13.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L031G6U6 / STM32CubeL0 v1.13.0 / HAL v1.13.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6"
  - "ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions"
  - "ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation"
  - "STM32L0 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32L0 工具链命令速查表：OpenOCD 烧录（STM32L031G6U6）

> **适用型号/版本**：STM32L0（代表型号：STM32L031G6U6）｜ **SDK/工具链**：STM32CubeL0 v1.13.0 / HAL v1.13.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L031G6U6（STM32L0）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储/SDK 版本：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.13.0 / HAL v1.13.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
2. **生成 bin/hex** — 执行 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`（GNU Arm Embedded 13.x）；操作要点：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf；执行前确认端口/目标/权限与环境变量。
3. **st-info 探测**：`st-info --probe`；版本边界：stlink-tools 1.8.0；备注：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；失败时先看首个 error/日志，不要反复盲目重试。
4. **工具链版本**：命令 `arm-none-eabi-gcc --version && arm-none-eabi-size --version`；适用/版本：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；说明：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径。
5. **OpenOCD 连接诊断** — 执行 `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "init; reset halt; flash probe 0; exit"`（OpenOCD 0.12+）；操作要点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；执行前确认端口/目标/权限与环境变量。
6. **GDB 调试**：`arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；失败时先看首个 error/日志，不要反复盲目重试。
7. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
8. **CubeIDE 无头构建** — 执行 `stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`（STM32CubeIDE v1.19.x）；操作要点：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；执行前确认端口/目标/权限与环境变量。
9. **CMake 配置构建**：`cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j`；版本边界：CMake 3.25+ / Ninja 1.11+；备注：CubeMX 可生成 CMake 工程；检查链接脚本、启动文件与宏定义 STM32xxx；失败时先看首个 error/日志，不要反复盲目重试。
10. **STM32CubeMX 生成**：命令 `STM32CubeMX -q project.ioc`；适用/版本：STM32CubeMX v6.14.x；说明：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
11. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；执行前确认端口/目标/权限与环境变量。
12. **pyocd 烧录**：`pyocd flash -t STM32L053R8Tx build/app.hex`；版本边界：pyOCD 0.36+；备注：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| OpenOCD 烧录 | openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "program build/app.elf verify reset exit" | OpenOCD 0.12+ | ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0 |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| st-info 探测 | st-info --probe | stlink-tools 1.8.0 | 查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| GDB 调试 | arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt" | GNU Arm Embedded 13.x + OpenOCD | 先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯 |

## 命令 / 代码片段

```bash
# STM32L0 常用命令片段（按本表顺序执行）
# OpenOCD 烧录 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "program build/app.elf verify reset exit"
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
# st-info 探测 | stlink-tools 1.8.0
st-info --probe
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32l0x.cfg -c "init; reset halt; flash probe 0; exit"
```

## 使用与核验建议

用于 STM32L0 项目评审时，可按「OpenOCD 烧录」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32L031G6U6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
- 边界条件：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「OpenOCD 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「OpenOCD 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions
- ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation
- STM32L0 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-l0-toolchain-002](./r01-stm32-l0-toolchain-002.md)

---

**上一篇**：[STM32L0 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/](./r01-stm32-l0-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 工具链命令速查表：st-info 探测（STM32L053R8T6 ·](./r01-stm32-l0-toolchain-002.md)
