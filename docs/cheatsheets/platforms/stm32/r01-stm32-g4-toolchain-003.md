---
title: "STM32G4 工具链命令速查表：pyocd 烧录（STM32G491RE）"
description: "STM32G4 工具链命令速查表：pyocd 烧录；适用 STM32G491RE 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G491RE / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32G4 工具链命令速查表：pyocd 烧录（STM32G491RE）

> **适用型号/版本**：STM32G4（代表型号：STM32G491RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G491RE（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **pyocd 烧录**：命令 `pyocd flash -t STM32G474RETx build/app.hex`；适用/版本：pyOCD 0.36+；说明：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
2. **Clangd/静态检查** — 执行 `bear -- make -j && clangd --check=build/compile_commands.json`（clangd 18.x）；操作要点：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；失败时先看首个 error/日志，不要反复盲目重试。
4. **STM32CubeProgrammer CLI**：命令 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
5. **生成 bin/hex** — 执行 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`（GNU Arm Embedded 13.x）；操作要点：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf；执行前确认端口/目标/权限与环境变量。
6. **probe-rs 烧录**：`probe-rs flash --chip STM32G474RETx build/app.elf && probe-rs run --chip STM32G474RETx build/app.elf`；版本边界：probe-rs 0.26+；备注：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；失败时先看首个 error/日志，不要反复盲目重试。
7. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
8. **复位/运行控制** — 执行 `STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`（STM32CubeProgrammer v2.18+）；操作要点：调试后保持运行；检查 BOOT0 与复位电路；执行前确认端口/目标/权限与环境变量。
9. **USB DFU 烧录**：`dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；版本边界：dfu-util 0.11；备注：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节；失败时先看首个 error/日志，不要反复盲目重试。
10. **STM32CubeMX 生成**：命令 `STM32CubeMX -q project.ioc`；适用/版本：STM32CubeMX v6.14.x；说明：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证。
11. **擦除整片** — 执行 `STM32_Programmer_CLI -c port=SWD -e all`（STM32CubeProgrammer v2.18+）；操作要点：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；执行前确认端口/目标/权限与环境变量。
12. **st-info 探测**：`st-info --probe`；版本边界：stlink-tools 1.8.0；备注：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| pyocd 烧录 | pyocd flash -t STM32G474RETx build/app.hex | pyOCD 0.36+ | CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项 |
| Clangd/静态检查 | bear -- make -j && clangd --check=build/compile_commands.json | clangd 18.x | 生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| probe-rs 烧录 | probe-rs flash --chip STM32G474RETx build/app.elf && probe-rs run --chip STM32G474RETx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |

## 命令 / 代码片段

```bash
# STM32G4 常用命令片段（按本表顺序执行）
# pyocd 烧录 | pyOCD 0.36+
pyocd flash -t STM32G474RETx build/app.hex
# Clangd/静态检查 | clangd 18.x
bear -- make -j && clangd --check=build/compile_commands.json
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
```

## 使用与核验建议

排查 STM32G4 的「pyocd 烧录」问题时，先对照本表确认 STM32G491RE 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
- 边界条件：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「pyocd 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「pyocd 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- STM32G4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-g4-toolchain-002](./r01-stm32-g4-toolchain-002.md)

---

**上一篇**：[STM32G4 工具链命令速查表：CubeIDE 无头构建（STM32G474RET6 · R0](./r01-stm32-g4-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 工具链命令速查表：Clangd/静态检查（Nucleo-G474RE](./r01-stm32-g4-toolchain-004.md)
