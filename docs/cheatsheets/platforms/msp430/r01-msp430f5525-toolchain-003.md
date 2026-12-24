---
title: "MSP430F5525 工具链命令速查表：CCS 无头构建（MSP430F5528）"
description: "MSP430F5525 工具链命令速查表：CCS 无头构建；适用 MSP430F5528 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5525 / MSP430F5528 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F5525 Errata（2026-12 核验）"
  - "MSP430F5525 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5525 工具链命令速查表：CCS 无头构建（MSP430F5528）

> **适用型号/版本**：MSP430F5525（代表型号：MSP430F5528）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5528（MSP430F5525）
- 芯片/内核：16-bit RISC 25 MHz（F552x 子系列）
- 存储/SDK 版本：64–128 KB Flash / 6–8 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
2. **编译错误定位** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`（MSP430-GCC 9.3.1.11）；操作要点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；执行前确认端口/目标/权限与环境变量。
3. **BSL 恢复**：`python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；版本边界：TI BSL 工具 / 自定义脚本；备注：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 9600`；适用/版本：minicom 2.9；说明：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q。
5. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
6. **DDL/Device Pack**：`msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；版本边界：MSP430-GCC 9.3.1.11；备注：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **反汇编**：命令 `msp430-elf-objdump -d -S main.elf > main.lst`；适用/版本：MSP430-GCC 9.3.1.11；说明：检查中断向量/优化/时序；调试 HardFault 类（复位循环）。
8. **功耗测量（EnergyTrace）** — 执行 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`（TI CCS v12.x / 外部仪表）；操作要点：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；执行前确认端口/目标/权限与环境变量。
9. **清理/重建**：`make clean && make -j`；版本边界：Make 4.x；备注：保留 Makefile 版本与工具链路径；CI 可复现构建；失败时先看首个 error/日志，不要反复盲目重试。
10. **Energia 编译/上传**：命令 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；适用/版本：Energia 1.8.10E23；说明：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择。
11. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
12. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CCS 无头构建 | eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug | TI CCS v12.x | CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt |
| 编译错误定位 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c | MSP430-GCC 9.3.1.11 | region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码 |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| 串口监控 | minicom -D /dev/ttyACM0 -b 9600 | minicom 2.9 | LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q |
| FRAM 烧录（FR59） | mspdebug tilib "prog main.hex" | mspdebug 0.25 / FR59 支持 | FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |

## 命令 / 代码片段

```bash
# MSP430F5525 常用命令片段（按本表顺序执行）
# CCS 无头构建 | TI CCS v12.x
eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug
# 编译错误定位 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 9600
# FRAM 烧录（FR59） | mspdebug 0.25 / FR59 支持
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

在 MSP430F5528 上落实「CCS 无头构建」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
- 边界条件：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5525 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「CCS 无头构建」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CCS 无头构建」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430F5525 工具链命令速查表：UniFlash 烧录（MSP430F5524 · R](./r01-msp430f5525-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：DDL/Device Pack（MSP430F5510](./r01-msp430f5525-toolchain-004.md)
