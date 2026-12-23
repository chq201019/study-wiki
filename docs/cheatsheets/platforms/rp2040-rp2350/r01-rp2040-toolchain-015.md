---
title: "RP2040 工具链命令速查表：CMake 配置（RP2040-Zero）"
description: "RP2040 工具链命令速查表：CMake 配置；适用 RP2040-Zero 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：CMake 配置（RP2040-Zero）

> **适用型号/版本**：RP2040（代表型号：RP2040-Zero）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040-Zero（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
2. **工具链检查** — 执行 `arm-none-eabi-gcc --version && cmake --version && ninja --version`（pico-sdk v2.1.x / GCC 13.x）；操作要点：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链；执行前确认端口/目标/权限与环境变量。
3. **MicroPython 文件操作**：`mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；版本边界：mpremote 1.24+；备注：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；失败时先看首个 error/日志，不要反复盲目重试。
4. **Picotool 读取信息**：命令 `picotool info -a build/blink.elf`；适用/版本：picotool 2.x；说明：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标。
5. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
6. **PlatformIO**：`pio run -e pico -t upload && pio device monitor`；版本边界：PlatformIO Core 6.x / platform-raspberrypi；备注：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建**：命令 `cmake --build build -j`；适用/版本：pico-sdk v2.1.x；说明：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map。
8. **无线/蓝牙（Pico W/2 W）** — 执行 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`（pico-sdk v2.1.x）；操作要点：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；执行前确认端口/目标/权限与环境变量。
9. **反汇编/查看符号**：`arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；版本边界：GNU Arm Embedded 13.x；备注：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；失败时先看首个 error/日志，不要反复盲目重试。
10. **Arduino-Pico 编译**：命令 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；适用/版本：arduino-pico 4.x；说明：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制。
11. **OpenOCD 复位/擦除** — 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "init; reset halt; flash erase_address 0x10000000 0x200000; exit"`（OpenOCD 0.12+）；操作要点：擦除 Flash 区域；地址/大小按 Flash 容量；目标断电保护；执行前确认端口/目标/权限与环境变量。
12. **获取 SDK/子模块**：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；版本边界：pico-sdk v2.1.x；备注：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| 工具链检查 | arm-none-eabi-gcc --version && cmake --version && ninja --version | pico-sdk v2.1.x / GCC 13.x | 使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链 |
| MicroPython 文件操作 | mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset | mpremote 1.24+ | 先刷 MicroPython；挂载设备需 umount；'mpremote run main.py' 快速测试 |
| Picotool 读取信息 | picotool info -a build/blink.elf | picotool 2.x | 查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标 |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 工具链检查 | pico-sdk v2.1.x / GCC 13.x
arm-none-eabi-gcc --version && cmake --version && ninja --version
# MicroPython 文件操作 | mpremote 1.24+
mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset
# Picotool 读取信息 | picotool 2.x
picotool info -a build/blink.elf
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
```

## 使用与核验建议

本表用于 RP2040 的「CMake 配置」核对：先确认供电/共地与 RP2040-Zero 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
- 边界条件：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「CMake 配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CMake 配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-018](./r01-rp2040-toolchain-018.md)

---

**上一篇**：[RP2040 工具链命令速查表：CMake 配置（Raspberry Pi Pico W · R](./r01-rp2040-toolchain-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：OpenOCD 复位/擦除（Adafruit Feather R](./r01-rp2040-toolchain-016.md)
