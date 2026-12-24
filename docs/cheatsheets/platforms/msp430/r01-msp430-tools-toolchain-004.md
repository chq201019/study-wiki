---
title: "MSP430 工具与低功耗工具链命令速查表：mspdebug 烧录（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗工具链命令速查表：mspdebug 烧录；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430 工具与低功耗工具链命令速查表：mspdebug 烧录（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **mspdebug 烧录**：命令 `mspdebug tilib "prog main.hex"`；适用/版本：mspdebug 0.25 / TI MSP430 USB 驱动；说明：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
2. **MSP430Flasher** — 执行 `MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]`（MSP430Flasher 1.3）；操作要点：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限；执行前确认端口/目标/权限与环境变量。
3. **清理/重建**：`make clean && make -j`；版本边界：Make 4.x；备注：保留 Makefile 版本与工具链路径；CI 可复现构建；失败时先看首个 error/日志，不要反复盲目重试。
4. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
5. **mspdebug 运行/复位** — 执行 `mspdebug tilib "reset" && mspdebug tilib "run"`（mspdebug 0.25）；操作要点：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；执行前确认端口/目标/权限与环境变量。
6. **DDL/Device Pack**：`msp430-elf-gcc -mmcu=msp430g2553 -L$MSP430_GCC_LIB ... -l...`；版本边界：MSP430-GCC 9.3.1.11；备注：器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称；失败时先看首个 error/日志，不要反复盲目重试。
7. **编译错误定位**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；适用/版本：MSP430-GCC 9.3.1.11；说明：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
8. **Energia 编译/上传** — 执行 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`（Energia 1.8.10E23）；操作要点：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择；执行前确认端口/目标/权限与环境变量。
9. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看大小**：命令 `msp430-elf-size -A main.elf`；适用/版本：MSP430-GCC 9.3.1.11；说明：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM。
11. **查看复位/中断** — 执行 `mspdebug tilib "regs" && mspdebug tilib "reset"`（mspdebug 0.25）；操作要点：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；执行前确认端口/目标/权限与环境变量。
12. **反汇编**：`msp430-elf-objdump -d -S main.elf > main.lst`；版本边界：MSP430-GCC 9.3.1.11；备注：检查中断向量/优化/时序；调试 HardFault 类（复位循环）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| mspdebug 烧录 | mspdebug tilib "prog main.hex" | mspdebug 0.25 / TI MSP430 USB 驱动 | tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器 |
| MSP430Flasher | MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC] | MSP430Flasher 1.3 | TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限 |
| 清理/重建 | make clean && make -j | Make 4.x | 保留 Makefile 版本与工具链路径；CI 可复现构建 |
| 生成 HEX | msp430-elf-objcopy -O ihex main.elf main.hex | MSP430-GCC 9.3.1.11 | 烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量 |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |
| DDL/Device Pack | msp430-elf-gcc -mmcu=msp430g2553 -L\$MSP430_GCC_LIB ... -l... | MSP430-GCC 9.3.1.11 | 器件头文件/链接脚本/启动文件；查 GCC 支持的 -mmcu 名称 |

## 命令 / 代码片段

```bash
# MSP430 工具与低功耗 常用命令片段（按本表顺序执行）
# mspdebug 烧录 | mspdebug 0.25 / TI MSP430 USB 驱动
mspdebug tilib "prog main.hex"
# MSP430Flasher | MSP430Flasher 1.3
MSP430Flasher -n MSP430G2553 -w main.txt -v -g -z [VCC]
# 清理/重建 | Make 4.x
make clean && make -j
# 生成 HEX | MSP430-GCC 9.3.1.11
msp430-elf-objcopy -O ihex main.elf main.hex
# mspdebug 运行/复位 | mspdebug 0.25
mspdebug tilib "reset" && mspdebug tilib "run"
```

## 使用与核验建议

在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上落实「mspdebug 烧录」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器。
- 边界条件：TI 官方命令行；Windows/Linux；-g 运行，-z 复位；驱动/权限。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「mspdebug 烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「mspdebug 烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430-tools-toolchain-002](./r01-msp430-tools-toolchain-002.md)

---

**上一篇**：[MSP430 工具与低功耗工具链命令速查表：DDL/Device Pack（MSP430G25](./r01-msp430-tools-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：BSL 恢复（MSP430G2553 / F552](./r01-msp430-tools-toolchain-005.md)
