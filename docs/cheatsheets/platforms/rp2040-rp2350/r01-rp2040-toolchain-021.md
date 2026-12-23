---
title: "RP2040 工具链命令速查表：probe-rs 运行（RP2040 (Raspberry Pi Pico)）"
description: "RP2040 工具链命令速查表：probe-rs 运行；适用 RP2040 (Raspberry Pi Pico) 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：probe-rs 运行（RP2040 (Raspberry Pi Pico)）

> **适用型号/版本**：RP2040（代表型号：RP2040 (Raspberry Pi Pico)）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 (Raspberry Pi Pico)（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **probe-rs 运行**：命令 `probe-rs run --chip RP2040 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
2. **RISC-V 构建（RP2350）** — 执行 `cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`（pico-sdk v2.1.x / RISC-V GCC）；操作要点：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择；执行前确认端口/目标/权限与环境变量。
3. **MicroPython 包管理**：`mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`；版本边界：MicroPython v1.24+/mpremote；备注：mip 需网络/包源；离线环境可手动拷贝 .py 模块；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
5. **Arduino-Pico 编译** — 执行 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`（arduino-pico 4.x）；操作要点：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；执行前确认端口/目标/权限与环境变量。
6. **UF2 烧录（picotool）**：`picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：picotool 2.x；备注：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；失败时先看首个 error/日志，不要反复盲目重试。
7. **CMake 清理重配**：命令 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；适用/版本：pico-sdk v2.1.x；说明：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰。
8. **无线/蓝牙（Pico W/2 W）** — 执行 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`（pico-sdk v2.1.x）；操作要点：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；执行前确认端口/目标/权限与环境变量。
9. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
11. **OpenOCD 调试** — 执行 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program build/blink.elf verify reset exit"`（OpenOCD 0.12+ / Raspberry Pi 分支）；操作要点：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；执行前确认端口/目标/权限与环境变量。
12. **Picotool 读写 Flash**：`picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；版本边界：picotool 2.x；备注：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| probe-rs 运行 | probe-rs run --chip RP2040 build/blink.elf | probe-rs 0.26+ | CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名 |
| RISC-V 构建（RP2350） | cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv | pico-sdk v2.1.x / RISC-V GCC | 需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择 |
| MicroPython 包管理 | mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset | MicroPython v1.24+/mpremote | mip 需网络/包源；离线环境可手动拷贝 .py 模块 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| Arduino-Pico 编译 | arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico . | arduino-pico 4.x | 板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制 |
| UF2 烧录（picotool） | picotool load -f build/blink.uf2 && picotool reboot -f -u | picotool 2.x | 需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip RP2040 build/blink.elf
# RISC-V 构建（RP2350） | pico-sdk v2.1.x / RISC-V GCC
cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv
# MicroPython 包管理 | MicroPython v1.24+/mpremote
mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# Arduino-Pico 编译 | arduino-pico 4.x
arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040「probe-rs 运行」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2040 (Raspberry Pi Pico) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
- 边界条件：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「probe-rs 运行」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「probe-rs 运行」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-006](./r01-rp2040-toolchain-006.md)

---

**上一篇**：[RP2040 工具链命令速查表：Picotool 读取信息（Adafruit Feather R](./r01-rp2040-toolchain-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：查看产物/信息（Raspberry Pi Pico W · R0](./r01-rp2040-toolchain-022.md)
