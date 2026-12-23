---
title: "RP2040 工具链命令速查表：RISC-V 构建（RP2350）（Adafruit Feather RP2040）"
description: "RP2040 工具链命令速查表：RISC-V 构建（RP2350）；适用 Adafruit Feather RP2040 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Adafruit Feather RP2040 / pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals"
  - "Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）"
  - "Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation"
  - "RP2040 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040 工具链命令速查表：RISC-V 构建（RP2350）（Adafruit Feather RP2040）

> **适用型号/版本**：RP2040（代表型号：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RISC-V 构建（RP2350）**：命令 `cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；适用/版本：pico-sdk v2.1.x / RISC-V GCC；说明：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择。
2. **probe-rs 运行** — 执行 `probe-rs run --chip RP2040 build/blink.elf`（probe-rs 0.26+）；操作要点：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；执行前确认端口/目标/权限与环境变量。
3. **Picotool 读取信息**：`picotool info -a build/blink.elf`；版本边界：picotool 2.x；备注：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标；失败时先看首个 error/日志，不要反复盲目重试。
4. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
5. **CMake 清理重配** — 执行 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`（pico-sdk v2.1.x）；操作要点：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；执行前确认端口/目标/权限与环境变量。
6. **反汇编/查看符号**：`arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；版本边界：GNU Arm Embedded 13.x；备注：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；失败时先看首个 error/日志，不要反复盲目重试。
7. **UF2 转换**：命令 `picotool uf2 convert build/blink.elf build/blink.uf2`；适用/版本：picotool 2.x；说明：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
8. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
9. **Picotool 读写 Flash**：`picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；版本边界：picotool 2.x；备注：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；失败时先看首个 error/日志，不要反复盲目重试。
10. **MicroPython 文件操作**：命令 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；适用/版本：mpremote 1.24+；说明：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试。
11. **复制到 RPI-RP2** — 执行 `cp build/blink.uf2 /media/$USER/RPI-RP2/`（任意文件管理器）；操作要点：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；执行前确认端口/目标/权限与环境变量。
12. **PlatformIO**：`pio run -e pico -t upload && pio device monitor`；版本边界：PlatformIO Core 6.x / platform-raspberrypi；备注：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| RISC-V 构建（RP2350） | cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv | pico-sdk v2.1.x / RISC-V GCC | 需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择 |
| probe-rs 运行 | probe-rs run --chip RP2040 build/blink.elf | probe-rs 0.26+ | CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名 |
| Picotool 读取信息 | picotool info -a build/blink.elf | picotool 2.x | 查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标 |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# RISC-V 构建（RP2350） | pico-sdk v2.1.x / RISC-V GCC
cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip RP2040 build/blink.elf
# Picotool 读取信息 | picotool 2.x
picotool info -a build/blink.elf
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# CMake 清理重配 | pico-sdk v2.1.x
rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico
```

## 使用与核验建议

把本表当作 RP2040 的「RISC-V 构建（RP2350）」检查单：硬件上先查 Adafruit Feather RP2040 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择。
- 边界条件：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「RISC-V 构建（RP2350）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RISC-V 构建（RP2350）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-003](./r01-rp2040-toolchain-003.md)

---

**上一篇**：[RP2040 工具链命令速查表：MicroPython 文件操作（RP2040-Zero · R](./r01-rp2040-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：复制到 RPI-RP2（RP2040 (Raspberry Pi](./r01-rp2040-toolchain-009.md)
