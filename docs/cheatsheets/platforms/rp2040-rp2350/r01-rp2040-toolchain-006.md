---
title: "RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pico W）"
description: "RP2040 工具链命令速查表：MicroPython 包管理；适用 Raspberry Pi Pico W 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico W / pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals"
  - "Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）"
  - "Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation"
  - "RP2040 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pico W）

> **适用型号/版本**：RP2040（代表型号：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MicroPython 包管理**：命令 `mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`；适用/版本：MicroPython v1.24+/mpremote；说明：mip 需网络/包源；离线环境可手动拷贝 .py 模块。
2. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
3. **PlatformIO**：`pio run -e pico -t upload && pio device monitor`；版本边界：PlatformIO Core 6.x / platform-raspberrypi；备注：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
5. **擦除 Flash** — 执行 `picotool erase -f && picotool reboot`（picotool 2.x）；操作要点：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片；执行前确认端口/目标/权限与环境变量。
6. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。
7. **RISC-V 构建（RP2350）**：命令 `cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；适用/版本：pico-sdk v2.1.x / RISC-V GCC；说明：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择。
8. **MicroPython 文件操作** — 执行 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`（mpremote 1.24+）；操作要点：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD 复位/擦除**：`openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "init; reset halt; flash erase_address 0x10000000 0x200000; exit"`；版本边界：OpenOCD 0.12+；备注：擦除 Flash 区域；地址/大小按 Flash 容量；目标断电保护；失败时先看首个 error/日志，不要反复盲目重试。
10. **工具链检查**：命令 `arm-none-eabi-gcc --version && cmake --version && ninja --version`；适用/版本：pico-sdk v2.1.x / GCC 13.x；说明：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
11. **查看产物/信息** — 执行 `picotool info -a build/blink.uf2`（picotool 2.x）；操作要点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 调试**：`openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`；版本边界：OpenOCD 0.12+ / Raspberry Pi 分支；备注：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| MicroPython 包管理 | mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset | MicroPython v1.24+/mpremote | mip 需网络/包源；离线环境可手动拷贝 .py 模块 |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |
| Arduino-Pico 编译 | arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico . | arduino-pico 4.x | 板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# MicroPython 包管理 | MicroPython v1.24+/mpremote
mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# 擦除 Flash | picotool 2.x
picotool erase -f && picotool reboot
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RP2040 的「MicroPython 包管理」往往牵涉时钟、复用与电平三处约束，Raspberry Pi Pico W 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：mip 需网络/包源；离线环境可手动拷贝 .py 模块。
- 边界条件：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「MicroPython 包管理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MicroPython 包管理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-023](./r01-rp2040-toolchain-023.md)

---

**上一篇**：[RP2040 工具链命令速查表：CMake 配置（RP2040 (Raspberry Pi Pi](./r01-rp2040-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：MicroPython 文件操作（RP2040-Zero · R](./r01-rp2040-toolchain-007.md)
