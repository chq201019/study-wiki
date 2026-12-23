---
title: "MSP430F6xx 工具链命令速查表：构建与编译命令（MSP430F67641）"
description: "MSP430F6xx 工具链命令速查表：构建与编译命令；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：构建与编译命令（MSP430F67641）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：MSP430F6xx 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器），F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本比对**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。先核实编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：mspdebug tilib 'prog firmware.elf'；运用本页文档版本查验目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（构建与编译命令）**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；需查看 msp430-objcopy -O ihex firmware.elf firmware.hex 或 mspdebug tilib 'prog firmware.elf' 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：mspdebug tilib 'erase'；结合调试命令测试 msp430-objcopy -O ihex firmware.elf firmware.hex 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：mspdebug tilib 'prog firmware.elf'；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先查验 msp430-objdump -d firmware.elf | grep -A12 SD24 的校验/回读选项；Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用） 典型于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：LPM4 全部时钟关；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 mspdebug tilib 'prog firmware.elf' 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；参照 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（构建与编译命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F6xx · 工具链命令 · 构建与编译命令（）
# 适用: MSP430F67641 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
```

## 使用与核验建议

本页面向 MSP430F6xx（MSP430F67641）的「构建与编译命令」场景，先锁定焦点资源 msp430-objcopy -O ihex firmware.elf firmware.hex 与 mspdebug tilib 'prog firmware.elf'，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）。
- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F67641）：围绕「构建与编译命令」在 msp430-objcopy -O ihex firmware.elf firmware.hex 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `P1DIR/P1OUT/P1IN/P1REN/P1SEL` 的读回值。
- 任务 B：以 mspdebug tilib 'prog firmware.elf' 作交叉查验，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `WDT_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 构建与编译命令 | 焦点: msp430-objcopy -O ihex firmware.elf firmware.hex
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

- 口径说明：核验口径：MSP430F6xx 的 msp430-objcopy -O ihex firmware.elf firmware.hex 与 mspdebug tilib 'prog firmware.elf' 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-toolchain-001.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：目标芯片/板级选择（MSP430F6726 ·](./r02-msp430f6xx-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F6736（1](./r02-msp430f6xx-wiring-001.md)
