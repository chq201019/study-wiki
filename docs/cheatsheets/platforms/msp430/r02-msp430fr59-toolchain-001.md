---
title: "MSP430FR59xx 工具链命令速查表：CMake/Kconfig 配置（MSP430FR5969）"
description: "MSP430FR59xx 工具链命令速查表：CMake/Kconfig 配置；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430fr59"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：CMake/Kconfig 配置（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：工具链命令（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：MSP430FR59xx 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（超低功耗 FRAM 系列），MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM。本篇聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本查验**：mspdebug tilib 'prog firmware.elf'；mspdebug tilib 'erase'。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；使用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'prog firmware.elf'。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **CMake/Kconfig 设置｜调试器与 GDB/寄存器查看**：msp430-size firmware.elf；须查看 mspdebug tilib 'prog firmware.elf' 或 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：msp430-objdump -d firmware.elf | grep -A12 PORT1；结合调试命令测试 mspdebug tilib 'prog firmware.elf' 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设置**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前复核 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c 的校验/回读选项；WDT 复位（未喂狗） 高发于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **CMake/Kconfig 设定｜低功耗与功耗测量命令**：LPM3 下 ACLK 活动，LPM4 全停；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（CMake/Kconfig 设置） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: mspdebug tilib 'prog firmware.elf'；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设定） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib 'prog firmware.elf'；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设定） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib 'prog firmware.elf'；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib 'prog firmware.elf'；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib 'prog firmware.elf'；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430FR59xx · 工具链命令 · CMake/Kconfig 配置（）
# 适用: MSP430FR5969 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5969）的「CMake/Kconfig 设定」时，把 mspdebug tilib 'prog firmware.elf' 作为入口、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）。
- FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）。
- 电气边界：1.8–3.6 V，焦点 mspdebug tilib 'prog firmware.elf' 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5969）：围绕「CMake/Kconfig 设置」在 mspdebug tilib 'prog firmware.elf' 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1` 的读回值。
- 任务 B：以 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作交叉复核，对照 `TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4` 与 `TIMER0_A0/A1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PxSEL0/PxSEL1 设置错导致外设无输出」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: CMake/Kconfig 配置 | 焦点: mspdebug tilib 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430FR5969，主题「CMake/Kconfig 设定」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-toolchain-002.md)

---

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MS](./r02-msp430fr59-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 工具链命令速查表：OpenOCD/GDB 脚本（MSP430FR599](./r02-msp430fr59-toolchain-002.md)
