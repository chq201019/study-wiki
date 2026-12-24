---
title: "MSP430F5525 工具链命令速查表：UniFlash 烧录（MSP430F5524）"
description: "MSP430F5525 工具链命令速查表：UniFlash 烧录；适用 MSP430F5524 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5524 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F5525 Errata（2026-12 核验）"
  - "MSP430F5525 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：UniFlash 烧录（MSP430F5524）

> **适用型号/版本**：MSP430F5525（代表型号：MSP430F5524）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5524（MSP430F5525）
- 芯片/内核：16-bit RISC 25 MHz（F552x 子系列）
- 存储/SDK 版本：64–128 KB Flash / 6–8 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UniFlash 烧录**：命令 `uniflash --config blink.dslite`；适用/版本：TI UniFlash 8.x；说明：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
2. **TCL 自动化（mspdebug）** — 执行 `mspdebug tilib -C "prog main.hex" -C "run"`（mspdebug 0.25）；操作要点：脚本化烧录/回归；错误码检查；配合 Makefile/CI；执行前确认端口/目标/权限与环境变量。
3. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
5. **mspdebug 读取/擦除** — 执行 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`（mspdebug 0.25）；操作要点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；执行前确认端口/目标/权限与环境变量。
6. **查看复位/中断**：`mspdebug tilib "regs" && mspdebug tilib "reset"`；版本边界：mspdebug 0.25；备注：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看大小**：命令 `msp430-elf-size -A main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
8. **反汇编** — 执行 `msp430-elf-objdump -d -S main.elf > main.lst`（MSP430-GCC 9.3.1.11）；操作要点：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；执行前确认端口/目标/权限与环境变量。
9. **mspdebug 运行/复位**：`mspdebug tilib "reset" && mspdebug tilib "run"`；版本边界：mspdebug 0.25；备注：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；失败时先看首个 error/日志，不要反复盲目重试。
10. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
11. **读取器件信息** — 执行 `mspdebug tilib "identify"`（mspdebug 0.25）；操作要点：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；执行前确认端口/目标/权限与环境变量。
12. **GDB 调试**：`msp430-elf-gdb main.elf -ex "target remote :2000"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；备注：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |
| TCL 自动化（mspdebug） | mspdebug tilib -C "prog main.hex" -C "run" | mspdebug 0.25 | 脚本化烧录/回归；错误码检查；配合 Makefile/CI |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |

## 命令 / 代码片段

```bash
# MSP430F5525 常用命令片段（按本表顺序执行）
# UniFlash 烧录 | TI UniFlash 8.x
uniflash --config blink.dslite
# TCL 自动化（mspdebug） | mspdebug 0.25
mspdebug tilib -C "prog main.hex" -C "run"
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# mspdebug 读取/擦除 | mspdebug 0.25
mspdebug tilib "erase" && mspdebug tilib "prog main.hex"
```

## 使用与核验建议

把本表当作 MSP430F5525 的「UniFlash 烧录」检查单：硬件上先查 MSP430F5524 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
- 边界条件：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5525 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「UniFlash 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UniFlash 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F5525 Errata（2026-12 核验）
- MSP430F5525 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430f5525-toolchain-005](./r01-msp430f5525-toolchain-005.md)

---

**上一篇**：[MSP430F5525 工具链命令速查表：mspdebug 读取/擦除（MSP430F5525](./r01-msp430f5525-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：CCS 无头构建（MSP430F5528 ·](./r01-msp430f5525-toolchain-003.md)
