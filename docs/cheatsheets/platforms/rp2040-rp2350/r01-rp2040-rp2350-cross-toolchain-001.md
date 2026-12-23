---
title: "RP2040/RP2350 跨代工具链命令速查表：MicroPython 版本/板卡（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代工具链命令速查表：MicroPython 版本/板卡；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代工具链命令速查表：MicroPython 版本/板卡（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MicroPython 版本/板卡**：命令 `mpremote connect /dev/ttyACM0 exec "import sys; print(sys.implementation, sys.platform)"`；适用/版本：MicroPython v1.24+/v1.25+；说明：确认固件版本/平台；RP2350 需支持版本；BOOTSEL/刷入对应 UF2。
2. **查看产物/信息** — 执行 `picotool info -a build/blink.uf2`（picotool 2.x）；操作要点：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；执行前确认端口/目标/权限与环境变量。
3. **Picotool 读写 Flash**：`picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；版本边界：picotool 2.x；备注：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q。
5. **MicroPython 文件操作** — 执行 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`（mpremote 1.24+）；操作要点：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；执行前确认端口/目标/权限与环境变量。
6. **MicroPython REPL**：`mpremote connect /dev/ttyACM0 repl`；版本边界：MicroPython v1.24.x/v1.25.x；备注：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建**：命令 `cmake --build build -j`；适用/版本：pico-sdk v2.1.x；说明：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map。
8. **双目标构建对照** — 执行 `cmake -B build-2040 -G Ninja -DPICO_BOARD=pico && cmake -B build-2350 -G Ninja -DPICO_BOARD=pico2 && cmake --build build-2040 && cmake --build build-2350`（pico-sdk v2.1.x）；操作要点：分别生成 RP2040/RP2350 固件；UF2 family ID 不同；回归测试；执行前确认端口/目标/权限与环境变量。
9. **probe-rs 运行**：`probe-rs run --chip RP2350 build/blink.elf`；版本边界：probe-rs 0.26+；备注：CMSIS-DAP/J-Link 支持；RP2350 多架构镜像需选对基址/芯片名；失败时先看首个 error/日志，不要反复盲目重试。
10. **CMake 清理重配**：命令 `rm -rf build && cmake -B build -G Ninja -DPICO_BOARD=pico`；适用/版本：pico-sdk v2.1.x；说明：切换 RP2040/RP2350/PICO_BOARD 后需彻底重新配置；缓存错误易困扰。
11. **Arduino-Pico 编译** — 执行 `arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`（arduino-pico 4.x）；操作要点：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；执行前确认端口/目标/权限与环境变量。
12. **复制到 RPI-RP2**：`cp build/blink.uf2 /media/$USER/RPI-RP2/`；版本边界：任意文件管理器；备注：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| MicroPython 版本/板卡 | mpremote connect /dev/ttyACM0 exec "import sys; print(sys.implementation, sys.platform)" | MicroPython v1.24+/v1.25+ | 确认固件版本/平台；RP2350 需支持版本；BOOTSEL/刷入对应 UF2 |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | USB Serial 与 REPL 可能共用；Pico SDK stdio_usb_init 输出；退出 Ctrl+A Ctrl+Q |
| MicroPython 文件操作 | mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset | mpremote 1.24+ | 先刷 MicroPython；挂载设备需 umount；'mpremote run main.py' 快速测试 |
| MicroPython REPL | mpremote connect /dev/ttyACM0 repl | MicroPython v1.24.x/v1.25.x | 首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout |

## 命令 / 代码片段

```bash
# RP2040/RP2350 跨代 常用命令片段（按本表顺序执行）
# MicroPython 版本/板卡 | MicroPython v1.24+/v1.25+
mpremote connect /dev/ttyACM0 exec "import sys; print(sys.implementation, sys.platform)"
# 查看产物/信息 | picotool 2.x
picotool info -a build/blink.uf2
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# MicroPython 文件操作 | mpremote 1.24+
mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset
```

## 使用与核验建议

在 Raspberry Pi Pico vs Pico 2 上落实「MicroPython 版本/板卡」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：确认固件版本/平台；RP2350 需支持版本；BOOTSEL/刷入对应 UF2。
- 边界条件：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「MicroPython 版本/板卡」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MicroPython 版本/板卡」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-rp2350-cross-toolchain-005](./r01-rp2040-rp2350-cross-toolchain-005.md)

---

**上一篇**：[RP2040/RP2350 跨代移植/验证速查表：从 RP2040 迁到 RP2350：UAR](./r01-rp2040-rp2350-cross-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP23](./r01-rp2040-rp2350-cross-toolchain-002.md)
