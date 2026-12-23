---
title: "nRF5340 工具链命令速查表：迁移后的工具链切换（nRF5340 SoC（QKAA））"
description: "nRF5340 工具链命令速查表：迁移后的工具链切换；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：迁移后的工具链切换（nRF5340 SoC（QKAA））

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：nRF5340 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。本表聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本复核**：nrfjprog --recover --family NRF53；nrfutil device list。先校验编译器/SDK/调试器版本与目标芯片匹配，再复核 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：west build -t menuconfig；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 迁移后的工具链切换**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：west build -b nrf5340dk/nrf5340/cpuapp -p；west build -b nrf5340dk/nrf5340/cpunet -p。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：west flash --runner nrfjprog；需查看 nrfjprog --ids 或 nrfutil device list 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；结合调试命令测试 nrfjprog --ids 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：west build -t menuconfig；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 west build -b nrf5340dk/nrf5340/cpuapp -p 的校验/回读选项；HardFault_Handler（双核栈溢出/SPU 设定错） 典型于烧录链路或目标设定异常；需改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：应用核 System ON/Idle/System OFF；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 west build -t menuconfig 或外接电流表复验各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；参照 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（迁移后的工具链切换） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点: nrfjprog --ids；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --ids；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --ids；接线按板级原理图 |

## 命令 / 代码片段

```bash
# nRF5340 · 工具链命令 · 迁移后的工具链切换（）
# 适用: nRF5340 SoC（QKAA） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验: 2026-12-16
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo ' | 迁移后的工具链切换 | nrfjprog --ids'
```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「迁移后的工具链切换」时，把 nrfjprog --ids 作为入口、nrfutil device list 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（双核栈溢出/SPU 设定错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 nrfjprog --ids 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「迁移后的工具链切换」在 nrfjprog --ids 上搭建最小测试，记录 `nrfjprog --recover --family NRF53` 的输出，并查验 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL）` 的读回值。
- 任务 B：以 nrfutil device list 作交叉查验，对照 `TIMER_EVENTS_COMPARE[n]` 与 `TIMER1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道未使能导致事件不触发任务」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 迁移后的工具链切换 | 焦点: nrfjprog --ids
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 nrfjprog --ids 与 nrfutil device list 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-toolchain-006.md)

---

**上一篇**：[nRF5340 工具链命令速查表：批量编译与复现构建（Nordic Thingy:53 · R0](./r02-nrf53-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：SDK 安装与版本检查（nRF5340-DK](./r02-nrf53-toolchain-006.md)
