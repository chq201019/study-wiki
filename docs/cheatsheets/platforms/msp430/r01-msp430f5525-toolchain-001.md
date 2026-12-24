---
title: "MSP430F5525 工具链命令速查表：mspdebug 读取/擦除（MSP430F5525）"
description: "MSP430F5525 工具链命令速查表：mspdebug 读取/擦除；适用 MSP430F5525 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F5525 工具链命令速查表：mspdebug 读取/擦除（MSP430F5525）

> **适用型号/版本**：MSP430F5525（代表型号：MSP430F5525）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5525（MSP430F5525）
- 芯片/内核：16-bit RISC 25 MHz（F552x 子系列）
- 存储/SDK 版本：64–128 KB Flash / 6–8 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430F552x Datasheet SLAS590M（F5525 子型号章节）
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **mspdebug 读取/擦除**：命令 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25；说明：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
2. **清理/重建** — 执行 `make clean && make -j`（Make 4.x）；操作要点：保留 Makefile 版本与工具链路径；CI 可复现构建；执行前确认端口/目标/权限与环境变量。
3. **GCC 编译**：`msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配；失败时先看首个 error/日志，不要反复盲目重试。
4. **mspdebug 烧录**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / TI MSP430 USB 驱动；说明：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
5. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
6. **DDL/Device Pack**：`msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；版本边界：MSP430-GCC 9.3.1.11；备注：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **功耗测量（EnergyTrace）**：命令 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；适用/版本：TI CCS v12.x / 外部仪表；说明：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
8. **反汇编** — 执行 `msp430-elf-objdump -d -S main.elf > main.lst`（MSP430-GCC 9.3.1.11）；操作要点：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；执行前确认端口/目标/权限与环境变量。
9. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。
10. **读取器件信息**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25；说明：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
11. **生成 HEX** — 执行 `msp430-elf-objcopy -O ihex main.elf main.hex`（MSP430-GCC 9.3.1.11）；操作要点：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；执行前确认端口/目标/权限与环境变量。
12. **TCL 自动化（mspdebug）**：`mspdebug tilib -C "prog main.hex" -C "run"`；版本边界：mspdebug 0.25；备注：脚本化烧录/回归；错误码检查；配合 Makefile/CI；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| mspdebug 读取/擦除 | mspdebug tilib "erase" && mspdebug tilib "prog main.hex" | mspdebug 0.25 | 擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具 |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |

## 命令 / 代码片段

```bash
# MSP430F5525 常用命令片段（按本表顺序执行）
# mspdebug 读取/擦除 | mspdebug 0.25
mspdebug tilib "erase" && mspdebug tilib "prog main.hex"
# 清理/重建 | Make 4.x
make clean && make -j
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430f5525 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
```

## 使用与核验建议

本表用于 MSP430F5525 的「mspdebug 读取/擦除」核对：先确认供电/共地与 MSP430F5525 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具。
- 边界条件：保留 Makefile 版本与工具链路径；CI 可复现构建。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5525 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「mspdebug 读取/擦除」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「mspdebug 读取/擦除」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f5525-toolchain-003](./r01-msp430f5525-toolchain-003.md)

---

**上一篇**：[MSP430F5525 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP](./r01-msp430f5525-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 工具链命令速查表：UniFlash 烧录（MSP430F5524 · R](./r01-msp430f5525-toolchain-002.md)
