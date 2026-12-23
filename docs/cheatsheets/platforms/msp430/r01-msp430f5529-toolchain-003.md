---
title: "MSP430F5529 工具链命令速查表：MSP430Flasher（MSP430F5529）"
description: "MSP430F5529 工具链命令速查表：MSP430Flasher；适用 MSP430F5529 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F5529 / MSP430F5529 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
  - "MSP430F5529 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430F5529 工具链命令速查表：MSP430Flasher（MSP430F5529）

> **适用型号/版本**：MSP430F5529（代表型号：MSP430F5529）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5529（MSP430F5529）
- 芯片/内核：16-bit RISC 25 MHz，USB 2.0 Full-Speed
- 存储/SDK 版本：128 KB Flash / 8 KB RAM（F5529）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MSP430Flasher**：命令 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；适用/版本：MSP430Flasher 1.3；说明：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
2. **mspdebug 烧录** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / TI MSP430 USB 驱动）；操作要点：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；执行前确认端口/目标/权限与环境变量。
3. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **BSL 恢复**：命令 `python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt`；适用/版本：TI BSL 工具 / 自定义脚本；说明：JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL。
5. **清理/重建** — 执行 `make clean && make -j`（Make 4.x）；操作要点：保留 Makefile 版本与工具链路径；CI 可复现构建；执行前确认端口/目标/权限与环境变量。
6. **UniFlash 烧录**：`uniflash --config blink.dslite`；版本边界：TI UniFlash 8.x；备注：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复；失败时先看首个 error/日志，不要反复盲目重试。
7. **FRAM 烧录（FR59）**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / FR59 支持；说明：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行。
8. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 9600`（minicom 2.9）；操作要点：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
9. **查看大小**：`msp430-elf-size -A main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；失败时先看首个 error/日志，不要反复盲目重试。
10. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430f5529 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
11. **DDL/Device Pack** — 执行 `msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`（MSP430-GCC 9.3.1.11）；操作要点：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；执行前确认端口/目标/权限与环境变量。
12. **mspdebug 运行/复位**：`mspdebug tilib "reset" && mspdebug tilib "run"`；版本边界：mspdebug 0.25；备注：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| BSL 恢复 | python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt | TI BSL 工具 / 自定义脚本 | JTAG/SBW 锁定时用 BSL；需触发 BSL 序列（RST/TEST 时序）；G2 支持 BSL |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |
| UniFlash 烧录 | uniflash --config blink.dslite | TI UniFlash 8.x | 图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复 |

## 命令 / 代码片段

```bash
# MSP430F5529 常用命令片段（按本表顺序执行）
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# BSL 恢复 | TI BSL 工具 / 自定义脚本
python3 msp430_bsl.py -p /dev/ttyUSB0 -d /dev/ttyACM0 -f main.txt
# 清理/重建 | Make 4.x
make clean && make -j
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430F5529「MSP430Flasher」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430F5529 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
- 边界条件：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F5529 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「MSP430Flasher」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MSP430Flasher」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430f5529-toolchain-006](./r01-msp430f5529-toolchain-006.md)

---

**上一篇**：[MSP430F5529 工具链命令速查表：GDB 调试（MSP430F5529IPN](./r01-msp430f5529-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5529 工具链命令速查表：UniFlash 烧录（MSP430F5528 · R](./r01-msp430f5529-toolchain-004.md)
