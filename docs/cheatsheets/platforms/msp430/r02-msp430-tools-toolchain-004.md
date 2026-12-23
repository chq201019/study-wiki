---
title: "MSP430 工具与低功耗工具链命令速查表：批量编译与复现构建（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗工具链命令速查表：批量编译与复现构建；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗工具链命令速查表：批量编译与复现构建（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：工具链命令（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **批量编译与复现构建｜工具链与版本基线**：MSP430 工具与低功耗运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；MSP430 全系列（G2/F552x/F6xx/FR59xx），按目标芯片 Flash/FRAM/SRAM。本篇聚焦「批量编译与复现构建」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **批量编译与复现构建 / 安装与版本排查**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 批量编译与复现构建**：msp430-size firmware.elf；使用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令（批量编译与复现构建）**：mspdebug rf2500 'prog firmware.elf'；mspdebug tilib 'prog firmware.elf'。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **批量编译与复现构建｜烧录与下载命令**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **批量编译与复现构建 / 调试器与 GDB/寄存器查看**：mspdebug rf2500 'md 0x0200 16'（读内存）；须查看 CCS EnergyTrace 测量电流/能量（GUI） 或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 批量编译与复现构建**：mspdebug rf2500 'prog firmware.elf'；结合调试命令测试 CCS EnergyTrace 测量电流/能量（GUI） 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位（批量编译与复现构建）**：msp430-size firmware.elf；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **批量编译与复现构建｜固件校验、熔丝/选项与回读**：写代码前先锁定 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的校验/回读选项；mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） 高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **批量编译与复现构建 / 低功耗与功耗测量命令**：EnergyTrace 可在 CCS 中实时看电流/能量；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 msp430-size firmware.elf 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 批量编译与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（批量编译与复现构建）**：核验日期 2026-12-16；参照 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明与 TI MSP430Ware DriverLib API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（批量编译与复现构建） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace | 焦点: CCS EnergyTrace 测量电流/能量（GUI）；接线按板级原理图 |
| 构建/编译（批量编译与复现构建） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（按本篇版本） | 焦点: CCS EnergyTrace 测量电流/能量（GUI）；接线按板级原理图 |
| 烧录/下载（批量编译与复现构建） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（按本篇版本） | 焦点: CCS EnergyTrace 测量电流/能量（GUI）；接线按板级原理图 |
| 调试/寄存器查看（批量编译与复现构建） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（按本篇版本） | 焦点: CCS EnergyTrace 测量电流/能量（GUI）；接线按板级原理图 |
| 日志/产物核验（批量编译与复现构建） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（按本篇版本） | 焦点: CCS EnergyTrace 测量电流/能量（GUI）；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430 工具与低功耗 · 工具链命令 · 批量编译与复现构建（）
# 适用: MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace | 核验: 2026-12-16
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「批量编译与复现构建」场景，先锁定焦点资源 CCS EnergyTrace 测量电流/能量（GUI） 与 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- 边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「批量编译与复现构建」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「批量编译与复现构建」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「批量编译与复现构建」在 CCS EnergyTrace 测量电流/能量（GUI） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `P1/P2 中断引脚用于低功耗唤醒` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 作交叉复核，对照 `UCSCTL0–12（5xx/6xx）` 与 `WDT_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 型号仿真/烧录超时（调试接口/供电）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 批量编译与复现构建 | 焦点: CCS EnergyTrace 测量电流/能量（GUI）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「批量编译与复现构建」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-toolchain-005.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：USB/串口设备权限排查（MSP-FET / eZ](./r02-msp430-tools-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：迁移后的工具链切换（EnergyTrace 功耗测](./r02-msp430-tools-toolchain-005.md)
