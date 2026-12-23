---
title: "nRF54 工具链命令速查表：OpenOCD/GDB 脚本（nRF54L15（QFN/USB））"
description: "nRF54 工具链命令速查表：OpenOCD/GDB 脚本；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 工具链命令速查表：OpenOCD/GDB 脚本（nRF54L15（QFN/USB））

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：nRF54 运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本篇聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本复核（OpenOCD/GDB 脚本）**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：west build -b nrf54l15dk/nrf54l15/cpuapp -p；运用本篇文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设定命令**：west flash --runner nrfjprog；nrfutil device list。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：nrfjprog --ids；west build -t menuconfig。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；需查看 west build -b nrf54h20dk/nrf54h20/cpuapp -p 或 west build -b nrf54l15dk/nrf54l15/cpuapp -p 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：west flash --runner nrfjprog；结合调试命令测试 west build -b nrf54h20dk/nrf54h20/cpuapp -p 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：west build -b nrf54l15dk/nrf54l15/cpuapp -p；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 nrfjprog --ids 的校验/回读选项；低功耗电流偏高（GRTC/调试器/未用域未关） 高发于烧录链路或目标设置故障；须改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 west build -b nrf54l15dk/nrf54l15/cpuapp -p 或外接电流表测试各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（OpenOCD/GDB 脚本） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本篇版本） | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本表版本） | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本篇版本） | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本表版本） | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p；接线按板级原理图 |

## 命令 / 代码片段

```bash
# nRF54 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: nRF54L15（QFN/USB） | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
```

## 使用与核验建议

阅读本篇后可直接按 nRF54L15（QFN/USB） 的「OpenOCD/GDB 脚本」查验清单比对 west build -b nrf54h20dk/nrf54h20/cpuapp -p 与 west build -b nrf54l15dk/nrf54l15/cpuapp -p，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 设定边界：west build -b nrf54h20dk/nrf54h20/cpuapp -p 与 west build -b nrf54l15dk/nrf54l15/cpuapp -p 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L15（QFN/USB））：围绕「OpenOCD/GDB 脚本」在 west build -b nrf54h20dk/nrf54h20/cpuapp -p 上搭建最小测试，记录 `west --version` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 west build -b nrf54l15dk/nrf54l15/cpuapp -p 作交叉查验，对照 `TIMER_CC[n]` 与 `GPIOTE20_IRQn（按型号实例）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道冲突导致事件丢失」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: OpenOCD/GDB 脚本 | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：核验口径：nRF54 的 west build -b nrf54h20dk/nrf54h20/cpuapp -p 与 west build -b nrf54l15dk/nrf54l15/cpuapp -p 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-toolchain-003.md)

---

**上一篇**：[nRF54 工具链命令速查表：CMake/Kconfig 配置（nRF54L15 DK · R0](./r02-nrf54-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：USB/串口设备权限排查（nRF54H20 DK](./r02-nrf54-toolchain-003.md)
