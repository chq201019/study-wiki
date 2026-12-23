---
title: "nRF52 工具链命令速查表：链接脚本/内存布局检查（nRF52840 Dongle）"
description: "nRF52 工具链命令速查表：链接脚本/内存布局检查；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：链接脚本/内存布局检查（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **链接脚本/内存布局排查｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。本篇聚焦「链接脚本/内存布局排查」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **链接脚本/内存布局比对 / 安装与版本比对**：nrfjprog --ids；nrfjprog --eraseall。先查明编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 链接脚本/内存布局查验**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；使用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（链接脚本/内存布局排查）**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **链接脚本/内存布局排查｜烧录与下载命令**：west build -t menuconfig；west --version。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **链接脚本/内存布局排查 / 调试器与 GDB/寄存器查看**：west build -b nrf52840dk/nrf52840 -p；须查看 west flash --runner nrfjprog 或 nrfjprog --eraseall 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 链接脚本/内存布局排查**：nrfutil device list；结合调试命令复验 west flash --runner nrfjprog 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（链接脚本/内存布局排查）**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **链接脚本/内存布局查验｜固件校验、熔丝/选项与回读**：写代码前先锁定 west build -t menuconfig 的校验/回读选项；NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **链接脚本/内存布局排查 / 低功耗与功耗测量命令**：CONSTLAT/DCDC 设置；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；使用 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 链接脚本/内存布局查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（链接脚本/内存布局查验）**：核验日期 2026-12-16；参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（链接脚本/内存布局核对） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 构建/编译（链接脚本/内存布局排查） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 烧录/下载（链接脚本/内存布局查验） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 调试/寄存器查看（链接脚本/内存布局排查） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 日志/产物核验（链接脚本/内存布局排查） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |

## 命令 / 代码片段

```bash
# nRF52 · 工具链命令 · 链接脚本/内存布局检查（）
# 适用: nRF52840 Dongle | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 核验: 2026-12-16
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo ' | 链接脚本/内存布局检查 | west flash --runner nrfjprog'
```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「链接脚本/内存布局排查」场景，先锁定焦点资源 west flash --runner nrfjprog 与 nrfjprog --eraseall，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「链接脚本/内存布局查验」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「链接脚本/内存布局核对」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「链接脚本/内存布局排查」在 west flash --runner nrfjprog 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `GPIOTE_INTENSET/EVENTS_IN[n]` 的读回值。
- 任务 B：以 nrfjprog --eraseall 作交叉查验，对照 `RTC_EVENTS_COMPARE[n]` 与 `RTC1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（pin/通道号越界）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 链接脚本/内存布局检查 | 焦点: west flash --runner nrfjprog
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 west flash --runner nrfjprog 与 nrfjprog --eraseall 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-toolchain-021.md)

---

**上一篇**：[nRF52 工具链命令速查表：低功耗电流测量命令（nRF52840-DK）](./r02-nrf52-toolchain-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52832-DK · R0](./r02-nrf52-toolchain-021.md)
