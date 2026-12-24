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
2. **复制到 RPI-RP2** — 执行 `cp build/blink.uf2 /media/$USER/RPI-RP2/`（任意文件管理器）；操作要点：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；执行前确认端口/目标/权限与环境变量。
3. **反汇编/查看符号**：`arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；版本边界：GNU Arm Embedded 13.x；备注：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；失败时先看首个 error/日志，不要反复盲目重试。
4. **Picotool 读写 Flash**：命令 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；适用/版本：picotool 2.x；说明：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
5. **无线/蓝牙（Pico W/2 W）** — 执行 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`（pico-sdk v2.1.x）；操作要点：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；执行前确认端口/目标/权限与环境变量。
6. **CMake 清理重配**：`rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；版本边界：pico-sdk v2.1.x；备注：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；失败时先看首个 error/日志，不要反复盲目重试。
7. **UF2 烧录（picotool）**：命令 `picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：picotool 2.x；说明：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行。
8. **CMake 配置** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`（pico-sdk v2.1.x / CMake 3.25+）；操作要点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；执行前确认端口/目标/权限与环境变量。
9. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。
10. **MicroPython REPL**：命令 `mpremote connect /dev/ttyACM0 repl`；适用/版本：MicroPython v1.24.x/v1.25.x；说明：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
11. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
12. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| probe-rs 运行 | probe-rs run --chip RP2040 build/blink.elf | probe-rs 0.26+ | CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名 |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| 无线/蓝牙（Pico W/2 W） | cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build | pico-sdk v2.1.x | 需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置 |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip RP2040 build/blink.elf
# 复制到 RPI-RP2 | 任意文件管理器
cp build/blink.uf2 /media/$USER/RPI-RP2/
# 反汇编/查看符号 | GNU Arm Embedded 13.x
arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# 无线/蓝牙（Pico W/2 W） | pico-sdk v2.1.x
cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040「probe-rs 运行」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2040 (Raspberry Pi Pico) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
- 边界条件：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-014](./r01-rp2040-toolchain-014.md)

---

**上一篇**：[RP2040 工具链命令速查表：CMake 配置（Adafruit Feather RP2040](./r01-rp2040-toolchain-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：CMake 配置（Raspberry Pi Pico W · R](./r01-rp2040-toolchain-014.md)
