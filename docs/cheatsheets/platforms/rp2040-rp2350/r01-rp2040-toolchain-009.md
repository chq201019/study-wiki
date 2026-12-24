---
title: "RP2040 工具链命令速查表：复制到 RPI-RP2（RP2040 (Raspberry Pi Pico)）"
description: "RP2040 工具链命令速查表：复制到 RPI-RP2；适用 RP2040 (Raspberry Pi Pico) 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 工具链命令速查表：复制到 RPI-RP2（RP2040 (Raspberry Pi Pico)）

> **适用型号/版本**：RP2040（代表型号：RP2040 (Raspberry Pi Pico)）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 (Raspberry Pi Pico)（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复制到 RPI-RP2**：命令 `cp build/blink.uf2 /media/$USER/RPI-RP2/`；适用/版本：任意文件管理器；说明：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
2. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
3. **构建**：`cmake --build build -j`；版本边界：pico-sdk v2.1.x；备注：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；失败时先看首个 error/日志，不要反复盲目重试。
4. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
5. **检查链接内存映射** — 执行 `arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH|RAM' build/blink.elf.map | head`（GNU Arm Embedded 13.x）；操作要点：grep .map 路径按实际生成；查 Flash/RAM/栈使用；执行前确认端口/目标/权限与环境变量。
6. **RISC-V 构建（RP2350）**：`cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv`；版本边界：pico-sdk v2.1.x / RISC-V GCC；备注：需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择；失败时先看首个 error/日志，不要反复盲目重试。
7. **无线/蓝牙（Pico W/2 W）**：命令 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；适用/版本：pico-sdk v2.1.x；说明：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置。
8. **MicroPython 包管理** — 执行 `mpremote connect /dev/ttyACM0 mip install ssd1306 && mpremote connect /dev/ttyACM0 reset`（MicroPython v1.24+/mpremote）；操作要点：mip 需网络/包源；离线环境可手动拷贝 .py 模块；执行前确认端口/目标/权限与环境变量。
9. **MicroPython 文件操作**：`mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`；版本边界：mpremote 1.24+；备注：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看产物/信息**：命令 `picotool info -a build/blink.uf2`；适用/版本：picotool 2.x；说明：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷。
11. **获取 SDK/子模块** — 执行 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`（pico-sdk v2.1.x）；操作要点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH；执行前确认端口/目标/权限与环境变量。
12. **Picotool 读写 Flash**：`picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`；版本边界：picotool 2.x；备注：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 复制到 RPI-RP2 | cp build/blink.uf2 /media/\$USER/RPI-RP2/ | 任意文件管理器 | 按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小 |
| PlatformIO | pio run -e pico -t upload && pio device monitor | PlatformIO Core 6.x / platform-raspberrypi | platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传 |
| 构建 | cmake --build build -j | pico-sdk v2.1.x | 生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| 检查链接内存映射 | arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH\|RAM' build/blink.elf.map \| head | GNU Arm Embedded 13.x | grep .map 路径按实际生成；查 Flash/RAM/栈使用 |
| RISC-V 构建（RP2350） | cmake -B build-rv -G Ninja -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350-riscv && cmake --build build-rv | pico-sdk v2.1.x / RISC-V GCC | 需 riscv32 工具链；与 Arm 镜像分别构建；UF2 family ID/启动镜像选择 |

## 命令 / 代码片段

```bash
# RP2040 常用命令片段（按本表顺序执行）
# 复制到 RPI-RP2 | 任意文件管理器
cp build/blink.uf2 /media/$USER/RPI-RP2/
# PlatformIO | PlatformIO Core 6.x / platform-raspberrypi
pio run -e pico -t upload && pio device monitor
# 构建 | pico-sdk v2.1.x
cmake --build build -j
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 检查链接内存映射 | GNU Arm Embedded 13.x
arm-none-eabi-size -A build/blink.elf && grep -E 'FLASH|RAM' build/blink.elf.map | head
```

## 使用与核验建议

在 RP2040 (Raspberry Pi Pico) 上落实「复制到 RPI-RP2」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：按住 BOOTSEL 插 USB 出现 RPI-RP2 盘；拷贝完成后自动重启；容量不足查 UF2 大小。
- 边界条件：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「复制到 RPI-RP2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「复制到 RPI-RP2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rp2040-toolchain-005](./r01-rp2040-toolchain-005.md)

---

**上一篇**：[RP2040 工具链命令速查表：RISC-V 构建（RP2350）（Adafruit Feath](./r01-rp2040-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：MicroPython 包管理（Raspberry Pi Pic](./r01-rp2040-toolchain-010.md)
