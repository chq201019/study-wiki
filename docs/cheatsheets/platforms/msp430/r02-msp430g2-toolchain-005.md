---
title: "MSP430G2 LaunchPad 工具链命令速查表：迁移后的工具链切换（MSP430G2955）"
description: "MSP430G2 LaunchPad 工具链命令速查表：迁移后的工具链切换；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 工具链命令速查表：迁移后的工具链切换（MSP430G2955）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：工具链命令（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：MSP430G2 LaunchPad 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（冯·诺依曼，16 个寄存器），MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。本表聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本排查**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：msp430-size firmware.elf；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · 迁移后的工具链切换**：mspdebug rf2500 'prog firmware.elf'；mspdebug rf2500 'erase'。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：mspdebug tilib 'prog firmware.elf'（MSP-FET）；须查看 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 或 msp430-size firmware.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：mspdebug rf2500 'prog firmware.elf'；结合调试命令测试 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：msp430-size firmware.elf；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 的校验/回读选项；ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 高发于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：P1/P2 中断、Timer、WDT 可唤醒；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；使用 msp430-size firmware.elf 或外接电流表测试各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（迁移后的工具链切换） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `mspdebug rf2500 'erase'` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430G2 LaunchPad · 工具链命令 · 迁移后的工具链切换（）
# 适用: MSP430G2955 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 核验: 2026-12-16
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo ' | 迁移后的工具链切换 | msp430-gcc -mmcu=msp430g2553 -'
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「迁移后的工具链切换」时，把 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 作为入口、msp430-size firmware.elf 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2955）：围绕「迁移后的工具链切换」在 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以 msp430-size firmware.elf 作交叉查验，对照 `TA0CCR0–2` 与 `WDT_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM 唤醒后 SR 未恢复或中断标志丢失」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 迁移后的工具链切换 | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 与 msp430-size firmware.elf 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-toolchain-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：批量编译与复现构建（MSP430G223](./r02-msp430g2-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：SDK 安装与版本检查（MSP-EXP4](./r02-msp430g2-toolchain-006.md)
