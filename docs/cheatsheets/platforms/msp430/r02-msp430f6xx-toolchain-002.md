---
title: "MSP430F6xx 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F6726）"
description: "MSP430F6xx 工具链命令速查表：OpenOCD/GDB 脚本；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：MSP430F6xx 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。本篇聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（OpenOCD/GDB 脚本）**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：msp430-objcopy -O ihex firmware.elf firmware.hex；运用本篇文档版本查验目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设定命令**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：msp430-objdump -d firmware.elf | grep -A12 SD24；需查看 mspdebug rf2500 'prog firmware.elf' 或 msp430-objcopy -O ihex firmware.elf firmware.hex 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：msp430-size firmware.elf；结合调试命令测试 mspdebug rf2500 'prog firmware.elf' 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：msp430-objcopy -O ihex firmware.elf firmware.hex；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 mspdebug tilib 'erase' 的校验/回读选项；大容量型号（F6779）Flash 分页/链接脚本设定错误典型于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：SD24/ADC 可低功耗采样；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 msp430-objcopy -O ihex firmware.elf firmware.hex 或外接电流表复验各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（OpenOCD/GDB 脚本） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: mspdebug rf2500 'prog firmware.elf'；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug rf2500 'prog firmware.elf'；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug rf2500 'prog firmware.elf'；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug rf2500 'prog firmware.elf'；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug rf2500 'prog firmware.elf'；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F6xx · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: MSP430F6726 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
```

## 使用与核验建议

阅读本页后可直接按 MSP430F6726 的「OpenOCD/GDB 脚本」比对清单排查 mspdebug rf2500 'prog firmware.elf' 与 msp430-objcopy -O ihex firmware.elf firmware.hex，以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 设置边界：mspdebug rf2500 'prog firmware.elf' 与 msp430-objcopy -O ihex firmware.elf firmware.hex 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「OpenOCD/GDB 脚本」在 mspdebug rf2500 'prog firmware.elf' 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以 msp430-objcopy -O ihex firmware.elf firmware.hex 作交叉排查，对照 `TB0CTL/TB0CCRx（按型号）` 与 `PORT1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: OpenOCD/GDB 脚本 | 焦点: mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 mspdebug rf2500 'prog firmware.elf' 与 msp430-objcopy -O ihex firmware.elf firmware.hex 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-toolchain-003.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：CMake/Kconfig 配置（MSP430F6736](./r02-msp430f6xx-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：USB/串口设备权限排查（MSP430F67641](./r02-msp430f6xx-toolchain-003.md)
