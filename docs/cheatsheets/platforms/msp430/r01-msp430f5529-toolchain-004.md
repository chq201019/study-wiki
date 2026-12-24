---
title: "MSP430F5529 工具链命令速查表：UniFlash 烧录（MSP430F5528）"
description: "MSP430F5529 工具链命令速查表：UniFlash 烧录；适用 MSP430F5528 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP430F5528 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "MSP430F5529 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5529 工具链命令速查表：UniFlash 烧录（MSP430F5528）

> **适用型号/版本**：MSP430F5529（代表型号：MSP430F5528）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5528（MSP430F5529）
- 芯片/内核：16-bit RISC 25 MHz，USB 2.0 Full-Speed
- 存储/SDK 版本：128 KB Flash / 8 KB RAM（F5529）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UniFlash 烧录**：命令 `uniflash --config blink.dslite`；适用/版本：TI UniFlash 8.x；说明：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
2. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
3. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **mspdebug 烧录**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / TI MSP430 USB 驱动；说明：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
5. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 9600`（minicom 2.9）；操作要点：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
6. **查看大小**：`msp430-elf-size -A main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB 调试**：命令 `msp430-elf-gdb main.elf -ex "target remote :2000"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；说明：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
8. **编译错误定位** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`（MSP430-GCC 9.3.1.11）；操作要点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；执行前确认端口/目标/权限与环境变量。
9. **CCS 无头构建**：`eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；版本边界：TI CCS v12.x；备注：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
11. **BSL 恢复** — 执行 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`（TI BSL 工具 / 自定义脚本）；操作要点：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；执行前确认端口/目标/权限与环境变量。
12. **FRAM 烧录（FR59）**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / FR59 支持；备注：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 9600 | minicom 2.9 | LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |

## 命令 / 代码片段

```bash
# MSP430F5529 常用命令片段（按本表顺序执行）
# UniFlash 烧录 | TI UniFlash 8.x
uniflash --config blink.dslite
# DDL/Device Pack | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 9600
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430F5529 的「UniFlash 烧录」往往牵涉时钟、复用与电平三处约束，MSP430F5528 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
- 边界条件：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5529 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「UniFlash 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UniFlash 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f5529-toolchain-002](./r01-msp430f5529-toolchain-002.md)

---

**上一篇**：[MSP430F5529 工具链命令速查表：MSP430Flasher（MSP430F5529](./r01-msp430f5529-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：生成 HEX（MSP-EXP430F5529LP](./r01-msp430f5529-toolchain-005.md)
