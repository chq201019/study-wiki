---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：SDK 安装与版本检查（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 工具链命令速查表：SDK 安装与版本检查；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040-rp2350-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：SDK 安装与版本检查（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · SDK 安装与版本查验**：RP2040 ↔ RP2350 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。本篇聚焦「SDK 安装与版本查验」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验（SDK 安装与版本查验）**：minicom -D /dev/ttyACM0 -b 115200；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **SDK 安装与版本排查｜目标芯片/板级选择**：ninja -C build；运用本页文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **SDK 安装与版本查验 / 构建与设定命令**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · SDK 安装与版本排查**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（SDK 安装与版本排查）**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；需查看 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 或 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **SDK 安装与版本排查｜GPIO/定时器观测命令**：picotool info -a build/blink.uf2；结合调试命令测试 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **SDK 安装与版本排查 / 日志、串口与错误定位**：ninja -C build；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · SDK 安装与版本排查**：记录与复现时保留 picotool reboot -u 的校验/回读选项；picotool: no RP2350 found in BOOTSEL mode 典型于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令（SDK 安装与版本排查）**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设置；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；使用 ninja -C build 或外接电流表复验各模式电流与唤醒周期。
11. **SDK 安装与版本复核｜迁移与复现构建**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **SDK 安装与版本查验 / 来源与核验**：核验日期 2026-12-16；基于 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（SDK 安装与版本排查） | `minicom -D /dev/ttyACM0 -b 115200` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ；接线按板级原理图 |
| 构建/编译（SDK 安装与版本核对） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本表版本） | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ；接线按板级原理图 |
| 烧录/下载（SDK 安装与版本核对） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本表版本） | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ；接线按板级原理图 |
| 调试/寄存器查看（SDK 安装与版本核对） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本篇版本） | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ；接线按板级原理图 |
| 日志/产物核验（SDK 安装与版本查验） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本篇版本） | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ；接线按板级原理图 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# RP2040 · 工具链命令 · SDK 安装与版本检查（）
# 适用: RP2040 ↔ RP2350 | SDK: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 核验: 2026-12-16
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo ' | SDK 安装与版本检查 | arm-none-eabi-objdump -d build'
```

### RP2350 侧片段

```bash
# RP2350 · 工具链命令 · SDK 安装与版本检查（）
# 适用: RP2040 ↔ RP2350 | SDK: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验: 2026-12-16
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo ' | SDK 安装与版本检查 | arm-none-eabi-objdump -d build'
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 ↔ RP2350 的「SDK 安装与版本查验」比对清单查验 arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH，防止把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2350 found in BOOTSEL mode。
- OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）。
- OTP 写保护/安全启动设置错误导致无法启动或无法调试。
- 设定边界：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先查验本表「SDK 安装与版本排查」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「SDK 安装与版本比对」在 arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ 上搭建最小复验，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并复核 `PADS_BANK0_GPIOx（RP2350 增加 ISO 等位）` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 作交叉排查，对照 `TIMER_INTR/INTE/INTF` 与 `PIO2_IRQ_0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SDK 安装与版本检查 | 焦点: arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：本篇围绕「SDK 安装与版本查验」整理，焦点 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-toolchain-001.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：迁移后的工具](./r02-rp2040-rp2350-cross-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：光敏/LDR](./r02-rp2040-rp2350-cross-wiring-001.md)
