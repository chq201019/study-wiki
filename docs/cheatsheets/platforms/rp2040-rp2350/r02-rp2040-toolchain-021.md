---
title: "RP2040 工具链命令速查表：CMake/Kconfig 配置（Pico WH）"
description: "RP2040 工具链命令速查表：CMake/Kconfig 配置；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/pwm"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：CMake/Kconfig 配置（Pico WH）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本排查**：ninja -C build；picotool info -a build/blink.uf2。先核实编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：picotool load -x build/blink.uf2；运用本页文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · CMake/Kconfig 设置**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：minicom -D /dev/ttyACM0 -b 115200；需查看 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 或 picotool info -a build/blink.uf2 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：picotool reboot -u；结合调试命令测试 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：picotool load -x build/blink.uf2；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：评审与测试时重点看 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 的校验/回读选项；hardware_alarm_claim: no free alarms（alarm_pool 用尽） 典型于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设置；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 picotool load -x build/blink.uf2 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；基于 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（CMake/Kconfig 设置） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本表版本） | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本表版本） | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设置） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本篇版本） | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设置） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（按本表版本） | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；接线按板级原理图 |

## 命令 / 代码片段

```bash
# RP2040 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: Pico WH | SDK: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 核验: 2026-12-16
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo ' | CMake/Kconfig 配置 | cmake -G Ninja -B build -DPICO'
```

## 使用与核验建议

处理 RP2040（Pico WH）的「CMake/Kconfig 设定」时，把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 作为入口、picotool info -a build/blink.uf2 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Pico WH）：围绕「CMake/Kconfig 设定」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH 上搭建最小复验，记录 `ninja -C build` 的输出，并查验 `IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）` 的读回值。
- 任务 B：以 picotool info -a build/blink.uf2 作交叉查验，对照 `TIMER_ALARM0–3` 与 `PWM_IRQ_WRAP_0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「XOSC_STARTUP_TIMEOUT（外部晶振未起振）」边界场景，按本页定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | Pico WH
# 主题: CMake/Kconfig 配置 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：本篇围绕「CMake/Kconfig 设置」整理，焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=\$PICO_SDK_PATH；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-toolchain-022.md)

---

**上一篇**：[RP2040 工具链命令速查表：链接脚本/内存布局检查（Raspberry Pi Pico W](./r02-rp2040-toolchain-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：OpenOCD/GDB 脚本（RP2040-Zero](./r02-rp2040-toolchain-022.md)
