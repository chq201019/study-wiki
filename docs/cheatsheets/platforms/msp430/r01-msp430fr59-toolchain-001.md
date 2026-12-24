---
title: "MSP430FR59xx 工具链命令速查表：GCC 编译（MSP430FR5969）"
description: "MSP430FR59xx 工具链命令速查表：GCC 编译；适用 MSP430FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：GCC 编译（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GCC 编译**：命令 `msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
2. **清理/重建** — 执行 `make clean && make -j`（Make 4.x）；操作要点：保留 Makefile 版本与工具链路径；CI 可复现构建；执行前确认端口/目标/权限与环境变量。
3. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。
4. **MSP430Flasher**：命令 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`；适用/版本：MSP430Flasher 1.3；说明：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
5. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 9600`（minicom 2.9）；操作要点：LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
6. **查看大小**：`msp430-elf-size -A main.elf`；版本边界：MSP430-GCC 9.3.1.11；备注：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；失败时先看首个 error/日志，不要反复盲目重试。
7. **mspdebug 运行/复位**：命令 `mspdebug tilib "reset" && mspdebug tilib "run"`；适用/版本：mspdebug 0.25；说明：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT。
8. **FRAM 烧录（FR59）** — 执行 `mspdebug tilib "prog main.hex"`（mspdebug 0.25 / FR59 支持）；操作要点：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；执行前确认端口/目标/权限与环境变量。
9. **编译错误定位**：`msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；版本边界：MSP430-GCC 9.3.1.11；备注：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码；失败时先看首个 error/日志，不要反复盲目重试。
10. **UniFlash 烧录**：命令 `uniflash --config blink.dslite`；适用/版本：TI UniFlash 8.x；说明：图形化/命令行 DSLite；配置器件/调试器/镜像；适合量产/恢复。
11. **功耗测量（EnergyTrace）** — 执行 `CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`（TI CCS v12.x / 外部仪表）；操作要点：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；执行前确认端口/目标/权限与环境变量。
12. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| GCC 编译 | msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf | MSP430-GCC 9.3.1.11 | 需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配 |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 9600 | minicom 2.9 | LaunchPad 虚拟串口 backchannel；波特率/引脚映射按板卡；退出 Ctrl+A Ctrl+Q |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |

## 命令 / 代码片段

```bash
# MSP430FR59xx 常用命令片段（按本表顺序执行）
# GCC 编译 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 清理/重建 | Make 4.x
make clean && make -j
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 9600
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430FR59xx 的「GCC 编译」往往牵涉时钟、复用与电平三处约束，MSP430FR5969 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：需设置 MSP430_GCC_INCLUDE_DIR/器件头文件；-mmcu 与器件匹配。
- 边界条件：保留 Makefile 版本与工具链路径；CI 可复现构建。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「GCC 编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GCC 编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-msp430fr59-toolchain-002](./r01-msp430fr59-toolchain-002.md)

---

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59](./r01-msp430fr59-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 工具链命令速查表：BSL 恢复（MSP430FR5994 ·](./r01-msp430fr59-toolchain-002.md)
