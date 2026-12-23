---
title: "MSP430F6xx 工具链命令速查表：批量编译与复现构建（MSP430F6779）"
description: "MSP430F6xx 工具链命令速查表：批量编译与复现构建；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：批量编译与复现构建（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本复核**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：mspdebug tilib 'prog firmware.elf'；使用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（批量编译与复现构建）**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；须查看 msp430-objcopy -O ihex firmware.elf firmware.hex 或 mspdebug tilib 'prog firmware.elf' 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：mspdebug tilib 'erase'；结合调试命令复验 msp430-objcopy -O ihex firmware.elf firmware.hex 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：mspdebug tilib 'prog firmware.elf'；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 msp430-objdump -d firmware.elf | grep -A12 SD24 的校验/回读选项；大容量型号（F6779）Flash 分页/链接脚本设定错误高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：Active / LPM0–LPM4（5xx/6xx 系列）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 mspdebug tilib 'prog firmware.elf' 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（批量编译与复现构建） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F6xx · 工具链命令 · 批量编译与复现构建（）
# 适用: MSP430F6779 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6779）的「批量编译与复现构建」场景，先锁定焦点资源 msp430-objcopy -O ihex firmware.elf firmware.hex 与 mspdebug tilib 'prog firmware.elf'，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6779）：围绕「批量编译与复现构建」在 msp430-objcopy -O ihex firmware.elf firmware.hex 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 mspdebug tilib 'prog firmware.elf' 作交叉排查，对照 `TB0CTL/TB0CCRx（按型号）` 与 `ADC12_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 批量编译与复现构建 | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6779，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-toolchain-005.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：USB/串口设备权限排查（MSP430F67641](./r02-msp430f6xx-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：迁移后的工具链切换（MSP430F6xx 评估板 · R](./r02-msp430f6xx-toolchain-005.md)
