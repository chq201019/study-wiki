---
title: "MSP430G2 LaunchPad 工具链命令速查表：GCC 编译（MSP430G2452）"
description: "MSP430G2 LaunchPad 工具链命令速查表：GCC 编译；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：GCC 编译（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
2. **BSL 恢复** — 执行 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`（TI BSL 工具 / 自定义脚本）；操作要点：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；执行前确认端口/目标/权限与环境变量。
3. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看复位/寄存器**：命令 `mspdebug tilib "regs"`；适用/版本：mspdebug 0.25；说明：复位后先看 PC/SR；WDT 循环复位检查 WDTHOLD；中断/GIE。
5. **反汇编** — 执行 `msp430-elf-objdump -d -S main.elf > main.lst`（MSP430-GCC 9.3.1.11）；操作要点：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；执行前确认端口/目标/权限与环境变量。
6. **GDB 调试**：`msp430-elf-gdb main.elf -ex "target remote :2000"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；备注：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
8. **功耗测量（EnergyTrace）** — 执行 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`（TI CCS v12.x / 外部仪表）；操作要点：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；执行前确认端口/目标/权限与环境变量。
9. **CCS 无头构建**：`eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；版本边界：TI CCS v12.x；备注：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；失败时先看首个 error/日志，不要反复盲目重试。
10. **编译错误定位**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；适用/版本：MSP430-GCC 9.3.1.11；说明：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
11. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
12. **查看大小**：`msp430-elf-size -A main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| 查看复位/寄存器 | mspdebug tilib "regs" | mspdebug 0.25 | 复位后先看 PC/SR；WDT 循环复位检查 WDTHOLD；中断/GIE |
| 反汇编 | msp430-elf-objdump -d -S main.elf > main.lst | MSP430-GCC 9.3.1.11 | 检查中断向量/优化/时序；调试 HardFault 类（复位循环） |
| GDB 调试 | msp430-elf-gdb main.elf -ex "target remote :2000" | MSP430-GCC 9.3.1.11 / mspdebug gdbserver | 先启动 'mspdebug tilib gdb'；断点/寄存器/内存查看 |

## 命令 / 代码片段

```bash
# MSP430G2 LaunchPad 常用命令片段（按本表顺序执行）
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# 查看复位/寄存器 | mspdebug 0.25
mspdebug tilib "regs"
# 反汇编 | MSP430-GCC 9.3.1.11
msp430-elf-objdump -d -S main.elf > main.lst
```

## 使用与核验建议

本页聚焦 MSP430G2 LaunchPad 的「GCC 编译」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430G2452 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
- 边界条件：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「GCC 编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GCC 编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430g2-toolchain-001](./r01-msp430g2-toolchain-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：反汇编（MSP-EXP430G2ET (](./r01-msp430g2-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）（MS](./r01-msp430g2-toolchain-003.md)
