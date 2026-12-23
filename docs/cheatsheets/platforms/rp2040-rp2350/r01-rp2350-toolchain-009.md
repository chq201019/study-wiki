---
title: "RP2350 工具链命令速查表：查看产物/信息（RP2350A (Raspberry Pi Pico 2)）"
description: "RP2350 工具链命令速查表：查看产物/信息；适用 RP2350A (Raspberry Pi Pico 2) 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2350 工具链命令速查表：查看产物/信息（RP2350A (Raspberry Pi Pico 2)）

> **适用型号/版本**：RP2350（代表型号：RP2350A (Raspberry Pi Pico 2)）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350A (Raspberry Pi Pico 2)（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
2. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
3. **擦除 Flash**：`picotool erase -f && picotool reboot`；版本边界：picotool 2.x；备注：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片；失败时先看首个 error/日志，不要反复盲目重试。
4. **UF2 转换**：命令 `picotool uf2 convert build/blink.elf build/blink.uf2`；适用/版本：picotool 2.x；说明：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
5. **获取 SDK/子模块** — 执行 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`（pico-sdk v2.1.x）；操作要点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；执行前确认端口/目标/权限与环境变量。
6. **无线/蓝牙（Pico W/2 W）**：`cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；版本边界：pico-sdk v2.1.x；备注：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置；失败时先看首个 error/日志，不要反复盲目重试。
7. **PlatformIO**：命令 `pio run -e pico -t upload && pio device monitor`；适用/版本：PlatformIO Core 6.x / platform-raspberrypi；说明：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
8. **probe-rs 运行** — 执行 `probe-rs run --chip RP2350 build/blink.elf`（probe-rs 0.26+）；操作要点：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；执行前确认端口/目标/权限与环境变量。
9. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。
10. **MicroPython 文件操作**：命令 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；适用/版本：mpremote 1.24+；说明：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试。
11. **Picotool 读写 Flash** — 执行 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`（picotool 2.x）；操作要点：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；执行前确认端口/目标/权限与环境变量。
12. **工具链检查**：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；版本边界：pico-sdk v2.1.x / GCC 13.x；备注：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |
| UF2 转换 | picotool uf2 convert build/blink.elf build/blink.uf2 | picotool 2.x | 需要正确 family ID；也可用 elf2uf2-rs；检查输出提示 |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |
| 无线/蓝牙（Pico W/2 W） | cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build | pico-sdk v2.1.x | 需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置 |

## 命令 / 代码片段

```bash
# RP2350 常用命令片段（按本表顺序执行）
# 查看产物/信息 | picotool 2.x
picotool info -a build/blink.uf2
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
# 擦除 Flash | picotool 2.x
picotool erase -f && picotool reboot
# UF2 转换 | picotool 2.x
picotool uf2 convert build/blink.elf build/blink.uf2
# 获取 SDK/子模块 | pico-sdk v2.1.x
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2350「查看产物/信息」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 RP2350A (Raspberry Pi Pico 2) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
- 边界条件：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「查看产物/信息」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看产物/信息」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2350-toolchain-008](./r01-rp2350-toolchain-008.md)

---

**上一篇**：[RP2350 工具链命令速查表：工具链检查（RP2350-Zero）](./r01-rp2350-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 工具链命令速查表：CMake 配置（Raspberry Pi Pico 2 W](./r01-rp2350-toolchain-010.md)
