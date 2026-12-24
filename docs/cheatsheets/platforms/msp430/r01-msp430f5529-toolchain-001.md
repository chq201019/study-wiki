---
title: "MSP430F5529 工具链命令速查表：TCL 自动化（mspdebug）（MSP-EXP430F5529LP）"
description: "MSP430F5529 工具链命令速查表：TCL 自动化（mspdebug）；适用 MSP-EXP430F5529LP 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP-EXP430F5529LP / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "MSP430F5529 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5529 工具链命令速查表：TCL 自动化（mspdebug）（MSP-EXP430F5529LP）

> **适用型号/版本**：MSP430F5529（代表型号：MSP-EXP430F5529LP）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP（MSP430F5529）
- 芯片/内核：16-bit RISC 25 MHz，USB 2.0 Full-Speed
- 存储/SDK 版本：128 KB Flash / 8 KB RAM（F5529）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TCL 自动化（mspdebug）**：命令 `mspdebug tilib -C "prog main.hex" -C "run"`；适用/版本：mspdebug 0.25；说明：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
2. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
3. **生成 HEX**：`msp430-elf-objcopy -O ihex main.elf main.hex`；版本边界：MSP430-GCC 9.3.1.11；备注：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；失败时先看首个 error/日志，不要反复盲目重试。
4. **编译错误定位**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；适用/版本：MSP430-GCC 9.3.1.11；说明：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
5. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
6. **清理/重建**：`make clean && make -j`；版本边界：Make 4.x；备注：保留 Makefile 版本与工具链路径；CI 可复现构建；失败时先看首个 error/日志，不要反复盲目重试。
7. **GDB 调试**：命令 `msp430-elf-gdb main.elf -ex "target remote :2000"`；适用/版本：MSP430-GCC 9.3.1.11 / mspdebug gdbserver；说明：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看。
8. **UniFlash 烧录** — 执行 `uniflash --config blink.dslite`（TI UniFlash 8.x）；操作要点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；执行前确认端口/目标/权限与环境变量。
9. **MSP430Flasher**：`MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；版本边界：MSP430Flasher 1.3；备注：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；失败时先看首个 error/日志，不要反复盲目重试。
10. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5529 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
11. **mspdebug 烧录** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / TI MSP430 USB 驱动）；操作要点：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；执行前确认端口/目标/权限与环境变量。
12. **BSL 恢复**：`python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；版本边界：TI BSL 工具 / 自定义脚本；备注：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| TCL 自动化（mspdebug） | mspdebug tilib -C "prog main.hex" -C "run" | mspdebug 0.25 | 脚本化烧录/回归；错误码检查；配合 Makefile/CI |
| FRAM 烧录（FR59） | mspdebug tilib "prog main.hex" | mspdebug 0.25 / FR59 支持 | FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行 |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |
| 编译错误定位 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c | MSP430-GCC 9.3.1.11 | region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |

## 命令 / 代码片段

```bash
# MSP430F5529 常用命令片段（按本表顺序执行）
# TCL 自动化（mspdebug） | mspdebug 0.25
mspdebug tilib -C "prog main.hex" -C "run"
# FRAM 烧录（FR59） | mspdebug 0.25 / FR59 支持
mspdebug tilib "prog main.hex"
# 生成 HEX | MSP430-GCC 9.3.1.11
msp430-elf-objcopy -O ihex main.elf main.hex
# 编译错误定位 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c
# DDL/Device Pack | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...
```

## 使用与核验建议

用于 MSP430F5529 项目评审时，可按「TCL 自动化（mspdebug）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP-EXP430F5529LP 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
- 边界条件：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5529 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「TCL 自动化（mspdebug）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「TCL 自动化（mspdebug）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430F5529 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59](./r01-msp430f5529-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：GDB 调试（MSP430F5529IPN](./r01-msp430f5529-toolchain-002.md)
