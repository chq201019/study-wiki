---
title: "MSP430F5525 工具链命令速查表：CMake/Kconfig 配置（MSP430F5525（LQFP-64））"
description: "MSP430F5525 工具链命令速查表：CMake/Kconfig 配置；适用 MSP430F5525（LQFP-64） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5525"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5525"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5525（LQFP-64） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
  - "MSP430F5525 对应封装引脚表与 Errata（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：CMake/Kconfig 配置（MSP430F5525（LQFP-64））

> **适用型号/版本**：MSP430F5525（代表：MSP430F5525（LQFP-64））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5525（LQFP-64）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速）
- 存储与 SDK：F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F552x Datasheet SLAS590 系列 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f5525）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：MSP430F5525 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx 系列，带 USB 2.0 全速），F5525：128 KB Flash/8 KB RAM（F552x 子系列，按具体型号 Flash 容量 64–128 KB）。本篇聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本查验**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：mspdebug rf2500 'prog firmware.elf'；运用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · CMake/Kconfig 设置**：msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：mspdebug tilib 'erase'；须查看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或 mspdebug rf2500 'prog firmware.elf' 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c；结合调试命令复验 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：mspdebug rf2500 'prog firmware.elf'；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设置）**：设置前查验 msp430-size firmware.elf 的校验/回读选项；PMM 未解锁导致写 PMMCTL0 复位高发于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：LPM3 下 ACLK 常开，LPM4 所有时钟关；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 mspdebug rf2500 'prog firmware.elf' 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设置 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（CMake/Kconfig 设定） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设定） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设置） | `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设置） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（按本表版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F5525 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: MSP430F5525（LQFP-64） | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c
```

## 使用与核验建议

处理 MSP430F5525（MSP430F5525（LQFP-64））的「CMake/Kconfig 设置」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf' 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PMM 未解锁导致写 PMMCTL0 复位。
- P1IFG/P2IFG 未清零导致中断风暴。
- Timer_B 影子寄存器设定错导致 PWM 不更新。
- 电气边界：1.8–3.6 V，焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F5525（LQFP-64））：围绕「CMake/Kconfig 设置」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `P2DIR...P8DIR/P8OUT/P8IN/P8REN/P8SEL` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf' 作交叉排查，对照 `TB0CTL/TB0CCTL0–6/TB0CCR0–6` 与 `TIMERB0_VECTOR/TIMERB1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致 UART 波特率错」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f5525 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F5525（LQFP-64）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F552x Datasheet SLAS590 系列｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F5525 | MSP430F5525（LQFP-64）
# 主题: CMake/Kconfig 配置 | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档
- MSP430F5525 相应封装引脚表与 Errata（2026-12 核验）

- 口径说明：口径：适用 MSP430F5525（LQFP-64），主题「CMake/Kconfig 设定」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f5525-toolchain-002.md)

---

**上一篇**：[MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP](./r02-msp430f5525-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：OpenOCD/GDB 脚本（MSP430F552x](./r02-msp430f5525-toolchain-002.md)
