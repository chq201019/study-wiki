---
title: "RP2040 工具链命令速查表：MicroPython REPL（RP2040 (Raspberry Pi Pico)）"
description: "RP2040 工具链命令速查表：MicroPython REPL；适用 RP2040 (Raspberry Pi Pico) 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / RP2040 (Raspberry Pi Pico) / pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals"
  - "Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）"
  - "Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation"
  - "RP2040 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040 工具链命令速查表：MicroPython REPL（RP2040 (Raspberry Pi Pico)）

> **适用型号/版本**：RP2040（代表型号：RP2040 (Raspberry Pi Pico)）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 (Raspberry Pi Pico)（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MicroPython REPL**：命令 `mpremote connect /dev/ttyACM0 repl`；适用/版本：MicroPython v1.24.x/v1.25.x；说明：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
2. **构建** — 执行 `cmake --build build -j`（pico-sdk v2.1.x）；操作要点：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；执行前确认端口/目标/权限与环境变量。
3. **无线/蓝牙（Pico W/2 W）**：`cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；版本边界：pico-sdk v2.1.x；备注：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；失败时先看首个 error/日志，不要反复盲目重试。
4. **获取 SDK/子模块**：命令 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；适用/版本：pico-sdk v2.1.x；说明：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH。
5. **CMake 配置** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`（pico-sdk v2.1.x / CMake 3.25+）；操作要点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；执行前确认端口/目标/权限与环境变量。
6. **擦除 Flash**：`picotool erase -f && picotool reboot`；版本边界：picotool 2.x；备注：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片；失败时先看首个 error/日志，不要反复盲目重试。
7. **Arduino-Pico 编译**：命令 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；适用/版本：arduino-pico 4.x；说明：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制。
8. **反汇编/查看符号** — 执行 `arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`（GNU Arm Embedded 13.x）；操作要点：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；执行前确认端口/目标/权限与环境变量。
9. **probe-rs 运行**：`probe-rs run --chip RP2040 build/blink.elf`；版本边界：probe-rs 0.26+；备注：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；失败时先看首个 error/日志，不要反复盲目重试。
10. **复制到 RPI-RP2**：命令 `cp build/blink.uf2 /media/$USER/RPI-RP2/`；适用/版本：任意文件管理器；说明：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
11. **CMake 清理重配** — 执行 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`（pico-sdk v2.1.x）；操作要点：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 调试**：`openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`；版本边界：OpenOCD 0.12+ / Raspberry Pi 分支；备注：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| 构建 | cmake --build build -j | pico-sdk v2.1.x | 生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map |
| 无线/蓝牙（Pico W/2 W） | cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build | pico-sdk v2.1.x | 需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置 |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
# 构建 | pico-sdk v2.1.x
cmake --build build -j
# 无线/蓝牙（Pico W/2 W） | pico-sdk v2.1.x
cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build
# 获取 SDK/子模块 | pico-sdk v2.1.x
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
```

## 使用与核验建议

在 RP2040 (Raspberry Pi Pico) 上落实「MicroPython REPL」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
- 边界条件：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「MicroPython REPL」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MicroPython REPL」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-022](./r01-rp2040-toolchain-022.md)

---

**上一篇**：[RP2040 工具链命令速查表：OpenOCD 复位/擦除（Adafruit Feather R](./r01-rp2040-toolchain-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：无线/蓝牙（Pico W/2 W）（Raspberry Pi P](./r01-rp2040-toolchain-018.md)
