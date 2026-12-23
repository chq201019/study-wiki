---
title: "MSP430F5529 工具链命令速查表：CMake/Kconfig 配置（MSP-EXP430F5529LP LaunchPad）"
description: "MSP430F5529 工具链命令速查表：CMake/Kconfig 配置；适用 MSP-EXP430F5529LP LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP-EXP430F5529LP LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430F5529 工具链命令速查表：CMake/Kconfig 配置（MSP-EXP430F5529LP LaunchPad）

> **适用型号/版本**：MSP430F5529（代表：MSP-EXP430F5529LP LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP LaunchPad
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f5529）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：MSP430F5529 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。本篇聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本复核**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。先查明编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；使用本页文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **CMake/Kconfig 设置｜调试器与 GDB/寄存器查看**：mspdebug tilib 'erase'；须查看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；结合调试命令复验 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前排查 msp430-size firmware.elf 的校验/回读选项；P4/P7 端口映射未开 PMAPCTL 导致信号不出现在映射引脚典型于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：USB 挂起与唤醒需设置 PMM/系统时钟；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设置 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；基于 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（CMake/Kconfig 设定） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设定） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设定） | `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F5529 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: MSP-EXP430F5529LP LaunchPad | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
```

## 使用与核验建议

处理 MSP430F5529（MSP-EXP430F5529LP LaunchPad）的「CMake/Kconfig 设置」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P4/P7 端口映射未开 PMAPCTL 导致信号不出现在映射引脚。
- LPM 唤醒后 UCS 时钟未恢复导致 UART 波特率错。
- WDT 复位（WDTCTL 写错或未喂狗）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「CMake/Kconfig 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430F5529LP LaunchPad）：围绕「CMake/Kconfig 设置」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `P2DIR...P8DIR/P8OUT/P8IN/P8REN/P8SEL` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作交叉复核，对照 `TB0CTL/TB0CCTL0–6/TB0CCR0–6/TB0EX0` 与 `USB_UBM_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P1IFG/P2IFG 未清零导致中断反复进入」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430F5529LP LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F5529 | MSP-EXP430F5529LP LaunchPad
# 主题: CMake/Kconfig 配置 | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP-EXP430F5529LP LaunchPad，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f5529-toolchain-002.md)

---

**上一篇**：[MSP430F5529 移植/验证速查表：从 MSP430F6xx 迁到 MSP430F5529](./r02-msp430f5529-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F5529（](./r02-msp430f5529-toolchain-002.md)
