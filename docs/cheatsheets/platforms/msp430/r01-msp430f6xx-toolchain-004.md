---
title: "MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F67791）"
description: "MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **功耗测量（EnergyTrace）**：命令 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；适用/版本：TI CCS v12.x / 外部仪表；说明：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
2. **GDB 调试** — 执行 `msp430-elf-gdb main.elf -ex "target remote :2000"`（MSP430-GCC 9.3.1.11 / mspdebug gdbserver）；操作要点：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；执行前确认端口/目标/权限与环境变量。
3. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。
4. **BSL 恢复**：命令 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；适用/版本：TI BSL 工具 / 自定义脚本；说明：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
5. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
6. **查看复位/中断**：`mspdebug tilib "regs" && mspdebug tilib "reset"`；版本边界：mspdebug 0.25；备注：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；失败时先看首个 error/日志，不要反复盲目重试。
7. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f6736 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
8. **UniFlash 烧录** — 执行 `uniflash --config blink.dslite`（TI UniFlash 8.x）；操作要点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；执行前确认端口/目标/权限与环境变量。
9. **TCL 自动化（mspdebug）**：`mspdebug tilib -C "prog main.hex" -C "run"`；版本边界：mspdebug 0.25；备注：脚本化烧录/回归；错误码检查；配合 Makefile/CI；失败时先看首个 error/日志，不要反复盲目重试。
10. **读取器件信息**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25；说明：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
11. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
12. **CCS 无头构建**：`eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；版本边界：TI CCS v12.x；备注：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| GDB 调试 | msp430-elf-gdb main.elf -ex "target remote :2000" | MSP430-GCC 9.3.1.11 / mspdebug gdbserver | 先启动 'mspdebug tilib gdb'；断点/寄存器/内存查看 |
| 反汇编 | msp430-elf-objdump -d -S main.elf > main.lst | MSP430-GCC 9.3.1.11 | 检查中断向量/优化/时序；调试 HardFault 类（复位循环） |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| Energia 编译/上传 | energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino | Energia 1.8.10E23 | Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |

## 命令 / 代码片段

```bash
# MSP430F6xx 常用命令片段（按本表顺序执行）
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# GDB 调试 | MSP430-GCC 9.3.1.11 / mspdebug gdbserver
msp430-elf-gdb main.elf -ex "target remote :2000"
# 反汇编 | MSP430-GCC 9.3.1.11
msp430-elf-objdump -d -S main.elf > main.lst
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# Energia 编译/上传 | Energia 1.8.10E23
energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino
```

## 使用与核验建议

本表用于 MSP430F6xx 的「功耗测量（EnergyTrace）」核对：先确认供电/共地与 MSP430F67791 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
- 边界条件：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「功耗测量（EnergyTrace）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「功耗测量（EnergyTrace）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430f6xx-toolchain-002](./r01-msp430f6xx-toolchain-002.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：BSL 恢复（MSP430F6638](./r01-msp430f6xx-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F673](./r01-msp430f6xx-toolchain-005.md)
