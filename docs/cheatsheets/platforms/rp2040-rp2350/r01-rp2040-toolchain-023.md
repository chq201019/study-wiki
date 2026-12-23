---
title: "RP2040 工具链命令速查表：Picotool 读写 Flash（RP2040-Zero）"
description: "RP2040 工具链命令速查表：Picotool 读写 Flash；适用 RP2040-Zero 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：Picotool 读写 Flash（RP2040-Zero）

> **适用型号/版本**：RP2040（代表型号：RP2040-Zero）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040-Zero（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Picotool 读写 Flash**：命令 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；适用/版本：picotool 2.x；说明：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
2. **获取 SDK/子模块** — 执行 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`（pico-sdk v2.1.x）；操作要点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **probe-rs 运行**：命令 `probe-rs run --chip RP2040 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
5. **Arduino-Pico 编译** — 执行 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`（arduino-pico 4.x）；操作要点：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；执行前确认端口/目标/权限与环境变量。
6. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
7. **MicroPython 文件操作**：命令 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；适用/版本：mpremote 1.24+；说明：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试。
8. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
9. **复制到 RPI-RP2**：`cp build/blink.uf2 /media/$USER/RPI-RP2/`；版本边界：任意文件管理器；备注：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
11. **工具链检查** — 执行 `arm-none-eabi-gcc --version && cmake --version && ninja --version`（pico-sdk v2.1.x / GCC 13.x）；操作要点：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链；执行前确认端口/目标/权限与环境变量。
12. **UF2 烧录（picotool）**：`picotool load -f build/blink.uf2 && picotool reboot -f -u`；版本边界：picotool 2.x；备注：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| probe-rs 运行 | probe-rs run --chip RP2040 build/blink.elf | probe-rs 0.26+ | CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名 |
| Arduino-Pico 编译 | arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico . | arduino-pico 4.x | 板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# 获取 SDK/子模块 | pico-sdk v2.1.x
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip RP2040 build/blink.elf
# Arduino-Pico 编译 | arduino-pico 4.x
arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .
```

## 使用与核验建议

本表用于 RP2040 的「Picotool 读写 Flash」核对：先确认供电/共地与 RP2040-Zero 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
- 边界条件：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「Picotool 读写 Flash」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Picotool 读写 Flash」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-010](./r01-rp2040-toolchain-010.md)

---

**上一篇**：[RP2040 工具链命令速查表：查看产物/信息（Raspberry Pi Pico W · R0](./r01-rp2040-toolchain-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：工具链检查（Adafruit Feather RP2040](./r01-rp2040-toolchain-024.md)
