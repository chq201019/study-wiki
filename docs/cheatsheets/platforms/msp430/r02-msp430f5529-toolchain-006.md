---
title: "MSP430F5529 工具链命令速查表：SDK 安装与版本检查（MSP-EXP430F5529LP LaunchPad）"
description: "MSP430F5529 工具链命令速查表：SDK 安装与版本检查；适用 MSP-EXP430F5529LP LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F5529 工具链命令速查表：SDK 安装与版本检查（MSP-EXP430F5529LP LaunchPad）

> **适用型号/版本**：MSP430F5529（代表：MSP-EXP430F5529LP LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP LaunchPad
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（msp430 / msp430f5529）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · SDK 安装与版本排查**：MSP430F5529 运用 TI MSP430 GCC 14.2；16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。本篇聚焦「SDK 安装与版本排查」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本比对（SDK 安装与版本比对）**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）。先查明编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **SDK 安装与版本查验｜目标芯片/板级选择**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；使用本篇文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **SDK 安装与版本查验 / 构建与设定命令**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令 · SDK 安装与版本复核**：mspdebug tilib 'prog firmware.elf'；mspdebug tilib 'erase'。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **调试器与 GDB/寄存器查看（SDK 安装与版本查验）**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；须查看 msp430-objdump -d firmware.elf | grep -A12 PORT1 或 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **SDK 安装与版本比对｜GPIO/定时器观测命令**：msp430-objcopy -O ihex firmware.elf firmware.hex；结合调试命令复验 msp430-objdump -d firmware.elf | grep -A12 PORT1 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **SDK 安装与版本复核 / 日志、串口与错误定位**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · SDK 安装与版本排查**：记录与复现时保留 mspdebug tilib 'prog firmware.elf' 的校验/回读选项；USB 枚举失败（UCS 时钟/PLL 设置，USB 模块未初始化） 高发于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令（SDK 安装与版本复核）**：LPM3 下 ACLK 常开，LPM4 所有时钟关；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 或外接电流表复验各模式电流与唤醒周期。
11. **SDK 安装与版本比对｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **SDK 安装与版本排查 / 来源与核验**：核验日期 2026-12-16；基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（SDK 安装与版本排查） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1；接线按板级原理图 |
| 构建/编译（SDK 安装与版本查验） | `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1；接线按板级原理图 |
| 烧录/下载（SDK 安装与版本排查） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1；接线按板级原理图 |
| 调试/寄存器查看（SDK 安装与版本排查） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（按本篇版本） | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1；接线按板级原理图 |
| 日志/产物核验（SDK 安装与版本查验） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（按本表版本） | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1；接线按板级原理图 |

## 命令 / 代码片段

```bash
# MSP430F5529 · 工具链命令 · SDK 安装与版本检查（）
# 适用: MSP-EXP430F5529LP LaunchPad | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo ' | SDK 安装与版本检查 | msp430-objdump -d firmware.elf'
```

## 使用与核验建议

阅读本篇后可直接按 MSP-EXP430F5529LP LaunchPad 的「SDK 安装与版本查验」比对清单查验 msp430-objdump -d firmware.elf / grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USB 枚举失败（UCS 时钟/PLL 设定，USB 模块未初始化）。
- P4/P7 端口映射未开 PMAPCTL 导致信号不出现在映射引脚。
- LPM 唤醒后 UCS 时钟未恢复导致 UART 波特率错。
- 设置边界：msp430-objdump -d firmware.elf | grep -A12 PORT1 与 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「SDK 安装与版本核对」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430F5529LP LaunchPad）：围绕「SDK 安装与版本比对」在 msp430-objdump -d firmware.elf / grep -A12 PORT1 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 作交叉复核，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `PORT2_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430F5529LP LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F5529 | MSP-EXP430F5529LP LaunchPad
# 主题: SDK 安装与版本检查 | 焦点: msp430-objdump -d firmware.elf / grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify  done'
```

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本篇围绕「SDK 安装与版本查验」整理，焦点 msp430-objdump -d firmware.elf | grep -A12 PORT1；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f5529-toolchain-001.md)

---

**上一篇**：[MSP430F5529 工具链命令速查表：迁移后的工具链切换（MSP430F5529 USB 板](./r02-msp430f5529-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 模块接线速查表：光敏/LDR 与 ADC 分压（MSP-EXP430F5](./r02-msp430f5529-wiring-001.md)
