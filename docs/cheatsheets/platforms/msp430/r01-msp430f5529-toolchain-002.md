---
title: "MSP430F5529 工具链命令速查表：GDB 调试（MSP430F5529IPN）"
description: "MSP430F5529 工具链命令速查表：GDB 调试；适用 MSP430F5529IPN 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP430F5529IPN / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "MSP430F5529 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5529 工具链命令速查表：GDB 调试（MSP430F5529IPN）

> **适用型号/版本**：MSP430F5529（代表型号：MSP430F5529IPN）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5529IPN（MSP430F5529）
- 芯片/内核：16-bit RISC 25 MHz，USB 2.0 Full-Speed
- 存储/SDK 版本：128 KB Flash / 8 KB RAM（F5529）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GDB 调试**：命令 `msp430-elf-gdb main.elf -ex "target remote :2000"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；说明：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
2. **读取器件信息** — 执行 `mspdebug tilib "identify"`（mspdebug 0.25）；操作要点：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；执行前确认端口/目标/权限与环境变量。
3. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看大小**：命令 `msp430-elf-size -A main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
5. **CCS 无头构建** — 执行 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`（TI CCS v12.x）；操作要点：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；执行前确认端口/目标/权限与环境变量。
6. **生成 HEX**：`msp430-elf-objcopy -O ihex main.elf main.hex`；版本边界：MSP430-GCC 9.3.1.11；备注：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；失败时先看首个 error/日志，不要反复盲目重试。
7. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5529 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
8. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
9. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。
10. **FRAM 烧录（FR59）**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / FR59 支持；说明：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
11. **TCL 自动化（mspdebug）** — 执行 `mspdebug tilib -C "prog main.hex" -C "run"`（mspdebug 0.25）；操作要点：脚本化烧录/回归；错误码检查；配合 Makefile/CI；执行前确认端口/目标/权限与环境变量。
12. **Energia 编译/上传**：`energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；版本边界：Energia 1.8.10E23；备注：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| GDB 调试 | msp430-elf-gdb main.elf -ex "target remote :2000" | MSP430-GCC 9.3.1.11 / mspdebug gdbserver | 先启动 'mspdebug tilib gdb'；断点/寄存器/内存查看 |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| 反汇编 | msp430-elf-objdump -d -S main.elf > main.lst | MSP430-GCC 9.3.1.11 | 检查中断向量/优化/时序；调试 HardFault 类（复位循环） |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| CCS 无头构建 | eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug | TI CCS v12.x | CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |

## 命令 / 代码片段

```bash
# MSP430F5529 常用命令片段（按本表顺序执行）
# GDB 调试 | MSP430-GCC 9.3.1.11 / mspdebug gdbserver
msp430-elf-gdb main.elf -ex "target remote :2000"
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
# 反汇编 | MSP430-GCC 9.3.1.11
msp430-elf-objdump -d -S main.elf > main.lst
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
# CCS 无头构建 | TI CCS v12.x
eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug
```

## 使用与核验建议

排查 MSP430F5529 的「GDB 调试」问题时，先对照本表确认 MSP430F5529IPN 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
- 边界条件：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5529 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「GDB 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GDB 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533
- MSP430F5529 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430f5529-toolchain-004](./r01-msp430f5529-toolchain-004.md)

---

**上一篇**：[MSP430F5529 工具链命令速查表：TCL 自动化（mspdebug）（MSP-EXP43](./r01-msp430f5529-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：MSP430Flasher（MSP430F5529](./r01-msp430f5529-toolchain-003.md)
