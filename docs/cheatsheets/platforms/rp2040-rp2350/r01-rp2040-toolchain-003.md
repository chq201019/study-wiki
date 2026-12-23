---
title: "RP2040 工具链命令速查表：Picotool 强制复位运行（RP2040-Zero）"
description: "RP2040 工具链命令速查表：Picotool 强制复位运行；适用 RP2040-Zero 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / RP2040-Zero / pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals"
  - "Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）"
  - "Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation"
  - "RP2040 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040 工具链命令速查表：Picotool 强制复位运行（RP2040-Zero）

> **适用型号/版本**：RP2040（代表型号：RP2040-Zero）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040-Zero（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Picotool 强制复位运行**：命令 `picotool reboot -f -u`；适用/版本：picotool 2.x；说明：UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用。
2. **反汇编/查看符号** — 执行 `arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`（GNU Arm Embedded 13.x）；操作要点：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；执行前确认端口/目标/权限与环境变量。
3. **构建**：`cmake --build build -j`；版本边界：pico-sdk v2.1.x；备注：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；失败时先看首个 error/日志，不要反复盲目重试。
4. **Picotool 读取信息**：命令 `picotool info -a build/blink.elf`；适用/版本：picotool 2.x；说明：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标。
5. **RISC-V 构建（RP2350）** — 执行 `cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`（pico-sdk v2.1.x / RISC-V GCC）；操作要点：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择；执行前确认端口/目标/权限与环境变量。
6. **PlatformIO**：`pio run -e pico -t upload && pio device monitor`；版本边界：PlatformIO Core 6.x / platform-raspberrypi；备注：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；失败时先看首个 error/日志，不要反复盲目重试。
7. **复制到 RPI-RP2**：命令 `cp build/blink.uf2 /media/$USER/RPI-RP2/`；适用/版本：任意文件管理器；说明：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
8. **CMake 配置** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`（pico-sdk v2.1.x / CMake 3.25+）；操作要点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **probe-rs 运行**：命令 `probe-rs run --chip RP2040 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
11. **检查链接内存映射** — 执行 `arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH|RAM' build/blink.elf.map | head`（GNU Arm Embedded 13.x）；操作要点：grep .map 路径按实际生成；查 Flash/RAM/栈使用；执行前确认端口/目标/权限与环境变量。
12. **MicroPython 包管理**：`mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`；版本边界：MicroPython v1.24+/mpremote；备注：mip 需网络/包源；离线环境可手动拷贝 .py 模块；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Picotool 强制复位运行 | picotool reboot -f -u | picotool 2.x | UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用 |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |
| 构建 | cmake --build build -j | pico-sdk v2.1.x | 生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map |
| Picotool 读取信息 | picotool info -a build/blink.elf | picotool 2.x | 查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标 |
| RISC-V 构建（RP2350） | cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv | pico-sdk v2.1.x / RISC-V GCC | 需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# Picotool 强制复位运行 | picotool 2.x
picotool reboot -f -u
# 反汇编/查看符号 | GNU Arm Embedded 13.x
arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail
# 构建 | pico-sdk v2.1.x
cmake --build build -j
# Picotool 读取信息 | picotool 2.x
picotool info -a build/blink.elf
# RISC-V 构建（RP2350） | pico-sdk v2.1.x / RISC-V GCC
cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv
```

## 使用与核验建议

用于 RP2040 项目评审时，可按「Picotool 强制复位运行」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 RP2040-Zero 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用。
- 边界条件：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「Picotool 强制复位运行」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Picotool 强制复位运行」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）
- Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation
- RP2040 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-rp2040-toolchain-017](./r01-rp2040-toolchain-017.md)

---

**上一篇**：[RP2040 工具链命令速查表：检查链接内存映射（Raspberry Pi Pico W · R](./r01-rp2040-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：OpenOCD 调试（Adafruit Feather RP20](./r01-rp2040-toolchain-004.md)
