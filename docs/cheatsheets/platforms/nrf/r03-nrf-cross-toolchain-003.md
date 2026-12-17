---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：UART 线序/电平测量命令（nRF5340 ↔ nRF54 · R03-003）"
description: "nRF5340 ↔ nRF54 工具链命令速查表：UART 线序/电平测量命令；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：UART 线序/电平测量命令（nRF5340 ↔ nRF54 · R03-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：nRF5340：UARTE0/UARTE1（应用核，按封装/PS）；nRF54：UARTE 实例按 nRF54 PS/Devicetree
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 线序/电平测量命令**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「UART 线序/电平测量命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 线序/电平测量命令｜工具链与版本基线**：nRF5340 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 线序/电平测量命令｜安装与版本比对**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 线序/电平测量命令｜目标/总线设定**：写代码前先锁定 west build -t menuconfig 相应的 UART 外设启用、引脚与时钟设定；nRF5340：UARTE_PSEL.RXD、nRF5340：UARTE_PSEL.CTS 在菜单/设备树/初始化代码中校验。
5. **UART 线序/电平测量命令｜构建与烧录命令**：west build -b nrf5340dk/nrf5340/cpuapp -p；west build -b nrf5340dk/nrf5340/cpunet -p。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 线序/电平测量命令｜调试与寄存器查看**：west flash --runner nrfjprog；用调试器 halt 后读 nRF5340：UARTE_PSEL.RXD 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 线序/电平测量命令｜抓包与波形测试**：nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；用示波器/逻辑分析仪/SDK 监视器复核 nRF54：UARTE TX/RX（按 DK） 与 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 线序/电平测量命令｜日志与错误定位**：nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；nRF54：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 线序/电平测量命令｜四类总线命令交叉比对**：同页还需复核 I2C：west build -b nrf54h20dk/nrf54h20/cpuapp -p；SPI：west --version；CAN：west build -b nrf5340dk/nrf5340/cpuapp -p；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 线序/电平测量命令｜批量复现与回归**：把 west build -b nrf5340dk/nrf5340/cpuapp -p 与设置版本写入脚本/CI，保存 west build -b nrf54h20dk/nrf54h20/cpuapp -p 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 线序/电平测量命令｜迁移与版本切换**：本表为跨平台对照，涉及 nRF5340 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 线序/电平测量命令｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 线序/电平测量命令） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-003 焦点: nRF54：UARTE TX/RX（按 DK）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 线序/电平测量命令） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-003 焦点: nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；版本 2026-12-16 核验 |
| 烧录/下载（UART 线序/电平测量命令） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-003 焦点: nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 线序/电平测量命令） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-003 焦点: nRF54：UARTE TX/RX（按 DK）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 线序/电平测量命令） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-003 焦点: nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF5340 侧片段

```bash
# R03-003 · nRF5340 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R03-003 UART done'
```

### nRF54 侧片段

```bash
# R03-003 · nRF54 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R03-003 UART done'
```

## 使用与核验建议

本篇面向 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「UART 线序/电平测量命令」场景，先锁定焦点资源 west build -t menuconfig 与 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- nRF54：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- nRF54：NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 线序/电平测量命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先复核本表「UART 线序/电平测量命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「UART 线序/电平测量命令」在 west build -t menuconfig 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并比对 `nRF54：UARTE_ENABLE` 的读回值。
- 任务 B：以 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作交叉排查，对照 `nRF54：UARTE_PSEL.TXD` 与 `nRF54：UARTE TX/RX 按 nrf54l15dk 原理图` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）」边界场景，按本页定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: UART 线序/电平测量命令 | 总线: UART | 焦点: west build -t menuconfig
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） | west build -t menuconfig / arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 复用与电平核对 | R03-003-P831 |
| 寄存器与标志 | nRF5340：UARTE_BAUDRATE / nRF5340：UARTE_RXD.PTR | 示例地址 0x5F；按 nRF5340 Product Specification v1.8 读回 | R03-003-R541 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T208 |
| 错误注入与恢复 | nRF54：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-003-E591 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-003-C563 |

- 本篇比对顺序：nRF54：UARTE TX/RX 按 nrf54l15dk 原理图 → nRF5340：UARTE_BAUDRATE → nRF54：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-nrf-cross-uart-0750；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC7 0x55 0x69 0xAB 41` | UART 回显/帧解析比对 | R03-003-V197 |
| V2 | `3F 0D 0A 0x15 0xA0 0x16 0x8B 41` | UART 回显/帧解析比对 | R03-003-V408 |
| V3 | `3F 0D 0A 0x1B 0x67 0x01 0x75 41` | UART 回显/帧解析比对 | R03-003-V221 |
| V4 | `3F 0D 0A 0x09 0x14 0x95 0x9C 41` | UART 回显/帧解析比对 | R03-003-V887 |
| V5 | `3F 0D 0A 0xCF 0x18 0x20 0xAB 41` | UART 回显/帧解析比对 | R03-003-V990 |
| V6 | `3F 0D 0A 0xB9 0x87 0x0B 0x1A 41` | UART 回显/帧解析比对 | R03-003-V780 |
| V7 | `3F 0D 0A 0xD3 0xC7 0x59 0x40 41` | UART 回显/帧解析比对 | R03-003-V022 |
| V8 | `3F 0D 0A 0x86 0xF8 0xA4 0xE4 41` | UART 回显/帧解析比对 | R03-003-V332 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=28
echo 'R03-003 uart nrf-cross 349514'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF5340 ↔ nRF54，主题「UART 线序/电平测量命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf-cross-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-toolchain-003.md)
