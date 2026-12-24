---
title: "MSP430 工具与低功耗工具链命令速查表：DDL/Device Pack（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗工具链命令速查表：DDL/Device Pack；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430 工具与低功耗工具链命令速查表：DDL/Device Pack（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DDL/Device Pack**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；适用/版本：MSP430-GCC 9.3.1.11；说明：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
2. **GCC 编译** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`（MSP430-GCC 9.3.1.11）；操作要点：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配；执行前确认端口/目标/权限与环境变量。
3. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
5. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 9600`（minicom 2.9）；操作要点：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
6. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。
7. **FRAM 烧录（FR59）**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / FR59 支持；说明：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
8. **BSL 恢复** — 执行 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`（TI BSL 工具 / 自定义脚本）；操作要点：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；执行前确认端口/目标/权限与环境变量。
9. **TCL 自动化（mspdebug）**：`mspdebug tilib -C "prog main.hex" -C "run"`；版本边界：mspdebug 0.25；备注：脚本化烧录/回归；错误码检查；配合 Makefile/CI；失败时先看首个 error/日志，不要反复盲目重试。
10. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
11. **CCS 无头构建** — 执行 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`（TI CCS v12.x）；操作要点：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；执行前确认端口/目标/权限与环境变量。
12. **MSP430Flasher**：`MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；版本边界：MSP430Flasher 1.3；备注：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 9600 | minicom 2.9 | LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |

## 命令 / 代码片段

```bash
# MSP430 工具与低功耗 常用命令片段（按本表顺序执行）
# DDL/Device Pack | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# 查看复位/中断 | mspdebug 0.25
mspdebug tilib "regs" && mspdebug tilib "reset"
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 9600
```

## 使用与核验建议

把本表当作 MSP430 工具与低功耗的「DDL/Device Pack」检查单：硬件上先查 MSP430G2553 / F5529 / F6736 / FR5969 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
- 边界条件：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「DDL/Device Pack」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DDL/Device Pack」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430-tools-toolchain-005](./r01-msp430-tools-toolchain-005.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：GDB 调试（MSP-EXP430G2ET / F](./r01-msp430-tools-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：mspdebug 烧录（MSP-EXP430G2E](./r01-msp430-tools-toolchain-004.md)
