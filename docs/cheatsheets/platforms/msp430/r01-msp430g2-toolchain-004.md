---
title: "MSP430G2 LaunchPad 工具链命令速查表：读取器件信息（MSP430G2553IN20）"
description: "MSP430G2 LaunchPad 工具链命令速查表：读取器件信息；适用 MSP430G2553IN20 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553IN20 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：读取器件信息（MSP430G2553IN20）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2553IN20）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553IN20（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **读取器件信息**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25；说明：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
2. **mspdebug 烧录** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / TI MSP430 USB 驱动）；操作要点：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；执行前确认端口/目标/权限与环境变量。
3. **查看复位/中断**：`mspdebug tilib "regs" && mspdebug tilib "reset"`；版本边界：mspdebug 0.25；备注：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；失败时先看首个 error/日志，不要反复盲目重试。
4. **TCL 自动化（mspdebug）**：命令 `mspdebug tilib -C "prog main.hex" -C "run"`；适用/版本：mspdebug 0.25；说明：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
5. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
6. **MSP430Flasher**：`MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；版本边界：MSP430Flasher 1.3；备注：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；失败时先看首个 error/日志，不要反复盲目重试。
7. **BSL 恢复**：命令 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；适用/版本：TI BSL 工具 / 自定义脚本；说明：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
8. **反汇编** — 执行 `msp430-elf-objdump -d -S main.elf > main.lst`（MSP430-GCC 9.3.1.11）；操作要点：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；执行前确认端口/目标/权限与环境变量。
9. **CCS 无头构建**：`eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；版本边界：TI CCS v12.x；备注：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；失败时先看首个 error/日志，不要反复盲目重试。
10. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
11. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
12. **GCC 编译**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |
| TCL 自动化（mspdebug） | mspdebug tilib -C "prog main.hex" -C "run" | mspdebug 0.25 | 脚本化烧录/回归；错误码检查；配合 Makefile/CI |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |

## 命令 / 代码片段

```bash
# MSP430G2 LaunchPad 常用命令片段（按本表顺序执行）
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# 查看复位/中断 | mspdebug 0.25
mspdebug tilib "regs" && mspdebug tilib "reset"
# TCL 自动化（mspdebug） | mspdebug 0.25
mspdebug tilib -C "prog main.hex" -C "run"
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
```

## 使用与核验建议

排查 MSP430G2 LaunchPad 的「读取器件信息」问题时，先对照本表确认 MSP430G2553IN20 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
- 边界条件：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「读取器件信息」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「读取器件信息」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430g2-toolchain-006](./r01-msp430g2-toolchain-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）（MS](./r01-msp430g2-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：反汇编（MSP-EXP430G2ET (](./r01-msp430g2-toolchain-005.md)
