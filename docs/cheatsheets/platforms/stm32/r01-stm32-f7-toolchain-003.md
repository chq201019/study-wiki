---
title: "STM32F7 工具链命令速查表：复位/运行控制（STM32F722RET6）"
description: "STM32F7 工具链命令速查表：复位/运行控制；适用 STM32F722RET6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F7 工具链命令速查表：复位/运行控制（STM32F722RET6）

> **适用型号/版本**：STM32F7（代表型号：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F722RET6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位/运行控制**：命令 `STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；适用/版本：STM32CubeProgrammer v2.18+；说明：调试后保持运行；检查 BOOT0 与复位电路。
2. **OpenOCD 连接诊断** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg -c "init; reset halt; flash probe 0; exit"`（OpenOCD 0.12+）；操作要点：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式；执行前确认端口/目标/权限与环境变量。
3. **工具链版本**：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；版本边界：GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x；备注：确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
5. **读保护/选项字节** — 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`（STM32CubeProgrammer v2.18+）；操作要点：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；执行前确认端口/目标/权限与环境变量。
6. **GDB 调试**：`arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；失败时先看首个 error/日志，不要反复盲目重试。
7. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
8. **STM32CubeProgrammer DFU/UART** — 执行 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；执行前确认端口/目标/权限与环境变量。
9. **pyocd 烧录**：`pyocd flash -t STM32F767ZITx build/app.hex`；版本边界：pyOCD 0.36+；备注：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；失败时先看首个 error/日志，不要反复盲目重试。
10. **Clangd/静态检查**：命令 `bear -- make -j && clangd --check=build/compile_commands.json`；适用/版本：clangd 18.x；说明：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确。
11. **st-info 探测** — 执行 `st-info --probe`（stlink-tools 1.8.0）；操作要点：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；执行前确认端口/目标/权限与环境变量。
12. **生成 bin/hex**：`arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`；版本边界：GNU Arm Embedded 13.x；备注：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 复位/运行控制 | STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run | STM32CubeProgrammer v2.18+ | 调试后保持运行；检查 BOOT0 与复位电路 |
| OpenOCD 连接诊断 | openocd -f interface/stlink.cfg -f target/stm32f7x.cfg -c "init; reset halt; flash probe 0; exit" | OpenOCD 0.12+ | 连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式 |
| 工具链版本 | arm-none-eabi-gcc --version && arm-none-eabi-size --version | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x | 确认 32-bit bare-metal 工具链在 PATH；CubeIDE 自带工具链路径 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |
| GDB 调试 | arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt" | GNU Arm Embedded 13.x + OpenOCD | 先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯 |

## 命令 / 代码片段

```bash
# STM32F7 常用命令片段（按本表顺序执行）
# 复位/运行控制 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run
# OpenOCD 连接诊断 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg -c "init; reset halt; flash probe 0; exit"
# 工具链版本 | GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# 读保护/选项字节 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32F7 的「复位/运行控制」往往牵涉时钟、复用与电平三处约束，STM32F722RET6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：调试后保持运行；检查 BOOT0 与复位电路。
- 边界条件：连接失败：驱动/权限/目标供电/SWD 线序/复位/低功耗模式。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「复位/运行控制」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「复位/运行控制」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions
- ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation
- STM32F7 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f7-toolchain-006](./r01-stm32-f7-toolchain-006.md)

---

**上一篇**：[STM32F7 工具链命令速查表：Clangd/静态检查（STM32F767ZIT6](./r01-stm32-f7-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 工具链命令速查表：STM32CubeProgrammer CLI（Nucleo](./r01-stm32-f7-toolchain-004.md)
