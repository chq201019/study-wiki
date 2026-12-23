---
title: "STM32F2 工具链命令速查表：OpenOCD 烧录（STM32F205RGT6）"
description: "STM32F2 工具链命令速查表：OpenOCD 烧录；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "STM32F2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STM32F2 工具链命令速查表：OpenOCD 烧录（STM32F205RGT6）

> **适用型号/版本**：STM32F2（代表型号：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F205RGT6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：工具链命令（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **OpenOCD 烧录**：命令 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg -c "program build/app.elf verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
2. **st-flash 烧录** — 执行 `st-flash --reset write build/app.bin 0x08000000`（stlink-tools 1.8.0）；操作要点：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证；执行前确认端口/目标/权限与环境变量。
3. **probe-rs 烧录**：`probe-rs flash --chip STM32F205RGTx build/app.elf && probe-rs run --chip STM32F205RGTx build/app.elf`；版本边界：probe-rs 0.26+；备注：Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出。
5. **擦除整片** — 执行 `STM32_Programmer_CLI -c port=SWD -e all`（STM32CubeProgrammer v2.18+）；操作要点：会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除；执行前确认端口/目标/权限与环境变量。
6. **pyocd 烧录**：`pyocd flash -t STM32F205RGTx build/app.hex`；版本边界：pyOCD 0.36+；备注：CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项；失败时先看首个 error/日志，不要反复盲目重试。
7. **STM32CubeProgrammer CLI**：命令 `STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.hex -v -rst`；适用/版本：STM32CubeProgrammer v2.18+；说明：支持 SWD/USB DFU/UART；mode=UR 为热复位；RDP/读保护芯片需先解锁。
8. **STM32CubeMX 生成** — 执行 `STM32CubeMX -q project.ioc`（STM32CubeMX v6.14.x）；操作要点：脚本化生成代码；核对时钟树/引脚复用/外设初始化，生成后编译验证；执行前确认端口/目标/权限与环境变量。
9. **GDB 调试**：`arm-none-eabi-gdb build/app.elf -ex "target extended-remote :3333" -ex "monitor reset halt"`；版本边界：GNU Arm Embedded 13.x + OpenOCD；备注：先启动 OpenOCD；加载符号；HardFault 查 SCB->CFSR/栈回溯；失败时先看首个 error/日志，不要反复盲目重试。
10. **生成 bin/hex**：命令 `arm-none-eabi-objcopy -O binary build/app.elf build/app.bin && arm-none-eabi-objcopy -O ihex build/app.elf build/app.hex`；适用/版本：GNU Arm Embedded 13.x；说明：bin 烧录偏移需正确；hex 自带地址；检查 objcopy 输入必须是 .elf。
11. **st-info 探测** — 执行 `st-info --probe`（stlink-tools 1.8.0）；操作要点：查看芯片 ID/Flash 大小/调试接口；识别不到查 USB 权限与线序；执行前确认端口/目标/权限与环境变量。
12. **查看尺寸/段**：`arm-none-eabi-size -A build/app.elf && arm-none-eabi-nm --size-sort -S build/app.elf | tail -20`；版本边界：GNU Arm Embedded 13.x；备注：确认 Flash/RAM 余量；大对象/栈溢出风险；检查 .bss/.data 段；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| OpenOCD 烧录 | openocd -f interface/stlink.cfg -f target/stm32f2x.cfg -c "program build/app.elf verify reset exit" | OpenOCD 0.12+ | ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0 |
| st-flash 烧录 | st-flash --reset write build/app.bin 0x08000000 | stlink-tools 1.8.0 | 需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证 |
| probe-rs 烧录 | probe-rs flash --chip STM32F205RGTx build/app.elf && probe-rs run --chip STM32F205RGTx build/app.elf | probe-rs 0.26+ | Rust 生态/多调试器支持；需安装对应 target 支持包；SWD 速度 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 / picocom 3.1 | USB CDC/UART 桥端口；确认波特率与 TX/RX 接线；Ctrl+A Ctrl+Q 退出 |
| 擦除整片 | STM32_Programmer_CLI -c port=SWD -e all | STM32CubeProgrammer v2.18+ | 会擦除选项字节/用户数据；量产前确认；读保护芯片可能无法擦除 |
| pyocd 烧录 | pyocd flash -t STM32F205RGTx build/app.hex | pyOCD 0.36+ | CMSIS-DAP/ST-LINK 支持；pack 包含目标芯片；复位/擦除选项 |

## 命令 / 代码片段

```bash
# STM32F2 常用命令片段（按本表顺序执行）
# OpenOCD 烧录 | OpenOCD 0.12+
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg -c "program build/app.elf verify reset exit"
# st-flash 烧录 | stlink-tools 1.8.0
st-flash --reset write build/app.bin 0x08000000
# probe-rs 烧录 | probe-rs 0.26+
probe-rs flash --chip STM32F205RGTx build/app.elf && probe-rs run --chip STM32F205RGTx build/app.elf
# 串口监控 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyACM0 -b 115200
# 擦除整片 | STM32CubeProgrammer v2.18+
STM32_Programmer_CLI -c port=SWD -e all
```

## 使用与核验建议

本页聚焦 STM32F2 的「OpenOCD 烧录」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32F205RGT6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：ST-LINK/CMSIS-DAP 接线 SWDIO/SWCLK/GND/VCC；目标供电与 BOOT0。
- 边界条件：需先 st-info --probe 确认设备；地址按系列/分区；不适合带 ON/OFF 验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「OpenOCD 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「OpenOCD 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation
- STM32F2 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stm32-f2-toolchain-002](./r01-stm32-f2-toolchain-002.md)

---

**上一篇**：[STM32F2 工具链命令速查表：查看尺寸/段（STM32F217ZGT6）](./r01-stm32-f2-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 模块接线速查表：W25Q64 SPI Flash（STM32F205RET6](./r01-stm32-f2-wiring-001.md)
