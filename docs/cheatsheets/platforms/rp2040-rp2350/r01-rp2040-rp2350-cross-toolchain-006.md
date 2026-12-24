---
title: "RP2040/RP2350 跨代工具链命令速查表：CMake 清理重配（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代工具链命令速查表：CMake 清理重配；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Pico W vs Pico 2 W / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RP2040/RP2350 跨代工具链命令速查表：CMake 清理重配（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CMake 清理重配**：命令 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；适用/版本：pico-sdk v2.1.x；说明：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰。
2. **MicroPython REPL** — 执行 `mpremote connect /dev/ttyACM0 repl`（MicroPython v1.24.x/v1.25.x）；操作要点：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；执行前确认端口/目标/权限与环境变量。
3. **复制到 RPI-RP2**：`cp build/blink.uf2 /media/$USER/RPI-RP2/`；版本边界：任意文件管理器；备注：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；失败时先看首个 error/日志，不要反复盲目重试。
4. **双目标构建对照**：命令 `cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350`；适用/版本：pico-sdk v2.1.x；说明：分别生成 RP2040/RP2350 固件；UF2 family ID 不同；回归测试。
5. **查看产物/信息** — 执行 `picotool info -a build/blink.uf2`（picotool 2.x）；操作要点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；执行前确认端口/目标/权限与环境变量。
6. **picotool 检查 family**：`picotool info -a build-2040/blink.uf2 && picotool info -a build-2350/blink.uf2`；版本边界：picotool 2.x；备注：对比 family ID/程序名/架构；确认烧录目标；失败时先看首个 error/日志，不要反复盲目重试。
7. **工具链检查**：命令 `arm-none-eabi-gcc --version && cmake --version && ninja --version`；适用/版本：pico-sdk v2.1.x / GCC 13.x；说明：使用 Arm GCC；RP2350 RISC-V 模式需要 riscv32-unknown-elf 工具链。
8. **MicroPython 文件操作** — 执行 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`（mpremote 1.24+）；操作要点：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD 调试**：`openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg -c "program build/blink.elf verify reset exit"`；版本边界：OpenOCD 0.12+ / Raspberry Pi 分支；备注：SWD 3 针（SWCLK/GND/SWDIO）；调试排针/探针供电；目标板供电；失败时先看首个 error/日志，不要反复盲目重试。
10. **构建**：命令 `cmake --build build -j`；适用/版本：pico-sdk v2.1.x；说明：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map。
11. **CMake 配置** — 执行 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`（pico-sdk v2.1.x / CMake 3.25+）；操作要点：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv；执行前确认端口/目标/权限与环境变量。
12. **probe-rs 运行**：`probe-rs run --chip RP2350 build/blink.elf`；版本边界：probe-rs 0.26+；备注：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CMake 清理重配 | rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico | pico-sdk v2.1.x | 切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |
| 双目标构建对照 | cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350 | pico-sdk v2.1.x | 分别生成 RP2040/RP2350 固件；UF2 family ID 不同；回归测试 |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |
| picotool 检查 family | picotool info -a build-2040/blink.uf2 && picotool info -a build-2350/blink.uf2 | picotool 2.x | 对比 family ID/程序名/架构；确认烧录目标 |

## 命令 / 代码片段

```bash
# RP2040/RP2350 跨代 常用命令片段（按本表顺序执行）
# CMake 清理重配 | pico-sdk v2.1.x
rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico
# MicroPython REPL | MicroPython v1.24.x/v1.25.x
mpremote connect /dev/ttyACM0 repl
# 复制到 RPI-RP2 | 任意文件管理器
cp build/blink.uf2 /media/$USER/RPI-RP2/
# 双目标构建对照 | pico-sdk v2.1.x
cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350
# 查看产物/信息 | picotool 2.x
picotool info -a build/blink.uf2
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RP2040/RP2350 跨代的「CMake 清理重配」往往牵涉时钟、复用与电平三处约束，Pico W vs Pico 2 W 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰。
- 边界条件：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「CMake 清理重配」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CMake 清理重配」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-rp2350-cross-toolchain-004](./r01-rp2040-rp2350-cross-toolchain-004.md)

---

**上一篇**：[RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP23](./r01-rp2040-rp2350-cross-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动（Raspb](./r01-rp2040-rp2350-cross-wiring-001.md)
