---
title: "MSP430 工具与低功耗工具链命令速查表：GDB 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗工具链命令速查表：GDB 调试；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430 工具与低功耗工具链命令速查表：GDB 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GDB 调试**：命令 `msp430-elf-gdb main.elf -ex "target remote :2000"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；说明：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
2. **UniFlash 烧录** — 执行 `uniflash --config blink.dslite`（TI UniFlash 8.x）；操作要点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；执行前确认端口/目标/权限与环境变量。
3. **生成 HEX**：`msp430-elf-objcopy -O ihex main.elf main.hex`；版本边界：MSP430-GCC 9.3.1.11；备注：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；失败时先看首个 error/日志，不要反复盲目重试。
4. **功耗测量（EnergyTrace）**：命令 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；适用/版本：TI CCS v12.x / 外部仪表；说明：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
5. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
6. **BSL 恢复**：`python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；版本边界：TI BSL 工具 / 自定义脚本；备注：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；失败时先看首个 error/日志，不要反复盲目重试。
7. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
8. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
9. **mspdebug 运行/复位**：`mspdebug tilib "reset" && mspdebug tilib "run"`；版本边界：mspdebug 0.25；备注：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
11. **mspdebug 读取/擦除** — 执行 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`（mspdebug 0.25）；操作要点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；执行前确认端口/目标/权限与环境变量。
12. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| GDB 调试 | msp430-elf-gdb main.elf -ex "target remote :2000" | MSP430-GCC 9.3.1.11 / mspdebug gdbserver | 先启动 'mspdebug tilib gdb'；断点/寄存器/内存查看 |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |

## 命令 / 代码片段

```bash
# MSP430 工具与低功耗 常用命令片段（按本表顺序执行）
# GDB 调试 | MSP430-GCC 9.3.1.11 / mspdebug gdbserver
msp430-elf-gdb main.elf -ex "target remote :2000"
# UniFlash 烧录 | TI UniFlash 8.x
uniflash --config blink.dslite
# 生成 HEX | MSP430-GCC 9.3.1.11
msp430-elf-objcopy -O ihex main.elf main.hex
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
```

## 使用与核验建议

本表用于 MSP430 工具与低功耗的「GDB 调试」核对：先确认供电/共地与 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
- 边界条件：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「GDB 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GDB 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430-tools-toolchain-003](./r01-msp430-tools-toolchain-003.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：编译错误定位（MSP430G2553 / F552](./r01-msp430-tools-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：DDL/Device Pack（MSP430G25](./r01-msp430-tools-toolchain-003.md)
