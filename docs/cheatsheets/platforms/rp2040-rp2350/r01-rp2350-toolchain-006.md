---
title: "RP2350 工具链命令速查表：串口监控（Raspberry Pi Pico 2 W）"
description: "RP2350 工具链命令速查表：串口监控；适用 Raspberry Pi Pico 2 W 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 W / pico-sdk v2.1.x+ / MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security"
  - "Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）"
  - "Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)"
  - "RP2350 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2350 工具链命令速查表：串口监控（Raspberry Pi Pico 2 W）

> **适用型号/版本**：RP2350（代表型号：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
2. **OpenOCD 调试** — 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg -c "program build/blink.elf verify reset exit"`（OpenOCD 0.12+ / Raspberry Pi 分支）；操作要点：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；执行前确认端口/目标/权限与环境变量。
3. **UF2 烧录（picotool）**：`picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：picotool 2.x；备注：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；失败时先看首个 error/日志，不要反复盲目重试。
4. **无线/蓝牙（Pico W/2 W）**：命令 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；适用/版本：pico-sdk v2.1.x；说明：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置。
5. **复制到 RPI-RP2** — 执行 `cp build/blink.uf2 /media/$USER/RPI-RP2/`（任意文件管理器）；操作要点：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；执行前确认端口/目标/权限与环境变量。
6. **查看产物/信息**：`picotool info -a build/blink.uf2`；版本边界：picotool 2.x；备注：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；失败时先看首个 error/日志，不要反复盲目重试。
7. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
8. **构建** — 执行 `cmake --build build -j`（pico-sdk v2.1.x）；操作要点：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；执行前确认端口/目标/权限与环境变量。
9. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
10. **probe-rs 运行**：命令 `probe-rs run --chip RP2350 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
11. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
12. **CMake 清理重配**：`rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；版本边界：pico-sdk v2.1.x；备注：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| OpenOCD 调试 | openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg -c "program build/blink.elf verify reset exit" | OpenOCD 0.12+ / Raspberry Pi 分支 | SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电 |
| UF2 烧录（picotool） | picotool load -f build/blink.uf2 && picotool reboot -f -u | picotool 2.x | 需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行 |
| 无线/蓝牙（Pico W/2 W） | cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build | pico-sdk v2.1.x | 需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置 |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |

## 命令 / 代码片段

```bash
# RP2350 常用命令片段（按本表顺序执行）
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# OpenOCD 调试 | OpenOCD 0.12+ / Raspberry Pi 分支
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg -c "program build/blink.elf verify reset exit"
# UF2 烧录（picotool） | picotool 2.x
picotool load -f build/blink.uf2 && picotool reboot -f -u
# 无线/蓝牙（Pico W/2 W） | pico-sdk v2.1.x
cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build
# 复制到 RPI-RP2 | 任意文件管理器
cp build/blink.uf2 /media/$USER/RPI-RP2/
```

## 使用与核验建议

本页聚焦 RP2350 的「串口监控」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Pico 2 W 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
- 边界条件：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「串口监控」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口监控」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）
- Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)
- RP2350 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-rp2350-toolchain-002](./r01-rp2350-toolchain-002.md)

---

**上一篇**：[RP2350 工具链命令速查表：反汇编/查看符号（RP2350A (Raspberry Pi P](./r01-rp2350-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：CMake 配置（RP2350B）](./r01-rp2350-toolchain-007.md)
