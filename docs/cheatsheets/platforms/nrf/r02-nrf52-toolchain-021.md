---
title: "nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52832-DK）"
description: "nRF52 工具链命令速查表：CMake/Kconfig 配置；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：CMake/Kconfig 配置（nRF52832-DK）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：nRF52 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本排查**：west build -t menuconfig；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：west build -b nrf52840dk/nrf52840 -p；使用本篇文档版本查验目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：west flash --runner nrfjprog；nrfjprog --ids。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：nrfutil device list；需查看 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 或 west --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：west flash --runner nrfjprog；结合调试命令测试 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设置**：west build -b nrf52840dk/nrf52840 -p；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：评审与测试时重点看 nrfjprog --eraseall 的校验/回读选项；低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：低频时钟可切 LFXO/LFRC 或合成时钟；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 west build -b nrf52840dk/nrf52840 -p 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设置 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；基于 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设定） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设置） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；接线按板级原理图 |

## 命令 / 代码片段

```bash
# nRF52 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: nRF52832-DK | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） | 核验: 2026-12-16
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「CMake/Kconfig 设定」时，把 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作为入口、west --version 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「CMake/Kconfig 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52832-DK）：围绕「CMake/Kconfig 设定」在 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并比对 `GPIO_IN` 的读回值。
- 任务 B：以 west --version 作交叉查验，对照 `TIMER_BITMODE` 与 `SWI0_EGU0_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「APP_ERROR_CHECK 触发断言/死循环」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52832-DK
# 主题: CMake/Kconfig 配置 | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本篇围绕「CMake/Kconfig 设置」整理，焦点 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-toolchain-001.md)

---

**上一篇**：[nRF52 工具链命令速查表：链接脚本/内存布局检查（nRF52840 Dongle](./r02-nrf52-toolchain-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52840-DK ·](./r02-nrf52-wiring-001.md)
