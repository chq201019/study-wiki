---
title: "RP2040/RP2350 跨代工具链命令速查表：复制到 RPI-RP2（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代工具链命令速查表：复制到 RPI-RP2；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Raspberry Pi Pico vs Pico 2 / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040/RP2350 跨代工具链命令速查表：复制到 RPI-RP2（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复制到 RPI-RP2**：命令 `cp build/blink.uf2 /media/$USER/RPI-RP2/`；适用/版本：任意文件管理器；说明：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
2. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
3. **双目标构建对照**：`cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350`；版本边界：pico-sdk v2.1.x；备注：分别生成 RP2040/RP2350 固件；UF2 family ID 不同；回归测试；失败时先看首个 error/日志，不要反复盲目重试。
4. **UF2 烧录（picotool）**：命令 `picotool load -f build/blink.uf2 && picotool reboot -f -u`；适用/版本：picotool 2.x；说明：需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行。
5. **擦除 Flash** — 执行 `picotool erase -f && picotool reboot`（picotool 2.x）；操作要点：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
7. **无线/蓝牙（Pico W/2 W）**：命令 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；适用/版本：pico-sdk v2.1.x；说明：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置。
8. **Arduino-Pico 编译** — 执行 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`（arduino-pico 4.x）；操作要点：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；执行前确认端口/目标/权限与环境变量。
9. **PlatformIO**：`pio run -e pico -t upload && pio device monitor`；版本边界：PlatformIO Core 6.x / platform-raspberrypi；备注：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；失败时先看首个 error/日志，不要反复盲目重试。
10. **构建**：命令 `cmake --build build -j`；适用/版本：pico-sdk v2.1.x；说明：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map。
11. **MicroPython 版本/板卡** — 执行 `mpremote connect /dev/ttyACM0 exec "import sys; print(sys.implementation, sys.platform)"`（MicroPython v1.24+/v1.25+）；操作要点：确认固件版本/平台；RP2350 需支持版本；BOOTSEL/刷入对应 UF2；执行前确认端口/目标/权限与环境变量。
12. **probe-rs 运行**：`probe-rs run --chip RP2350 build/blink.elf`；版本边界：probe-rs 0.26+；备注：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| 双目标构建对照 | cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350 | pico-sdk v2.1.x | 分别生成 RP2040/RP2350 固件；UF2 family ID 不同；回归测试 |
| UF2 烧录（picotool） | picotool load -f build/blink.uf2 && picotool reboot -f -u | picotool 2.x | 需进入 BOOTSEL/USB 引导；load -f 强制；reboot -u 运行 |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |

## 命令 / 代码片段

```bash
# RP2040/RP2350 跨代 常用命令片段（按本表顺序执行）
# 复制到 RPI-RP2 | 任意文件管理器
cp build/blink.uf2 /media/$USER/RPI-RP2/
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
# 双目标构建对照 | pico-sdk v2.1.x
cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350
# UF2 烧录（picotool） | picotool 2.x
picotool load -f build/blink.uf2 && picotool reboot -f -u
# 擦除 Flash | picotool 2.x
picotool erase -f && picotool reboot
```

## 使用与核验建议

排查 RP2040/RP2350 跨代的「复制到 RPI-RP2」问题时，先对照本表确认 Raspberry Pi Pico vs Pico 2 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
- 边界条件：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「复制到 RPI-RP2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「复制到 RPI-RP2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-rp2350-cross-toolchain-006](./r01-rp2040-rp2350-cross-toolchain-006.md)

---

**上一篇**：[RP2040/RP2350 跨代工具链命令速查表：获取 SDK/子模块（Pico W vs P](./r01-rp2040-rp2350-cross-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP23](./r01-rp2040-rp2350-cross-toolchain-005.md)
