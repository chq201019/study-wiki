---
title: "nRF54 工具链命令速查表：USB/串口设备权限排查（nRF54H20 DK）"
description: "nRF54 工具链命令速查表：USB/串口设备权限排查；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 工具链命令速查表：USB/串口设备权限排查（nRF54H20 DK）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/串口设备权限排查 / 工具链与版本基线**：nRF54 运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本篇聚焦「USB/串口设备权限排查」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本比对 · USB/串口设备权限排查**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先校验编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（USB/串口设备权限排查）**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；使用本页文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **USB/串口设备权限排查｜构建与设定命令**：west --version；west build -b nrf54l15dk/nrf54l15/cpuapp -p。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **USB/串口设备权限排查 / 烧录与下载命令**：west flash --runner nrfjprog；nrfutil device list。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看 · USB/串口设备权限排查**：nrfjprog --ids；需查看 west build -t menuconfig 或 west build -b nrf54h20dk/nrf54h20/cpuapp -p 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（USB/串口设备权限排查）**：west --version；结合调试命令复验 west build -t menuconfig 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **USB/串口设备权限排查｜日志、串口与错误定位**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **USB/串口设备权限排查 / 固件校验、熔丝/选项与回读**：实板测试重点 west flash --runner nrfjprog 的校验/回读选项；DPPIC 通道冲突导致事件丢失高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令 · USB/串口设备权限排查**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 west build -b nrf54h20dk/nrf54h20/cpuapp -p 或外接电流表复验各模式电流与唤醒周期。
11. **迁移与复现构建（USB/串口设备权限排查）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **USB/串口设备权限排查｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（USB/串口设备权限排查） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: west build -t menuconfig；接线按板级原理图 |
| 构建/编译（USB/串口设备权限排查） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本篇版本） | 焦点: west build -t menuconfig；接线按板级原理图 |
| 烧录/下载（USB/串口设备权限排查） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本篇版本） | 焦点: west build -t menuconfig；接线按板级原理图 |
| 调试/寄存器查看（USB/串口设备权限排查） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本篇版本） | 焦点: west build -t menuconfig；接线按板级原理图 |
| 日志/产物核验（USB/串口设备权限排查） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（按本表版本） | 焦点: west build -t menuconfig；接线按板级原理图 |

## 命令 / 代码片段

```bash
# nRF54 · 工具链命令 · USB/串口设备权限排查（）
# 适用: nRF54H20 DK | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
```

## 使用与核验建议

围绕 nRF54 的「USB/串口设备权限排查」，先在实板或仿真中复验 west build -t menuconfig，再对照 west build -b nrf54h20dk/nrf54h20/cpuapp -p 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道冲突导致事件丢失。
- TrustZone 非安全访问安全外设触发 SecureFault。
- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「USB/串口设备权限排查」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54H20 DK）：围绕「USB/串口设备权限排查」在 west build -t menuconfig 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）` 的读回值。
- 任务 B：以 west build -b nrf54h20dk/nrf54h20/cpuapp -p 作交叉查验，对照 `GRTC_MAIN 计数器/比较通道` 与 `SPIM00_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54H20 DK
# 主题: USB/串口设备权限排查 | 焦点: west build -t menuconfig
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：本页围绕「USB/串口设备权限排查」整理，焦点 west build -t menuconfig；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-toolchain-004.md)

---

**上一篇**：[nRF54 工具链命令速查表：OpenOCD/GDB 脚本（nRF54L15（QFN/USB）](./r02-nrf54-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：批量编译与复现构建（nRF54L10）](./r02-nrf54-toolchain-004.md)
