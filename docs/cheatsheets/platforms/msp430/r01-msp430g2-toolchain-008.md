---
title: "MSP430G2 LaunchPad 工具链命令速查表：查看复位/中断（MSP430G2553IN20）"
description: "MSP430G2 LaunchPad 工具链命令速查表：查看复位/中断；适用 MSP430G2553IN20 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553IN20 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：查看复位/中断（MSP430G2553IN20）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2553IN20）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553IN20（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
2. **mspdebug 读取/擦除** — 执行 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`（mspdebug 0.25）；操作要点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；执行前确认端口/目标/权限与环境变量。
3. **GCC 器件支持**：`msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o`；版本边界：MSP430-GCC 9.3.1.11；备注：确认器件支持/链接脚本；设置头文件路径；FRAM/F5xx mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
4. **mspdebug 识别**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25 / TI tilib；说明：SBW 四线；驱动/权限；eZ-FET 固件版本；目标供电。
5. **编译错误定位** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`（MSP430-GCC 9.3.1.11）；操作要点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；执行前确认端口/目标/权限与环境变量。
6. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。
7. **读取器件信息**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25；说明：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
8. **查看复位/寄存器** — 执行 `mspdebug tilib "regs"`（mspdebug 0.25）；操作要点：复位后先看 PC/SR；WDT 循环复位检查 WDTHOLD；中断/GIE；执行前确认端口/目标/权限与环境变量。
9. **GDB 调试**：`msp430-elf-gdb main.elf -ex "target remote :2000"`；版本边界：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；备注：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；失败时先看首个 error/日志，不要反复盲目重试。
10. **MSP430Flasher**：命令 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；适用/版本：MSP430Flasher 1.3；说明：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
11. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
12. **清理/重建**：`make clean && make -j`；版本边界：Make 4.x；备注：保留 Makefile 版本与工具链路径；CI 可复现构建；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |
| GCC 器件支持 | msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o | MSP430-GCC 9.3.1.11 | 确认器件支持/链接脚本；设置头文件路径；FRAM/F5xx mmcu 名称 |
| mspdebug 识别 | mspdebug tilib "identify" | mspdebug 0.25 / TI tilib | SBW 四线；驱动/权限；eZ-FET 固件版本；目标供电 |
| 编译错误定位 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c | MSP430-GCC 9.3.1.11 | region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码 |
| 反汇编 | msp430-elf-objdump -d -S main.elf > main.lst | MSP430-GCC 9.3.1.11 | 检查中断向量/优化/时序；调试 HardFault 类（复位循环） |

## 命令 / 代码片段

```bash
# MSP430G2 LaunchPad 常用命令片段（按本表顺序执行）
# 查看复位/中断 | mspdebug 0.25
mspdebug tilib "regs" && mspdebug tilib "reset"
# mspdebug 读取/擦除 | mspdebug 0.25
mspdebug tilib "erase" && mspdebug tilib "prog main.hex"
# GCC 器件支持 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o
# mspdebug 识别 | mspdebug 0.25 / TI tilib
mspdebug tilib "identify"
# 编译错误定位 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c
```

## 使用与核验建议

把本表当作 MSP430G2 LaunchPad 的「查看复位/中断」检查单：硬件上先查 MSP430G2553IN20 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
- 边界条件：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「查看复位/中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看复位/中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430g2-toolchain-006](./r01-msp430g2-toolchain-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：UniFlash 烧录（MSP430G2](./r01-msp430g2-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：NRF24L01+（MSP-EXP430G](./r01-msp430g2-wiring-001.md)
