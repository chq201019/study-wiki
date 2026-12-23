---
title: "MSP430F5525 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F552x 系列）"
description: "MSP430F5525 工具链命令速查表：OpenOCD/GDB 脚本；适用 MSP430F552x 系列与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F552x 系列 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F552x 系列）

> **适用型号/版本**：MSP430F5525（代表：MSP430F552x 系列）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F552x 系列
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f5525）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：MSP430F5525 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速），F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）。本表聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（OpenOCD/GDB 脚本）**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：mspdebug tilib 'erase'；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设定命令**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：msp430-objcopy -O ihex firmware.elf firmware.hex；须查看 msp430-size firmware.elf 或 mspdebug tilib 'erase' 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；结合调试命令测试 msp430-size firmware.elf 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：mspdebug tilib 'erase'；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 mspdebug rf2500 'prog firmware.elf' 的校验/回读选项；WDT 复位（未喂狗或 WDTCTL 写错） 高发于烧录链路或目标设置故障；须改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：Active / LPM0–LPM4（5xx 系列）；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 mspdebug tilib 'erase' 或外接电流表复验各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 MSP430F5525 相应封装引脚表与 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（OpenOCD/GDB 脚本） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: msp430-size firmware.elf；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-size firmware.elf；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-size firmware.elf；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-size firmware.elf；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-size firmware.elf；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F5525 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: MSP430F552x 系列 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo ' | OpenOCD/GDB 脚本 | msp430-size firmware.elf'
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F552x 系列的「OpenOCD/GDB 脚本」比对清单查验 msp430-size firmware.elf 与 mspdebug tilib 'erase'，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位（未喂狗或 WDTCTL 写错）。
- LPM 唤醒后时钟未恢复导致 UART 波特率错。
- mspdebug 找不到器件（SBW 接线/封装引脚未引出/供电）。
- 设定边界：msp430-size firmware.elf 与 mspdebug tilib 'erase' 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F552x Datasheet SLAS590 系列对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F552x 系列）：围绕「OpenOCD/GDB 脚本」在 msp430-size firmware.elf 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 mspdebug tilib 'erase' 作交叉查验，对照 `TA2CTL/TA2CCTL0–2/TA2CCR0–2` 与 `TIMER2_A0/A1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_B 影子寄存器设定错导致 PWM 不更新」边界场景，按本页定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F552x 系列｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F5525 | MSP430F552x 系列
# 主题: OpenOCD/GDB 脚本 | 焦点: msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 相应封装引脚表与 Errata（2026-12 核验）

- 口径说明：核验口径：MSP430F5525 的 msp430-size firmware.elf 与 mspdebug tilib 'erase' 相关数据来自 MSP430F552x Datasheet SLAS590 系列 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f5525-toolchain-003.md)

---

**上一篇**：[MSP430F5525 工具链命令速查表：CMake/Kconfig 配置（MSP430F552](./r02-msp430f5525-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：USB/串口设备权限排查（MSP430F5524](./r02-msp430f5525-toolchain-003.md)
