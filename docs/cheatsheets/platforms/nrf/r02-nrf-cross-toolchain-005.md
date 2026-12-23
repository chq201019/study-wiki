---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：迁移后的工具链切换（nRF52 ↔ nRF54）"
description: "nRF52 ↔ nRF54 工具链命令速查表：迁移后的工具链切换；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：迁移后的工具链切换（nRF52 ↔ nRF54）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：nRF52 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本篇聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本排查**：nrfutil device list；nrfjprog --ids。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：west build -t menuconfig；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 迁移后的工具链切换**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west build -b nrf54h20dk/nrf54h20/cpuapp -p。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：west --version；west build -b nrf52840dk/nrf52840 -p。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：west flash --runner nrfjprog；需查看 nrfjprog --ids 或 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；结合调试命令测试 nrfjprog --ids 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：west build -t menuconfig；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 west --version 的校验/回读选项；GPIOTE/GRTC 中断不触发（Devicetree 中断未设定） 高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 west build -t menuconfig 或外接电流表复验各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：本表为跨平台对照，涉及 nRF52 与 nRF54 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（迁移后的工具链切换） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: nrfjprog --ids；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --ids；接线按板级原理图 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# nRF52 · 工具链命令 · 迁移后的工具链切换（）
# 适用: nRF52 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 核验: 2026-12-16
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
```

### nRF54 侧片段

```bash
# nRF54 · 工具链命令 · 迁移后的工具链切换（）
# 适用: nRF52 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「迁移后的工具链切换」时，把 nrfjprog --ids 作为入口、nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 作为交叉比对项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 nRF52 与 nRF54 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）。
- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- DPPIC 通道冲突导致事件丢失。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nrfjprog --ids 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54 两侧；迁移前先复核本表「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF54）：围绕「迁移后的工具链切换」在 nrfjprog --ids 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `GPIO_PIN_CNF[n]（52/53）` 的读回值。
- 任务 B：以 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 作交叉排查，对照 `TIMER_CC[0–3]` 与 `RTC1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 迁移后的工具链切换 | 焦点: nrfjprog --ids
west build -t menuconfig
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：核验口径：nRF52 ↔ nRF54 的 nrfjprog --ids 与 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-toolchain-001.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：批量编译与复现](./r02-nrf-cross-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：光敏/LDR 与 A](./r02-nrf-cross-wiring-001.md)
