---
title: "RP2040 工具链命令速查表：UF2 转换（RP2040 (Raspberry Pi Pico)）"
description: "RP2040 工具链命令速查表：UF2 转换；适用 RP2040 (Raspberry Pi Pico) 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：UF2 转换（RP2040 (Raspberry Pi Pico)）

> **适用型号/版本**：RP2040（代表型号：RP2040 (Raspberry Pi Pico)）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 (Raspberry Pi Pico)（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UF2 转换**：命令 `picotool uf2 convert build/blink.elf build/blink.uf2`；适用/版本：picotool 2.x；说明：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
2. **OpenOCD 调试** — 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`（OpenOCD 0.12+ / Raspberry Pi 分支）；操作要点：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；执行前确认端口/目标/权限与环境变量。
3. **查看产物/信息**：`picotool info -a build/blink.uf2`；版本边界：picotool 2.x；备注：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；失败时先看首个 error/日志，不要反复盲目重试。
4. **Picotool 读写 Flash**：命令 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；适用/版本：picotool 2.x；说明：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
5. **Picotool 强制复位运行** — 执行 `picotool reboot -f -u`（picotool 2.x）；操作要点：UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用；执行前确认端口/目标/权限与环境变量。
6. **CMake 清理重配**：`rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；版本边界：pico-sdk v2.1.x；备注：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；失败时先看首个 error/日志，不要反复盲目重试。
7. **工具链检查**：命令 `arm-none-eabi-gcc --version && cmake --version && ninja --version`；适用/版本：pico-sdk v2.1.x / GCC 13.x；说明：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
8. **probe-rs 运行** — 执行 `probe-rs run --chip RP2040 build/blink.elf`（probe-rs 0.26+）；操作要点：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；执行前确认端口/目标/权限与环境变量。
9. **RISC-V 构建（RP2350）**：`cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；版本边界：pico-sdk v2.1.x / RISC-V GCC；备注：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择；失败时先看首个 error/日志，不要反复盲目重试。
10. **反汇编/查看符号**：命令 `arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；适用/版本：GNU Arm Embedded 13.x；说明：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具。
11. **获取 SDK/子模块** — 执行 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`（pico-sdk v2.1.x）；操作要点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；执行前确认端口/目标/权限与环境变量。
12. **MicroPython 包管理**：`mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`；版本边界：MicroPython v1.24+/mpremote；备注：mip 需网络/包源；离线环境可手动拷贝 .py 模块；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| OpenOCD 调试 | openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit" | OpenOCD 0.12+ / Raspberry Pi 分支 | SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电 |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| Picotool 强制复位运行 | picotool reboot -f -u | picotool 2.x | UF2 写入后运行；-f 强制; USB BOOTSEL 模式可用 |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
# OpenOCD 调试 | OpenOCD 0.12+ / Raspberry Pi 分支
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"
# 查看产物/信息 | picotool 2.x
picotool info -a build/blink.uf2
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# Picotool 强制复位运行 | picotool 2.x
picotool reboot -f -u
```

## 使用与核验建议

在 RP2040 (Raspberry Pi Pico) 上落实「UF2 转换」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
- 边界条件：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「UF2 转换」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UF2 转换」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-013](./r01-rp2040-toolchain-013.md)

---

**上一篇**：[RP2040/RP2350 跨代模块接线速查表：microSD（SPI）（RP2040 vs](./r01-rp2040-rp2350-cross-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：检查链接内存映射（Raspberry Pi Pico W · R](./r01-rp2040-toolchain-002.md)
