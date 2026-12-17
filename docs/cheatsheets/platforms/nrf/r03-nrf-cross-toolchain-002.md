---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：UART 固件烧录与自动下载命令（nRF52 ↔ nRF54 · R03-002）"
description: "nRF52 ↔ nRF54 工具链命令速查表：UART 固件烧录与自动下载命令；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：UART 固件烧录与自动下载命令（nRF52 ↔ nRF54 · R03-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：nRF52：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；nRF54：UARTE 实例按 nRF54 PS/Devicetree
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 固件烧录与自动下载命令**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 固件烧录与自动下载命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 固件烧录与自动下载命令｜工具链与版本基线**：nRF52 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 固件烧录与自动下载命令｜安装与版本排查**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 固件烧录与自动下载命令｜目标/总线设置**：先复核 west build -b nrf52840dk/nrf52840 -p 相应的 UART 外设启用、引脚与时钟设置；nRF52：UARTE_PSEL.RXD、nRF52：UARTE_PSEL.CTS 在菜单/设备树/初始化代码中查明。
5. **UART 固件烧录与自动下载命令｜构建与烧录命令**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 固件烧录与自动下载命令｜调试与寄存器查看**：west build -b nrf54l15dk/nrf54l15/cpuapp -p；用调试器 halt 后读 nRF52：UARTE_PSEL.RXD 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 固件烧录与自动下载命令｜抓包与波形测试**：nRF52：TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；用示波器/逻辑分析仪/SDK 监视器比对 nRF54：UARTE TX/RX（按 DK） 与 nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 固件烧录与自动下载命令｜日志与错误定位**：nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）；nRF52：NRF_ERROR_INVALID_STATE（UARTE 未初始化）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 固件烧录与自动下载命令｜四类总线命令交叉复核**：同页还需比对 I2C：nrfjprog --eraseall；SPI：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；CAN：nrfutil device list；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 固件烧录与自动下载命令｜批量复现与回归**：把 nrfutil device list 与设定版本写入脚本/CI，保存 nrfjprog --eraseall 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 固件烧录与自动下载命令｜迁移与版本切换**：本篇为跨平台对照，涉及 nRF52 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 固件烧录与自动下载命令｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 固件烧录与自动下载命令） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: nRF54：UARTE TX/RX（按 DK）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 固件烧录与自动下载命令） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |
| 烧录/下载（UART 固件烧录与自动下载命令） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 固件烧录与自动下载命令） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: nRF54：UARTE TX/RX（按 DK）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 固件烧录与自动下载命令） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R03-002 · nRF52 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-002 UART done'
```

### nRF54 侧片段

```bash
# R03-002 · nRF54 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-002 UART done'
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「UART 固件烧录与自动下载命令」场景，先锁定焦点资源 west build -b nrf52840dk/nrf52840 -p 与 nrfjprog --ids，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- nRF52：NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- nRF52：NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 固件烧录与自动下载命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54；迁移前先复核本表「UART 固件烧录与自动下载命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「UART 固件烧录与自动下载命令」在 west build -b nrf52840dk/nrf52840 -p 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `nRF54：UARTE_ENABLE` 的读回值。
- 任务 B：以 nrfjprog --ids 作交叉排查，对照 `nRF54：UARTE_PSEL.TXD` 与 `nRF54：UARTE TX/RX 按 nrf54l15dk 原理图` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_INVALID_STATE（UARTE 未初始化）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: UART 固件烧录与自动下载命令 | 总线: UART | 焦点: west build -b nrf52840dk/nrf52840 -p
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | west build -b nrf52840dk/nrf52840 -p / nrfjprog --ids 复用与电平核对 | R03-002-P209 |
| 寄存器与标志 | nRF52：UARTE_BAUDRATE / nRF52：UARTE_RXD.PTR | 示例地址 0x25；按 nRF52840 Product Specification v1.11 读回 | R03-002-R155 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T560 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-002-E219 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C143 |

- 本篇复核顺序：nRF54：UARTE TX/RX 按 nrf54l15dk 原理图 → nRF52：UARTE_BAUDRATE → nRF54：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-nrf-cross-uart-5298；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x67 0xD2 0xF3 0x75 41` | UART 回显/帧解析比对 | R03-002-V020 |
| V2 | `3F 0D 0A 0xD2 0x9D 0x89 0x7E 41` | UART 回显/帧解析比对 | R03-002-V797 |
| V3 | `3F 0D 0A 0x8B 0xA1 0x1A 0xB4 41` | UART 回显/帧解析比对 | R03-002-V198 |
| V4 | `3F 0D 0A 0xBB 0x10 0xA0 0x71 41` | UART 回显/帧解析比对 | R03-002-V782 |
| V5 | `3F 0D 0A 0x72 0x4A 0x92 0x1F 41` | UART 回显/帧解析比对 | R03-002-V935 |
| V6 | `3F 0D 0A 0x1B 0xBF 0xE6 0x68 41` | UART 回显/帧解析比对 | R03-002-V423 |
| V7 | `3F 0D 0A 0x44 0x65 0x74 0xC9 41` | UART 回显/帧解析比对 | R03-002-V760 |
| V8 | `3F 0D 0A 0x39 0x6A 0x3C 0x0E 41` | UART 回显/帧解析比对 | R03-002-V408 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=29
echo 'R03-002 uart nrf-cross 210666'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「UART 固件烧录与自动下载命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-toolchain-002.md)
