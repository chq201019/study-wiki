---
title: "RP2040 工具链命令速查表：CMake 配置（RP2040 (Raspberry Pi Pico)）"
description: "RP2040 工具链命令速查表：CMake 配置；适用 RP2040 (Raspberry Pi Pico) 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：CMake 配置（RP2040 (Raspberry Pi Pico)）

> **适用型号/版本**：RP2040（代表型号：RP2040 (Raspberry Pi Pico)）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 (Raspberry Pi Pico)（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
2. **反汇编/查看符号** — 执行 `arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`（GNU Arm Embedded 13.x）；操作要点：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；执行前确认端口/目标/权限与环境变量。
3. **检查链接内存映射**：`arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH|RAM' build/blink.elf.map | head`；版本边界：GNU Arm Embedded 13.x；备注：grep .map 路径按实际生成；查 Flash/RAM/栈使用；失败时先看首个 error/日志，不要反复盲目重试。
4. **Arduino-Pico 编译**：命令 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；适用/版本：arduino-pico 4.x；说明：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制。
5. **构建** — 执行 `cmake --build build -j`（pico-sdk v2.1.x）；操作要点：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；执行前确认端口/目标/权限与环境变量。
6. **获取 SDK/子模块**：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；版本边界：pico-sdk v2.1.x；备注：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；失败时先看首个 error/日志，不要反复盲目重试。
7. **MicroPython 文件操作**：命令 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；适用/版本：mpremote 1.24+；说明：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试。
8. **查看产物/信息** — 执行 `picotool info -a build/blink.uf2`（picotool 2.x）；操作要点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；执行前确认端口/目标/权限与环境变量。
9. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
10. **UF2 烧录（picotool）**：命令 `picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：picotool 2.x；说明：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行。
11. **工具链检查** — 执行 `arm-none-eabi-gcc --version && cmake --version && ninja --version`（pico-sdk v2.1.x / GCC 13.x）；操作要点：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD 调试**：`openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`；版本边界：OpenOCD 0.12+ / Raspberry Pi 分支；备注：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |
| 检查链接内存映射 | arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH\|RAM' build/blink.elf.map \| head | GNU Arm Embedded 13.x | grep .map 路径按实际生成；查 Flash/RAM/栈使用 |
| Arduino-Pico 编译 | arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico . | arduino-pico 4.x | 板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制 |
| 构建 | cmake --build build -j | pico-sdk v2.1.x | 生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 反汇编/查看符号 | GNU Arm Embedded 13.x
arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail
# 检查链接内存映射 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH|RAM' build/blink.elf.map | head
# Arduino-Pico 编译 | arduino-pico 4.x
arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .
# 构建 | pico-sdk v2.1.x
cmake --build build -j
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040「CMake 配置」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2040 (Raspberry Pi Pico) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
- 边界条件：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「CMake 配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-021](./r01-rp2040-toolchain-021.md)

---

**上一篇**：[RP2040 工具链命令速查表：OpenOCD 调试（Adafruit Feather RP20](./r01-rp2040-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pic](./r01-rp2040-toolchain-006.md)
