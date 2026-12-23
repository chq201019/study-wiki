---
title: "RP2040 工具链命令速查表：Picotool 读取信息（Adafruit Feather RP2040）"
description: "RP2040 工具链命令速查表：Picotool 读取信息；适用 Adafruit Feather RP2040 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：Picotool 读取信息（Adafruit Feather RP2040）

> **适用型号/版本**：RP2040（代表型号：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Picotool 读取信息**：命令 `picotool info -a build/blink.elf`；适用/版本：picotool 2.x；说明：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标。
2. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
3. **CMake 清理重配**：`rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；版本边界：pico-sdk v2.1.x；备注：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
5. **UF2 烧录（picotool）** — 执行 `picotool load -f build/blink.uf2 && picotool reboot -f -u`（picotool 2.x）；操作要点：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；执行前确认端口/目标/权限与环境变量。
6. **CMake 配置**：`cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`；版本边界：pico-sdk v2.1.x / CMake 3.25+；备注：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；失败时先看首个 error/日志，不要反复盲目重试。
7. **RISC-V 构建（RP2350）**：命令 `cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；适用/版本：pico-sdk v2.1.x / RISC-V GCC；说明：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择。
8. **构建** — 执行 `cmake --build build -j`（pico-sdk v2.1.x）；操作要点：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；执行前确认端口/目标/权限与环境变量。
9. **复制到 RPI-RP2**：`cp build/blink.uf2 /media/$USER/RPI-RP2/`；版本边界：任意文件管理器；备注：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；失败时先看首个 error/日志，不要反复盲目重试。
10. **Picotool 强制复位运行**：命令 `picotool reboot -f -u`；适用/版本：picotool 2.x；说明：UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用。
11. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
12. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Picotool 读取信息 | picotool info -a build/blink.elf | picotool 2.x | 查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| UF2 烧录（picotool） | picotool load -f build/blink.uf2 && picotool reboot -f -u | picotool 2.x | 需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行 |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# Picotool 读取信息 | picotool 2.x
picotool info -a build/blink.elf
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# CMake 清理重配 | pico-sdk v2.1.x
rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# UF2 烧录（picotool） | picotool 2.x
picotool load -f build/blink.uf2 && picotool reboot -f -u
```

## 使用与核验建议

排查 RP2040 的「Picotool 读取信息」问题时，先对照本表确认 Adafruit Feather RP2040 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标。
- 边界条件：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「Picotool 读取信息」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Picotool 读取信息」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-004](./r01-rp2040-toolchain-004.md)

---

**上一篇**：[RP2040 工具链命令速查表：Picotool 读取信息（RP2040-Zero ·](./r01-rp2040-toolchain-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：probe-rs 运行（RP2040 (Raspberry Pi](./r01-rp2040-toolchain-021.md)
