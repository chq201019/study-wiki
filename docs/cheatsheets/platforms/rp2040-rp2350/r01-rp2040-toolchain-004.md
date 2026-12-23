---
title: "RP2040 工具链命令速查表：OpenOCD 调试（Adafruit Feather RP2040）"
description: "RP2040 工具链命令速查表：OpenOCD 调试；适用 Adafruit Feather RP2040 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：OpenOCD 调试（Adafruit Feather RP2040）

> **适用型号/版本**：RP2040（代表型号：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **OpenOCD 调试**：命令 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`；适用/版本：OpenOCD 0.12+ / Raspberry Pi 分支；说明：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电。
2. **MicroPython 包管理** — 执行 `mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`（MicroPython v1.24+/mpremote）；操作要点：mip 需网络/包源；离线环境可手动拷贝 .py 模块；执行前确认端口/目标/权限与环境变量。
3. **MicroPython 文件操作**：`mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；版本边界：mpremote 1.24+；备注：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；失败时先看首个 error/日志，不要反复盲目重试。
4. **UF2 转换**：命令 `picotool uf2 convert build/blink.elf build/blink.uf2`；适用/版本：picotool 2.x；说明：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
5. **CMake 清理重配** — 执行 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`（pico-sdk v2.1.x）；操作要点：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；执行前确认端口/目标/权限与环境变量。
6. **RISC-V 构建（RP2350）**：`cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；版本边界：pico-sdk v2.1.x / RISC-V GCC；备注：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择；失败时先看首个 error/日志，不要反复盲目重试。
7. **PlatformIO**：命令 `pio run -e pico -t upload && pio device monitor`；适用/版本：PlatformIO Core 6.x / platform-raspberrypi；说明：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
8. **获取 SDK/子模块** — 执行 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`（pico-sdk v2.1.x）；操作要点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；执行前确认端口/目标/权限与环境变量。
9. **Picotool 读写 Flash**：`picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；版本边界：picotool 2.x；备注：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；失败时先看首个 error/日志，不要反复盲目重试。
10. **Picotool 读取信息**：命令 `picotool info -a build/blink.elf`；适用/版本：picotool 2.x；说明：查看二进制段/大小/family ID/程序名；核对 RP2040/RP2350 目标。
11. **反汇编/查看符号** — 执行 `arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`（GNU Arm Embedded 13.x）；操作要点：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；执行前确认端口/目标/权限与环境变量。
12. **UF2 烧录（picotool）**：`picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：picotool 2.x；备注：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| OpenOCD 调试 | openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit" | OpenOCD 0.12+ / Raspberry Pi 分支 | SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电 |
| MicroPython 包管理 | mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset | MicroPython v1.24+/mpremote | mip 需网络/包源；离线环境可手动拷贝 .py 模块 |
| MicroPython 文件操作 | mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset | mpremote 1.24+ | 先刷 MicroPython；挂载设备需 umount；'mpremote run main.py' 快速测试 |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |
| RISC-V 构建（RP2350） | cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv | pico-sdk v2.1.x / RISC-V GCC | 需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# OpenOCD 调试 | OpenOCD 0.12+ / Raspberry Pi 分支
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"
# MicroPython 包管理 | MicroPython v1.24+/mpremote
mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset
# MicroPython 文件操作 | mpremote 1.24+
mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
# CMake 清理重配 | pico-sdk v2.1.x
rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico
```

## 使用与核验建议

排查 RP2040 的「OpenOCD 调试」问题时，先对照本表确认 Adafruit Feather RP2040 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电。
- 边界条件：mip 需网络/包源；离线环境可手动拷贝 .py 模块。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「OpenOCD 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「OpenOCD 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-019](./r01-rp2040-toolchain-019.md)

---

**上一篇**：[RP2040 工具链命令速查表：Picotool 强制复位运行（RP2040-Zero · R0](./r01-rp2040-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：CMake 配置（RP2040 (Raspberry Pi Pi](./r01-rp2040-toolchain-005.md)
