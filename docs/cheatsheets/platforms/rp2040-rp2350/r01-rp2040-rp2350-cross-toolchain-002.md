---
title: "RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代工具链命令速查表：查看产物/信息；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
2. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
3. **CMake 配置**：`cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`；版本边界：pico-sdk v2.1.x / CMake 3.25+；备注：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；失败时先看首个 error/日志，不要反复盲目重试。
4. **Picotool 读写 Flash**：命令 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；适用/版本：picotool 2.x；说明：读取/写入 Flash 偏移与大小需按链接脚本；备份固件。
5. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
6. **复制到 RPI-RP2**：`cp build/blink.uf2 /media/$USER/RPI-RP2/`；版本边界：任意文件管理器；备注：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；失败时先看首个 error/日志，不要反复盲目重试。
7. **UF2 烧录（picotool）**：命令 `picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：picotool 2.x；说明：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行。
8. **构建** — 执行 `cmake --build build -j`（pico-sdk v2.1.x）；操作要点：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **UF2 转换**：命令 `picotool uf2 convert build/blink.elf build/blink.uf2`；适用/版本：picotool 2.x；说明：需要正确 family ID；也可用 elf2uf2-rs；检查输出提示。
11. **CMake 清理重配** — 执行 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`（pico-sdk v2.1.x）；操作要点：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰；执行前确认端口/目标/权限与环境变量。
12. **获取 SDK/子模块**：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；版本边界：pico-sdk v2.1.x；备注：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |

## 命令 / 代码片段

```bash
# RP2040/RP2350 跨代 常用命令片段（按本表顺序执行）
# 查看产物/信息 | picotool 2.x
picotool info -a build/blink.uf2
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
```

## 使用与核验建议

本页聚焦 RP2040/RP2350 跨代的「查看产物/信息」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 RP2040 vs RP2350A/B 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
- 边界条件：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「查看产物/信息」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看产物/信息」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-rp2040-rp2350-cross-toolchain-001](./r01-rp2040-rp2350-cross-toolchain-001.md)

---

**上一篇**：[RP2040/RP2350 跨代工具链命令速查表：MicroPython 版本/板卡（Rasp](./r01-rp2040-rp2350-cross-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代工具链命令速查表：获取 SDK/子模块（Pico W vs P](./r01-rp2040-rp2350-cross-toolchain-003.md)
