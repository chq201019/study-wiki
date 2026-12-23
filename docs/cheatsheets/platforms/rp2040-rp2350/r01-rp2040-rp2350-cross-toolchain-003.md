---
title: "RP2040/RP2350 跨代工具链命令速查表：获取 SDK/子模块（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代工具链命令速查表：获取 SDK/子模块；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代工具链命令速查表：获取 SDK/子模块（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：工具链命令（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **获取 SDK/子模块**：命令 `git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；适用/版本：pico-sdk v2.1.x；说明：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH。
2. **擦除 Flash** — 执行 `picotool erase -f && picotool reboot`（picotool 2.x）；操作要点：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片；执行前确认端口/目标/权限与环境变量。
3. **反汇编/查看符号**：`arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail`；版本边界：GNU Arm Embedded 13.x；备注：调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具；失败时先看首个 error/日志，不要反复盲目重试。
4. **CMake 配置**：命令 `cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350`；适用/版本：pico-sdk v2.1.x / CMake 3.25+；说明：PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv。
5. **Picotool 读写 Flash** — 执行 `picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin`（picotool 2.x）；操作要点：读取/写入 Flash 偏移与大小需按链接脚本；备份固件；执行前确认端口/目标/权限与环境变量。
6. **查看产物/信息**：`picotool info -a build/blink.uf2`；版本边界：picotool 2.x；备注：查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷；失败时先看首个 error/日志，不要反复盲目重试。
7. **MicroPython REPL**：命令 `mpremote connect /dev/ttyACM0 repl`；适用/版本：MicroPython v1.24.x/v1.25.x；说明：首次刷 MicroPython UF2；BOOTSEL；设备节点权限 dialout。
8. **MicroPython 文件操作** — 执行 `mpremote connect /dev/ttyACM0 cp main.py : && mpremote connect /dev/ttyACM0 reset`（mpremote 1.24+）；操作要点：先刷 MicroPython；挂载设备需 umount；`mpremote run main.py` 快速测试；执行前确认端口/目标/权限与环境变量。
9. **构建**：`cmake --build build -j`；版本边界：pico-sdk v2.1.x；备注：生成 .elf/.uf2/.bin/.hex；检查 link 脚本与内存占用；Flash/RAM 超限看 .map；失败时先看首个 error/日志，不要反复盲目重试。
10. **无线/蓝牙（Pico W/2 W）**：命令 `cmake -B build -DPICO_BOARD=pico_w -DPICO_CYW43_SUPPORTED=1 && cmake --build build`；适用/版本：pico-sdk v2.1.x；说明：需要 cyw43 固件/tinyusb；LED 通过 CYW43 控制；网络示例/配置。
11. **PlatformIO** — 执行 `pio run -e pico -t upload && pio device monitor`（PlatformIO Core 6.x / platform-raspberrypi）；操作要点：platformio.ini 配置 board = pico / pico2 / rpipicow；UF2/OpenOCD 上传；执行前确认端口/目标/权限与环境变量。
12. **Arduino-Pico 编译**：`arduino-cli core install rp2040:rp2040 && arduino-cli compile --fqbn rp2040:rp2040:rpipico .`；版本边界：arduino-pico 4.x；备注：板型（rpipico/rpipicow/rpipico2）；库依赖；UF2 自动复制；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 获取 SDK/子模块 | git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init | pico-sdk v2.1.x | 必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH |
| 擦除 Flash | picotool erase -f && picotool reboot | picotool 2.x | 清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片 |
| 反汇编/查看符号 | arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf \| tail | GNU Arm Embedded 13.x | 调试 HardFault/崩溃；查看函数/全局变量大小；RP2350 RISC-V 用 riscv32 工具 |
| CMake 配置 | cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350 | pico-sdk v2.1.x / CMake 3.25+ | PICO_BOARD 按板卡（pico/pico_w/pico2/pico2_w）；RP2350 可设 PICO_PLATFORM=rp2350-arm-s 或 rp2350-riscv |
| Picotool 读写 Flash | picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin | picotool 2.x | 读取/写入 Flash 偏移与大小需按链接脚本；备份固件 |
| 查看产物/信息 | picotool info -a build/blink.uf2 | picotool 2.x | 查看 UF2 family ID、程序名、二进制大小；family ID 不匹配会拒刷 |

## 命令 / 代码片段

```bash
# RP2040/RP2350 跨代 常用命令片段（按本表顺序执行）
# 获取 SDK/子模块 | pico-sdk v2.1.x
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# 擦除 Flash | picotool 2.x
picotool erase -f && picotool reboot
# 反汇编/查看符号 | GNU Arm Embedded 13.x
arm-none-eabi-objdump -d build/blink.elf > blink.asm && arm-none-eabi-nm --size-sort -S build/blink.elf | tail
# CMake 配置 | pico-sdk v2.1.x / CMake 3.25+
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350
# Picotool 读写 Flash | picotool 2.x
picotool save -r 0x10000000 0x200000 firmware.bin && picotool load -v firmware.bin
```

## 使用与核验建议

用于 RP2040/RP2350 跨代项目评审时，可按「获取 SDK/子模块」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Pico W vs Pico 2 W 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：必须初始化 tinyusb/pico-sdk 子模块；导报 PICO_SDK_PATH。
- 边界条件：清空外部 QSPI Flash；之后需重新烧录 UF2/ELF；确认目标芯片。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「获取 SDK/子模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「获取 SDK/子模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RP2040/RP2350 跨代工具链命令速查表：查看产物/信息（RP2040 vs RP23](./r01-rp2040-rp2350-cross-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代工具链命令速查表：复制到 RPI-RP2（Raspberry](./r01-rp2040-rp2350-cross-toolchain-004.md)
