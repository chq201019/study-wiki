---
title: "STM32F4 工具链命令速查表：USB DFU 烧录（STM32F429ZIT6）"
description: "STM32F4 工具链命令速查表：USB DFU 烧录；适用 STM32F429ZIT6 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F429ZIT6 / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F4 工具链命令速查表：USB DFU 烧录（STM32F429ZIT6）

> **适用型号/版本**：STM32F4（代表型号：STM32F429ZIT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F429ZIT6（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB DFU 烧录**：命令 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin`；适用/版本：dfu-util 0.11；说明：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
2. **生成 bin/hex** — 执行 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`（GNU Arm Embedded 13.x）；操作要点：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf；执行前确认端口/目标/权限与环境变量。
3. **STM32CubeProgrammer CLI**：`STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；版本边界：STM32CubeProgrammer v2.18+；备注：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁；失败时先看首个 error/日志，不要反复盲目重试。
4. **外设寄存器查看**：命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40020014 1`；适用/版本：STM32CubeProgrammer v2.18+；说明：示例读 GPIOD->ODR（0x40020C14 按 F4 地址核对）；确认地址/手册。
5. **STM32CubeProgrammer DFU/UART** — 执行 `STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst`（STM32CubeProgrammer v2.18+）；操作要点：使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同；执行前确认端口/目标/权限与环境变量。
6. **读保护/选项字节**：`STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA`；版本边界：STM32CubeProgrammer v2.18+；备注：解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作；失败时先看首个 error/日志，不要反复盲目重试。
7. **pyocd 烧录**：命令 `pyocd flash -t STM32F407VGTx build/app.hex`；适用/版本：pyOCD 0.36+；说明：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项。
8. **查看尺寸/段** — 执行 `arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`（GNU Arm Embedded 13.x）；操作要点：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；执行前确认端口/目标/权限与环境变量。
9. **CubeIDE 无头构建**：`stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug`；版本边界：STM32CubeIDE v1.19.x；备注：CI 构建用 headless；路径/JDK 环境；生成 .elf/.bin/.hex；失败时先看首个 error/日志，不要反复盲目重试。
10. **st-flash 烧录**：命令 `st-flash --reset write build/app.bin 0x08000000`；适用/版本：stlink-tools 1.8.0；说明：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
11. **probe-rs 烧录** — 执行 `probe-rs flash --chip STM32F407VGTx build/app.elf && probe-rs run --chip STM32F407VGTx build/app.elf`（probe-rs 0.26+）；操作要点：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；执行前确认端口/目标/权限与环境变量。
12. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| USB DFU 烧录 | dfu-util -a 0 -s 0x08000000:leave -D build/app.bin | dfu-util 0.11 | 需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节 |
| 生成 bin/hex | arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex | GNU Arm Embedded 13.x | bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf |
| STM32CubeProgrammer CLI | STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁 |
| 外设寄存器查看 | STM32_Programmer_CLI -c port=SWD -r32 0x40020014 1 | STM32CubeProgrammer v2.18+ | 示例读 GPIOD->ODR（0x40020C14 按 F4 地址核对）；确认地址/手册 |
| STM32CubeProgrammer DFU/UART | STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst | STM32CubeProgrammer v2.18+ | 使用内置 ROM bootloader：BOOT0 高/BOOT1 配置；不同系列进入方式不同 |
| 读保护/选项字节 | STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA | STM32CubeProgrammer v2.18+ | 解除 RDP Level 1 会触发整片擦除；Level 2 几乎不可恢复，慎操作 |

## 命令 / 代码片段

```bash
# STM32F4 常用命令片段（按本表顺序执行）
# USB DFU 烧录 | dfu-util 0.11
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
# 生成 bin/hex | GNU Arm Embedded 13.x
arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex
# STM32CubeProgrammer CLI | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst
# 外设寄存器查看 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -r32 0x40020014 1
# STM32CubeProgrammer DFU/UART | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=UART -P /dev/ttyUSB0 -b 115200 -w build/app.hex -v -rst
```

## 使用与核验建议

把本表当作 STM32F4 的「USB DFU 烧录」检查单：硬件上先查 STM32F429ZIT6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：需 BOOT0 拉高/DFU bootloader；Windows 需 WinUSB/Zadig 驱动；地址/选项字节。
- 边界条件：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「USB DFU 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB DFU 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation
- STM32F4 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f4-toolchain-009](./r01-stm32-f4-toolchain-009.md)

---

**上一篇**：[STM32F4 工具链命令速查表：STM32CubeProgrammer DFU/UART（ST](./r01-stm32-f4-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 工具链命令速查表：STM32CubeMX 生成（STM32F446RET6](./r01-stm32-f4-toolchain-009.md)
