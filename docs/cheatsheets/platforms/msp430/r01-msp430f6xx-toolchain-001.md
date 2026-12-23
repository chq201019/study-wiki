---
title: "MSP430F6xx 工具链命令速查表：TCL 自动化（mspdebug）（MSP430F6736）"
description: "MSP430F6xx 工具链命令速查表：TCL 自动化（mspdebug）；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：TCL 自动化（mspdebug）（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TCL 自动化（mspdebug）**：命令 `mspdebug tilib -C "prog main.hex" -C "run"`；适用/版本：mspdebug 0.25；说明：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
2. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
3. **清理/重建**：`make clean && make -j`；版本边界：Make 4.x；备注：保留 Makefile 版本与工具链路径；CI 可复现构建；失败时先看首个 error/日志，不要反复盲目重试。
4. **Energia 编译/上传**：命令 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；适用/版本：Energia 1.8.10E23；说明：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择。
5. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
6. **查看复位/中断**：`mspdebug tilib "regs" && mspdebug tilib "reset"`；版本边界：mspdebug 0.25；备注：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；失败时先看首个 error/日志，不要反复盲目重试。
7. **mspdebug 烧录**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / TI MSP430 USB 驱动；说明：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
8. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyACM0 -b 9600`；版本边界：minicom 2.9；备注：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **DDL/Device Pack**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；适用/版本：MSP430-GCC 9.3.1.11；说明：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称。
11. **GDB 调试** — 执行 `msp430-elf-gdb main.elf -ex "target remote :2000"`（MSP430-GCC 9.3.1.11 / mspdebug gdbserver）；操作要点：先启动 `mspdebug tilib gdb`；断点/寄存器/内存查看；执行前确认端口/目标/权限与环境变量。
12. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| TCL 自动化（mspdebug） | mspdebug tilib -C "prog main.hex" -C "run" | mspdebug 0.25 | 脚本化烧录/回归；错误码检查；配合 Makefile/CI |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |
| Energia 编译/上传 | energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino | Energia 1.8.10E23 | Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择 |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| 查看复位/中断 | mspdebug tilib "regs" && mspdebug tilib "reset" | mspdebug 0.25 | 复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路 |

## 命令 / 代码片段

```bash
# MSP430F6xx 常用命令片段（按本表顺序执行）
# TCL 自动化（mspdebug） | mspdebug 0.25
mspdebug tilib -C "prog main.hex" -C "run"
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
# 清理/重建 | Make 4.x
make clean && make -j
# Energia 编译/上传 | Energia 1.8.10E23
energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
```

## 使用与核验建议

排查 MSP430F6xx 的「TCL 自动化（mspdebug）」问题时，先对照本表确认 MSP430F6736 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：脚本化烧录/回归；错误码检查；配合 Makefile/CI。
- 边界条件：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「TCL 自动化（mspdebug）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「TCL 自动化（mspdebug）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f6xx-toolchain-004](./r01-msp430f6xx-toolchain-004.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx](./r01-msp430f6xx-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 工具链命令速查表：读取器件信息（MSP430F6779](./r01-msp430f6xx-toolchain-002.md)
