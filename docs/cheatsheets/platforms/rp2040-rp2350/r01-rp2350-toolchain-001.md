---
title: "RP2350 工具链命令速查表：Picotool 读写 Flash（RP2350A (Raspberry Pi Pico 2)）"
description: "RP2350 工具链命令速查表：Picotool 读写 Flash；适用 RP2350A (Raspberry Pi Pico 2) 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2350A (Raspberry Pi Pico 2) / pico-sdk v2.1.x+ / MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security"
  - "Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）"
  - "Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)"
  - "RP2350 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2350 工具链命令速查表：Picotool 读写 Flash（RP2350A (Raspberry Pi Pico 2)）

> **适用型号/版本**：RP2350（代表型号：RP2350A (Raspberry Pi Pico 2)）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350A (Raspberry Pi Pico 2)（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Picotool 读写 Flash**：命令 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；适用/版本：picotool 2.x；说明：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
2. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **擦除 Flash**：命令 `picotool erase -f && picotool reboot`；适用/版本：picotool 2.x；说明：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片。
5. **UF2 转换** — 执行 `picotool uf2 convert build/blink.elf build/blink.uf2`（picotool 2.x）；操作要点：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示；执行前确认端口/目标/权限与环境变量。
6. **反汇编/查看符号**：`arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；版本边界：GNU Arm Embedded 13.x；备注：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；失败时先看首个 error/日志，不要反复盲目重试。
7. **无线/蓝牙（Pico W/2 W）**：命令 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；适用/版本：pico-sdk v2.1.x；说明：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置。
8. **CMake 配置** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`（pico-sdk v2.1.x / CMake 3.25+）；操作要点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；执行前确认端口/目标/权限与环境变量。
9. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
10. **probe-rs 运行**：命令 `probe-rs run --chip RP2350 build/blink.elf`；适用/版本：probe-rs 0.26+；说明：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名。
11. **UF2 烧录（picotool）** — 执行 `picotool load -f build/blink.uf2 && picotool reboot -f -u`（picotool 2.x）；操作要点：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行；执行前确认端口/目标/权限与环境变量。
12. **工具链检查**：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；版本边界：pico-sdk v2.1.x / GCC 13.x；备注：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |

## 命令 / 代码片段

```bash
# RP2350 常用命令片段（按本表顺序执行）
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# 擦除 Flash | picotool 2.x
picotool erase -f && picotool reboot
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2350「Picotool 读写 Flash」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2350A (Raspberry Pi Pico 2) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
- 边界条件：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「Picotool 读写 Flash」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Picotool 读写 Flash」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：ADC/PWM 模拟外设（](./r01-rp2350-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：擦除 Flash（Raspberry Pi Pico 2 W](./r01-rp2350-toolchain-002.md)
