---
title: "MSP430F5525 工具链命令速查表：DDL/Device Pack（MSP430F5510）"
description: "MSP430F5525 工具链命令速查表：DDL/Device Pack；适用 MSP430F5510 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5510 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F5525 Errata（2026-12 核验）"
  - "MSP430F5525 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：DDL/Device Pack（MSP430F5510）

> **适用型号/版本**：MSP430F5525（代表型号：MSP430F5510）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5510（MSP430F5525）
- 芯片/内核：16-bit RISC 25 MHz（F552x 子系列）
- 存储/SDK 版本：64–128 KB Flash / 6–8 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DDL/Device Pack**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；适用/版本：MSP430-GCC 9.3.1.11；说明：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
2. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
3. **读取器件信息**：`mspdebug tilib "identify"`；版本边界：mspdebug 0.25；备注：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；失败时先看首个 error/日志，不要反复盲目重试。
4. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
5. **BSL 恢复** — 执行 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`（TI BSL 工具 / 自定义脚本）；操作要点：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；执行前确认端口/目标/权限与环境变量。
6. **UniFlash 烧录**：`uniflash --config blink.dslite`；版本边界：TI UniFlash 8.x；备注：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；失败时先看首个 error/日志，不要反复盲目重试。
7. **MSP430Flasher**：命令 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；适用/版本：MSP430Flasher 1.3；说明：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
8. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyACM0 -b 9600`；版本边界：minicom 2.9；备注：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **mspdebug 读取/擦除**：命令 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25；说明：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
11. **生成 HEX** — 执行 `msp430-elf-objcopy -O ihex main.elf main.hex`（MSP430-GCC 9.3.1.11）；操作要点：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；执行前确认端口/目标/权限与环境变量。
12. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |
| FRAM 烧录（FR59） | mspdebug tilib "prog main.hex" | mspdebug 0.25 / FR59 支持 | FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行 |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |

## 命令 / 代码片段

```bash
# MSP430F5525 常用命令片段（按本表顺序执行）
# DDL/Device Pack | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...
# FRAM 烧录（FR59） | mspdebug 0.25 / FR59 支持
mspdebug tilib "prog main.hex"
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
```

## 使用与核验建议

本页聚焦 MSP430F5525 的「DDL/Device Pack」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430F5510 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
- 边界条件：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5525 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「DDL/Device Pack」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DDL/Device Pack」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430F5525 工具链命令速查表：CCS 无头构建（MSP430F5528 ·](./r01-msp430f5525-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：mspdebug 运行/复位（MSP430F5525](./r01-msp430f5525-toolchain-005.md)
