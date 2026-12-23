---
title: "RP2350 工具链命令速查表：工具链检查（RP2350-Zero）"
description: "RP2350 工具链命令速查表：工具链检查；适用 RP2350-Zero 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2350-Zero / pico-sdk v2.1.x+ / MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security"
  - "Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）"
  - "Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)"
  - "RP2350 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2350 工具链命令速查表：工具链检查（RP2350-Zero）

> **适用型号/版本**：RP2350（代表型号：RP2350-Zero）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350-Zero（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链检查**：命令 `arm-none-eabi-gcc --version && cmake --version && ninja --version`；适用/版本：pico-sdk v2.1.x / GCC 13.x；说明：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
2. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
3. **获取 SDK/子模块**：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；版本边界：pico-sdk v2.1.x；备注：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；失败时先看首个 error/日志，不要反复盲目重试。
4. **probe-rs 运行**：命令 `probe-rs run --chip RP2350 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
5. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
6. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
8. **OpenOCD 调试** — 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg -c "program build/blink.elf verify reset exit"`（OpenOCD 0.12+ / Raspberry Pi 分支）；操作要点：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；执行前确认端口/目标/权限与环境变量。
9. **CMake 配置**：`cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`；版本边界：pico-sdk v2.1.x / CMake 3.25+；备注：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；失败时先看首个 error/日志，不要反复盲目重试。
10. **MicroPython 文件操作**：命令 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；适用/版本：mpremote 1.24+；说明：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试。
11. **无线/蓝牙（Pico W/2 W）** — 执行 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`（pico-sdk v2.1.x）；操作要点：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；执行前确认端口/目标/权限与环境变量。
12. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 工具链检查 | arm-none-eabi-gcc --version && cmake --version && ninja --version | pico-sdk v2.1.x / GCC 13.x | 使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |
| probe-rs 运行 | probe-rs run --chip RP2350 build/blink.elf | probe-rs 0.26+ | CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| Arduino-Pico 编译 | arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico . | arduino-pico 4.x | 板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制 |

## 命令 / 代码片段

```bash
# RP2350 常用命令片段（按本表顺序执行）
# 工具链检查 | pico-sdk v2.1.x / GCC 13.x
arm-none-eabi-gcc --version && cmake --version && ninja --version
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# 获取 SDK/子模块 | pico-sdk v2.1.x
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip RP2350 build/blink.elf
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
```

## 使用与核验建议

排查 RP2350 的「工具链检查」问题时，先对照本表确认 RP2350-Zero 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
- 边界条件：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「工具链检查」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「工具链检查」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2350-toolchain-006](./r01-rp2350-toolchain-006.md)

---

**上一篇**：[RP2350 工具链命令速查表：CMake 配置（RP2350B）](./r01-rp2350-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：查看产物/信息（RP2350A (Raspberry Pi Pi](./r01-rp2350-toolchain-009.md)
