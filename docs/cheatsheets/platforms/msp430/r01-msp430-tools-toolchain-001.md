---
title: "MSP430 工具与低功耗工具链命令速查表：编译错误定位（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗工具链命令速查表：编译错误定位；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# MSP430 工具与低功耗工具链命令速查表：编译错误定位（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：工具链命令（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **编译错误定位**：命令 `msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c`；适用/版本：MSP430-GCC 9.3.1.11；说明：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
2. **读取器件信息** — 执行 `mspdebug tilib "identify"`（mspdebug 0.25）；操作要点：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动；执行前确认端口/目标/权限与环境变量。
3. **功耗测量（EnergyTrace）**：`CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽`；版本边界：TI CCS v12.x / 外部仪表；备注：拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流；失败时先看首个 error/日志，不要反复盲目重试。
4. **Energia 编译/上传**：命令 `energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino`；适用/版本：Energia 1.8.10E23；说明：Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择。
5. **查看大小** — 执行 `msp430-elf-size -A main.elf`（MSP430-GCC 9.3.1.11）；操作要点：Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM；执行前确认端口/目标/权限与环境变量。
6. **mspdebug 运行/复位**：`mspdebug tilib "reset" && mspdebug tilib "run"`；版本边界：mspdebug 0.25；备注：命令可合并 `prog main.hex` 后自动运行；调试时注意 WDT；失败时先看首个 error/日志，不要反复盲目重试。
7. **生成 HEX**：命令 `msp430-elf-objcopy -O ihex main.elf main.hex`；适用/版本：MSP430-GCC 9.3.1.11；说明：烧录文件 .hex/.txt；检查地址范围与器件 Flash/FRAM 容量。
8. **mspdebug 读取/擦除** — 执行 `mspdebug tilib "erase" && mspdebug tilib "prog main.hex"`（mspdebug 0.25）；操作要点：擦除/写入；FR59 FRAM 擦除方式不同；BSL 恢复另需工具；执行前确认端口/目标/权限与环境变量。
9. **FRAM 烧录（FR59）**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / FR59 支持；备注：FRAM 器件烧录注意 BSL/MPU；确认调试器支持 FR59xx；复位后运行；失败时先看首个 error/日志，不要反复盲目重试。
10. **反汇编**：命令 `msp430-elf-objdump -d -S main.elf > main.lst`；适用/版本：MSP430-GCC 9.3.1.11；说明：检查中断向量/优化/时序；调试 HardFault 类（复位循环）。
11. **查看复位/中断** — 执行 `mspdebug tilib "regs" && mspdebug tilib "reset"`（mspdebug 0.25）；操作要点：复位源/PC/SP/SR 寄存器；反复复位查 WDT/电源/复位电路；执行前确认端口/目标/权限与环境变量。
12. **mspdebug 烧录**：`mspdebug tilib "prog main.hex"`；版本边界：mspdebug 0.25 / TI MSP430 USB 驱动；备注：tilib 支持 eZ-FET/MSP-FET；先装 libmsp430.so 与 udev 权限；rf2500 等其他驱动按调试器；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 编译错误定位 | msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c | MSP430-GCC 9.3.1.11 | region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码 |
| 读取器件信息 | mspdebug tilib "identify" | mspdebug 0.25 | 确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动 |
| 功耗测量（EnergyTrace） | CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽 | TI CCS v12.x / 外部仪表 | 拆除调试器与 LED；代码进入 LPM3/4；测平均/峰值电流 |
| Energia 编译/上传 | energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino | Energia 1.8.10E23 | Energia CLI/IDE 支持有限；G2 LaunchPad 需 TI 驱动；板卡/端口选择 |
| 查看大小 | msp430-elf-size -A main.elf | MSP430-GCC 9.3.1.11 | Flash/FRAM/RAM 限制；G2 仅 16KB Flash/512B RAM |
| mspdebug 运行/复位 | mspdebug tilib "reset" && mspdebug tilib "run" | mspdebug 0.25 | 命令可合并 'prog main.hex' 后自动运行；调试时注意 WDT |

## 命令 / 代码片段

```bash
# MSP430 工具与低功耗 常用命令片段（按本表顺序执行）
# 编译错误定位 | MSP430-GCC 9.3.1.11
msp430-elf-gcc -mmcu=msp430g2553 -O2 -Wall -Wextra -Wl,-Map=main.map -o main.elf main.c
# 读取器件信息 | mspdebug 0.25
mspdebug tilib "identify"
# 功耗测量（EnergyTrace） | TI CCS v12.x / 外部仪表
CCS EnergyTrace 或外部 µA 表 + LaunchPad 隔离跳帽
# Energia 编译/上传 | Energia 1.8.10E23
energia --upload --board msp430:g2553 --port /dev/ttyACM0 blink.ino
# 查看大小 | MSP430-GCC 9.3.1.11
msp430-elf-size -A main.elf
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430 工具与低功耗的「编译错误定位」往往牵涉时钟、复用与电平三处约束，MSP430G2553 / F5529 / F6736 / FR5969 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：region overflow 看 .map；未定义中断/寄存器查头文件；WDT 循环查启动代码。
- 边界条件：确认芯片型号/调试器连接；连接失败查 SBW 四线/供电/驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「编译错误定位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「编译错误定位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-msp430-tools-toolchain-005](./r01-msp430-tools-toolchain-005.md)

---

**上一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR5](./r01-msp430-tools-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：GDB 调试（MSP-EXP430G2ET / F](./r01-msp430-tools-toolchain-002.md)
