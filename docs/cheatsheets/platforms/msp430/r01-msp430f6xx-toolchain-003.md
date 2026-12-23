---
title: "MSP430F6xx 工具链命令速查表：BSL 恢复（MSP430F6638）"
description: "MSP430F6xx 工具链命令速查表：BSL 恢复；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：BSL 恢复（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BSL 恢复**：命令 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；适用/版本：TI BSL 工具 / 自定义脚本；说明：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
2. **CCS 无头构建** — 执行 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`（TI CCS v12.x）；操作要点：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；执行前确认端口/目标/权限与环境变量。
3. **mspdebug 读取/擦除**：`mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25；备注：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；失败时先看首个 error/日志，不要反复盲目重试。
4. **UniFlash 烧录**：命令 `uniflash --config blink.dslite`；适用/版本：TI UniFlash 8.x；说明：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
5. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
6. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
7. **清理/重建**：命令 `make clean && make -j`；适用/版本：Make 4.x；说明：保留 Makefile 版本与工具链路径；CI 可复现构建。
8. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
9. **读取器件信息**：`mspdebug tilib "identify"`；版本边界：mspdebug 0.25；备注：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；失败时先看首个 error/日志，不要反复盲目重试。
10. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
11. **TCL 自动化（mspdebug）** — 执行 `mspdebug tilib -C "prog main.hex" -C "run"`（mspdebug 0.25）；操作要点：脚本化烧录/回归；错误码检查；配合 Makefile/CI；执行前确认端口/目标/权限与环境变量。
12. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| CCS 无头构建 | eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug | TI CCS v12.x | CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |
| FRAM 烧录（FR59） | mspdebug tilib "prog main.hex" | mspdebug 0.25 / FR59 支持 | FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |

## 命令 / 代码片段

```bash
# MSP430F6xx 常用命令片段（按本表顺序执行）
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# CCS 无头构建 | TI CCS v12.x
eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug
# mspdebug 读取/擦除 | mspdebug 0.25
mspdebug tilib "erase" && mspdebug tilib "prog main.hex"
# UniFlash 烧录 | TI UniFlash 8.x
uniflash --config blink.dslite
# FRAM 烧录（FR59） | mspdebug 0.25 / FR59 支持
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430F6xx 的「BSL 恢复」往往牵涉时钟、复用与电平三处约束，MSP430F6638 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
- 边界条件：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「BSL 恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BSL 恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f6xx-toolchain-008](./r01-msp430f6xx-toolchain-008.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：读取器件信息（MSP430F6779](./r01-msp430f6xx-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：功耗测量（EnergyTrace）（MSP430F677](./r01-msp430f6xx-toolchain-004.md)
