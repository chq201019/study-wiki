---
title: "MSP430FR59xx 工具链命令速查表：mspdebug 读取/擦除（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 工具链命令速查表：mspdebug 读取/擦除；适用 MSP-EXP430FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：mspdebug 读取/擦除（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **mspdebug 读取/擦除**：命令 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25；说明：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
2. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
3. **UniFlash 烧录**：`uniflash --config blink.dslite`；版本边界：TI UniFlash 8.x；备注：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；失败时先看首个 error/日志，不要反复盲目重试。
4. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
5. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
6. **查看复位/中断**：`mspdebug tilib "regs" && mspdebug tilib "reset"`；版本边界：mspdebug 0.25；备注：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；失败时先看首个 error/日志，不要反复盲目重试。
7. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
8. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
9. **查看大小**：`msp430-elf-size -A main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；失败时先看首个 error/日志，不要反复盲目重试。
10. **GDB 调试**：命令 `msp430-elf-gdb main.elf -ex "target remote :2000"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；说明：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
11. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
12. **串口监控**：`minicom -D /dev/ttyACM0 -b 9600`；版本边界：minicom 2.9；备注：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |
| Energia 编译/上传 | energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino | Energia 1.8.10E23 | Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择 |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |

## 命令 / 代码片段

```bash
# MSP430FR59xx 常用命令片段（按本表顺序执行）
# mspdebug 读取/擦除 | mspdebug 0.25
mspdebug tilib "erase" && mspdebug tilib "prog main.hex"
# Energia 编译/上传 | Energia 1.8.10E23
energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino
# UniFlash 烧录 | TI UniFlash 8.x
uniflash --config blink.dslite
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
```

## 使用与核验建议

把本表当作 MSP430FR59xx 的「mspdebug 读取/擦除」检查单：硬件上先查 MSP-EXP430FR5969 LaunchPad 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
- 边界条件：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「mspdebug 读取/擦除」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「mspdebug 读取/擦除」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430fr59-toolchain-001](./r01-msp430fr59-toolchain-001.md)

---

**上一篇**：[MSP430FR59xx 工具链命令速查表：BSL 恢复（MSP430FR5994 ·](./r01-msp430fr59-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 模块接线速查表：MPU6050（MSP430FR5969 ·](./r01-msp430fr59-wiring-001.md)
