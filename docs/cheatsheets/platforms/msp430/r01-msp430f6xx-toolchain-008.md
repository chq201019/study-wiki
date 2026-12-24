---
title: "MSP430F6xx 工具链命令速查表：查看大小（MSP430F67791）"
description: "MSP430F6xx 工具链命令速查表：查看大小；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F6xx 工具链命令速查表：查看大小（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看大小**：命令 `msp430-elf-size -A main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
2. **生成 HEX** — 执行 `msp430-elf-objcopy -O ihex main.elf main.hex`（MSP430-GCC 9.3.1.11）；操作要点：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量；执行前确认端口/目标/权限与环境变量。
3. **CCS 无头构建**：`eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；版本边界：TI CCS v12.x；备注：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt；失败时先看首个 error/日志，不要反复盲目重试。
4. **FRAM 烧录（FR59）**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / FR59 支持；说明：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
5. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
6. **BSL 恢复**：`python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；版本边界：TI BSL 工具 / 自定义脚本；备注：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；失败时先看首个 error/日志，不要反复盲目重试。
7. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 9600`；适用/版本：minicom 2.9；说明：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q。
8. **编译错误定位** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`（MSP430-GCC 9.3.1.11）；操作要点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；执行前确认端口/目标/权限与环境变量。
9. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看复位/中断**：命令 `mspdebug tilib "regs" && mspdebug tilib "reset"`；适用/版本：mspdebug 0.25；说明：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路。
11. **清理/重建** — 执行 `make clean && make -j`（Make 4.x）；操作要点：保留 Makefile 版本与工具链路径；CI 可复现构建；执行前确认端口/目标/权限与环境变量。
12. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |
| CCS 无头构建 | eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug | TI CCS v12.x | CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt |
| FRAM 烧录（FR59） | mspdebug tilib "prog main.hex" | mspdebug 0.25 / FR59 支持 | FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |

## 命令 / 代码片段

```bash
# MSP430F6xx 常用命令片段（按本表顺序执行）
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
# 生成 HEX | MSP430-GCC 9.3.1.11
msp430-elf-objcopy -O ihex main.elf main.hex
# CCS 无头构建 | TI CCS v12.x
eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug
# FRAM 烧录（FR59） | mspdebug 0.25 / FR59 支持
mspdebug tilib "prog main.hex"
# DDL/Device Pack | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...
```

## 使用与核验建议

用于 MSP430F6xx 项目评审时，可按「查看大小」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430F67791 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
- 边界条件：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「查看大小」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看大小」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f6xx-toolchain-003](./r01-msp430f6xx-toolchain-003.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：编译错误定位（MSP430F6638](./r01-msp430f6xx-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：INA219 / ADS1115（MSP430F6736](./r01-msp430f6xx-wiring-001.md)
