---
title: "MSP430F5525 工具链命令速查表：mspdebug 运行/复位（MSP430F5525）"
description: "MSP430F5525 工具链命令速查表：mspdebug 运行/复位；适用 MSP430F5525 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5525 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F5525 Errata（2026-12 核验）"
  - "MSP430F5525 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：mspdebug 运行/复位（MSP430F5525）

> **适用型号/版本**：MSP430F5525（代表型号：MSP430F5525）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5525（MSP430F5525）
- 芯片/内核：16-bit RISC 25 MHz（F552x 子系列）
- 存储/SDK 版本：64–128 KB Flash / 6–8 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **mspdebug 运行/复位**：命令 `mspdebug tilib "reset" && mspdebug tilib "run"`；适用/版本：mspdebug 0.25；说明：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
2. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
3. **Energia 编译/上传**：`energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；版本边界：Energia 1.8.10E23；备注：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；失败时先看首个 error/日志，不要反复盲目重试。
4. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
5. **读取器件信息** — 执行 `mspdebug tilib "identify"`（mspdebug 0.25）；操作要点：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；执行前确认端口/目标/权限与环境变量。
6. **mspdebug 读取/擦除**：`mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25；备注：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
8. **mspdebug 烧录** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / TI MSP430 USB 驱动）；操作要点：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；执行前确认端口/目标/权限与环境变量。
9. **FRAM 烧录（FR59）**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / FR59 支持；备注：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；失败时先看首个 error/日志，不要反复盲目重试。
10. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
11. **GDB 调试** — 执行 `msp430-elf-gdb main.elf -ex "target remote :2000"`（MSP430-GCC 9.3.1.11 / mspdebug gdbserver）；操作要点：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；执行前确认端口/目标/权限与环境变量。
12. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| Energia 编译/上传 | energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino | Energia 1.8.10E23 | Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |

## 命令 / 代码片段

```bash
# MSP430F5525 常用命令片段（按本表顺序执行）
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
# Energia 编译/上传 | Energia 1.8.10E23
energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
```

## 使用与核验建议

用于 MSP430F5525 项目评审时，可按「mspdebug 运行/复位」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430F5525 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
- 边界条件：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5525 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「mspdebug 运行/复位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「mspdebug 运行/复位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f5525-toolchain-002](./r01-msp430f5525-toolchain-002.md)

---

**上一篇**：[MSP430F5525 工具链命令速查表：DDL/Device Pack（MSP430F5510](./r01-msp430f5525-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 模块接线速查表：ST7789/ILI9341 SPI TFT（MSP43](./r01-msp430f5525-wiring-001.md)
