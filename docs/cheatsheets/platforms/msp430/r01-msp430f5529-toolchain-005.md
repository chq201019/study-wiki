---
title: "MSP430F5529 工具链命令速查表：生成 HEX（MSP-EXP430F5529LP）"
description: "MSP430F5529 工具链命令速查表：生成 HEX；适用 MSP-EXP430F5529LP 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F5529 工具链命令速查表：生成 HEX（MSP-EXP430F5529LP）

> **适用型号/版本**：MSP430F5529（代表型号：MSP-EXP430F5529LP）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430F5529LP（MSP430F5529）
- 芯片/内核：16-bit RISC 25 MHz，USB 2.0 Full-Speed
- 存储/SDK 版本：128 KB Flash / 8 KB RAM（F5529）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
2. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
3. **BSL 恢复**：`python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；版本边界：TI BSL 工具 / 自定义脚本；备注：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL；失败时先看首个 error/日志，不要反复盲目重试。
4. **读取器件信息**：命令 `mspdebug tilib "identify"`；适用/版本：mspdebug 0.25；说明：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
5. **编译错误定位** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`（MSP430-GCC 9.3.1.11）；操作要点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；执行前确认端口/目标/权限与环境变量。
6. **DDL/Device Pack**：`msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；版本边界：MSP430-GCC 9.3.1.11；备注：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **CCS 无头构建**：命令 `eclipse -nosplash -application com.ti.ccstudio.apps.projectBuild -ccs.projects blink -ccs.configuration Debug`；适用/版本：TI CCS v12.x；说明：CCS 安装路径/workspace；headless build 需正确 workspace；输出 .out/.txt。
8. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
9. **mspdebug 读取/擦除**：`mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25；备注：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 9600`；适用/版本：minicom 2.9；说明：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q。
11. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
12. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| 编译错误定位 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c | MSP430-GCC 9.3.1.11 | region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码 |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |

## 命令 / 代码片段

```bash
# MSP430F5529 常用命令片段（按本表顺序执行）
# 生成 HEX | MSP430-GCC 9.3.1.11
msp430-elf-objcopy -O ihex main.elf main.hex
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
# 编译错误定位 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c
```

## 使用与核验建议

本表用于 MSP430F5529 的「生成 HEX」核对：先确认供电/共地与 MSP-EXP430F5529LP 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
- 边界条件：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5529 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「生成 HEX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「生成 HEX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f5529-toolchain-004](./r01-msp430f5529-toolchain-004.md)

---

**上一篇**：[MSP430F5529 工具链命令速查表：UniFlash 烧录（MSP430F5528 · R](./r01-msp430f5529-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：反汇编（MSP430F5529IPN](./r01-msp430f5529-toolchain-006.md)
