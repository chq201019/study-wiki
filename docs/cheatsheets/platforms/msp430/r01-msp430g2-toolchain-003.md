---
title: "MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）（MSP430G2231）"
description: "MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430G2 LaunchPad 工具链命令速查表：功耗测量（EnergyTrace）（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **功耗测量（EnergyTrace）**：命令 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；适用/版本：TI CCS v12.x / 外部仪表；说明：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
2. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
3. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看大小**：命令 `msp430-elf-size -A main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
5. **GCC 器件支持** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o`（MSP430-GCC 9.3.1.11）；操作要点：确认器件支持/链接脚本；设置头文件路径；FRAM/F5xx mmcu 名称；执行前确认端口/目标/权限与环境变量。
6. **DDL/Device Pack**：`msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；版本边界：MSP430-GCC 9.3.1.11；备注：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
8. **查看复位/中断** — 执行 `mspdebug tilib "regs" && mspdebug tilib "reset"`（mspdebug 0.25）；操作要点：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；执行前确认端口/目标/权限与环境变量。
9. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 9600`；适用/版本：minicom 2.9；说明：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q。
11. **UniFlash 烧录** — 执行 `uniflash --config blink.dslite`（TI UniFlash 8.x）；操作要点：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；执行前确认端口/目标/权限与环境变量。
12. **Energia 编译/上传**：`energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；版本边界：Energia 1.8.10E23；备注：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| GCC 器件支持 | msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o | MSP430-GCC 9.3.1.11 | 确认器件支持/链接脚本；设置头文件路径；FRAM/F5xx mmcu 名称 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |

## 命令 / 代码片段

```bash
# MSP430G2 LaunchPad 常用命令片段（按本表顺序执行）
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
# GCC 器件支持 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -print-file-name=crt0.o
```

## 使用与核验建议

用于 MSP430G2 LaunchPad 项目评审时，可按「功耗测量（EnergyTrace）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430G2231 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流。
- 边界条件：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「功耗测量（EnergyTrace）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「功耗测量（EnergyTrace）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430g2-toolchain-004](./r01-msp430g2-toolchain-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：GCC 编译（MSP430G2452](./r01-msp430g2-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：读取器件信息（MSP430G2553IN](./r01-msp430g2-toolchain-004.md)
