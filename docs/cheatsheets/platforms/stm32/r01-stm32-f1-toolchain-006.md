---
title: "STM32F1 工具链命令速查表：生成 bin/hex（STM32F103RCT6）"
description: "STM32F1 工具链命令速查表：生成 bin/hex；适用 STM32F103RCT6 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103RCT6 / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F1 工具链命令速查表：生成 bin/hex（STM32F103RCT6）

> **适用型号/版本**：STM32F1（代表型号：STM32F103RCT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103RCT6（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **生成 bin/hex**：命令 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`；适用/版本：GNU Arm Embedded 13.x；说明：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
2. **STM32CubeProgrammer DFU/UART** — 执行 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；执行前确认端口/目标/权限与环境变量。
3. **ST-LINK 固件/信息**：`STM32_Programmer_CLI -c port=SWD -list`；版本边界：STM32CubeProgrammer v2.18+；备注：查看 ST-LINK 固件/目标/电压；升级固件；连接失败查线序/供电；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看尺寸/段**：命令 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`；适用/版本：GNU Arm Embedded 13.x；说明：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段。
5. **读保护/选项字节** — 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`（STM32CubeProgrammer v2.18+）；操作要点：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；执行前确认端口/目标/权限与环境变量。
6. **擦除整片**：`STM32_Programmer_CLI -c port=SWD -e all`；版本边界：STM32CubeProgrammer v2.18+；备注：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **复位/运行控制**：命令 `STM32_Programmer_CLI -c port=SWD -rst && STM32_Programmer_CLI -c port=SWD -run`；适用/版本：STM32CubeProgrammer v2.18+；说明：调试后保持运行；检查 BOOT0 与复位电路。
8. **OpenOCD 烧录** — 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "program build/app.elf verify reset exit"`（OpenOCD 0.12+）；操作要点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0；执行前确认端口/目标/权限与环境变量。
9. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。
10. **OpenOCD 目标配置**：命令 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg -c "init; targets; flash info 0; exit"`；适用/版本：OpenOCD 0.12+；说明：F1 目标配置 stm32f1x；BOOT0/复位；读保护/Flash 大小。
11. **pyocd 烧录** — 执行 `pyocd flash -t STM32F103C8Tx build/app.hex`（pyOCD 0.36+）；操作要点：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；执行前确认端口/目标/权限与环境变量。
12. **Clangd/静态检查**：`bear -- make -j && clangd --check=build/compile_commands.json`；版本边界：clangd 18.x；备注：生成 compile_commands.json 供 IDE 跳转/诊断；Cortex-M 宏定义需正确；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |
| ST-LINK 固件/信息 | STM32_Programmer_CLI -c port=SWD -list | STM32CubeProgrammer v2.18+ | 查看 ST-LINK 固件/目标/电压；升级固件；连接失败查线序/供电 |
| 查看尺寸/段 | arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf \| tail -20 | GNU Arm Embedded 13.x | 确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段 |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |
| 擦除整片 | STM32_Programmer_CLI -c port=SWD -e all | STM32CubeProgrammer v2.18+ | 会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除 |

## 命令 / 代码片段

```bash
# STM32F1 常用命令片段（按本表顺序执行）
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
# STM32CubeProgrammer DFU/UART | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
# ST-LINK 固件/信息 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -list
# 查看尺寸/段 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20
# 读保护/选项字节 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA
```

## 使用与核验建议

用于 STM32F1 项目评审时，可按「生成 bin/hex」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32F103RCT6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
- 边界条件：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「生成 bin/hex」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「生成 bin/hex」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-stm32-f1-toolchain-007](./r01-stm32-f1-toolchain-007.md)

---

**上一篇**：[STM32F1 工具链命令速查表：probe-rs 烧录（STM32F103C8T6 (Blue](./r01-stm32-f1-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 工具链命令速查表：读保护/选项字节（STM32F103ZET6](./r01-stm32-f1-toolchain-007.md)
