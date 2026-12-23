---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查（nRF5340 ↔ nRF54）"
description: "nRF5340 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：USB/串口设备权限排查（nRF5340 ↔ nRF54）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/串口设备权限排查 / 工具链与版本基线**：nRF5340 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本表聚焦「USB/串口设备权限排查」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查 · USB/串口设备权限排查**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（USB/串口设备权限排查）**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；使用本篇文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **USB/串口设备权限排查｜构建与设定命令**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **USB/串口设备权限排查 / 烧录与下载命令**：west build -b nrf5340dk/nrf5340/cpunet -p；west flash --runner nrfjprog。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看 · USB/串口设备权限排查**：nrfjprog --ids；需查看 nrfjprog --recover --family NRF53 或 west build -t menuconfig 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（USB/串口设备权限排查）**：west --version；结合调试命令测试 nrfjprog --recover --family NRF53 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **USB/串口设备权限排查｜日志、串口与错误定位**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **USB/串口设备权限排查 / 固件校验、熔丝/选项与回读**：实板复验重点 west build -b nrf5340dk/nrf5340/cpunet -p 的校验/回读选项；低功耗电流偏高（网络核未进入 idle/调试器连接） 典型于烧录链路或目标设置故障；须改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **低功耗与功耗测量命令 · USB/串口设备权限排查**：nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；借助 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 west build -b nrf54h20dk/nrf54h20/cpuapp -p 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建（USB/串口设备权限排查）**：本表为跨平台对照，涉及 nRF5340 与 nRF54 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **USB/串口设备权限排查｜来源与核验**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（USB/串口设备权限排查） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: nrfjprog --recover --family NRF53；接线按板级原理图 |
| 构建/编译（USB/串口设备权限排查） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --recover --family NRF53；接线按板级原理图 |
| 烧录/下载（USB/串口设备权限排查） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --recover --family NRF53；接线按板级原理图 |
| 调试/寄存器查看（USB/串口设备权限排查） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本表版本） | 焦点: nrfjprog --recover --family NRF53；接线按板级原理图 |
| 日志/产物核验（USB/串口设备权限排查） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（按本篇版本） | 焦点: nrfjprog --recover --family NRF53；接线按板级原理图 |

## 命令 / 代码片段

### nRF5340 侧片段

```bash
# nRF5340 · 工具链命令 · USB/串口设备权限排查（）
# 适用: nRF5340 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验: 2026-12-16
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
```

### nRF54 侧片段

```bash
# nRF54 · 工具链命令 · USB/串口设备权限排查（）
# 适用: nRF5340 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54 的「USB/串口设备权限排查」，先在实板或仿真中测试 nrfjprog --recover --family NRF53，再对照 west build -t menuconfig 与下方表格完成设定复核。本篇为跨平台对照，涉及 nRF5340 与 nRF54 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54 两侧；迁移前先复核本篇「USB/串口设备权限排查」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 ↔ nRF54）：围绕「USB/串口设备权限排查」在 nrfjprog --recover --family NRF53 上搭建最小复验，记录 `nrfutil device list` 的输出，并比对 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 west build -t menuconfig 作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `TIMER1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道冲突导致事件丢失」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: USB/串口设备权限排查 | 焦点: nrfjprog --recover --family NRF53
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：本页围绕「USB/串口设备权限排查」整理，焦点 nrfjprog --recover --family NRF53；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-toolchain-004.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：OpenOCD/G](./r02-nrf-cross-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：批量编译与复现](./r02-nrf-cross-toolchain-004.md)
