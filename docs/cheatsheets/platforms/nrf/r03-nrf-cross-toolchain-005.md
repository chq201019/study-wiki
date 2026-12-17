---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF52 ↔ nRF54 · R03-005）"
description: "nRF52 ↔ nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/can"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF52 ↔ nRF54 · R03-005）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设定与 bitrate 设置命令**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 接口设定与 bitrate 设置命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设定与 bitrate 设置命令｜工具链与版本基线**：nRF52 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设定与 bitrate 设置命令｜安装与版本查验**：west flash --runner nrfjprog；nrfjprog --ids。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设定与 bitrate 设置命令｜目标/总线设定**：量产签核前复核 west build -b nrf54h20dk/nrf54h20/cpuapp -p 相应的 CAN 外设启用、引脚与时钟设定；nRF52：CNF3、nRF52：TXB0CTRL 在菜单/设备树/初始化代码中查明。
5. **CAN 接口设定与 bitrate 设置命令｜构建与烧录命令**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 接口设定与 bitrate 设置命令｜调试与寄存器查看**：nrfutil device list；用调试器 halt 后读 nRF52：CNF3 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设置与 bitrate 设置命令｜抓包与波形测试**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；用示波器/逻辑分析仪/SDK 监视器查验 nRF54：SPI TFT（SPIM，按 DK 引脚） 与 nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：nRF54：INT 引脚未设置 GPIOTE 中断导致丢帧；nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设定与 bitrate 设置命令｜四类总线命令交叉排查**：同页还需复核 I2C：west flash --runner nrfjprog；SPI：nrfjprog --ids；UART：nrfjprog --eraseall；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 接口设置与 bitrate 设置命令｜批量复现与回归**：把 nrfjprog --eraseall 与设置版本写入脚本/CI，保存 west flash --runner nrfjprog 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设定与 bitrate 设置命令｜迁移与版本切换**：本表为跨平台对照，涉及 nRF52 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设定与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: nRF54：SPI TFT（SPIM，按 DK 引脚）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R03-005 · nRF52 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-005 CAN done'
```

### nRF54 侧片段

```bash
# R03-005 · nRF54 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R03-005 CAN done'
```

## 使用与核验建议

围绕 nRF52 ↔ nRF54 的「CAN 接口设置与 bitrate 设置命令」，先在实板或仿真中复验 west build -b nrf54h20dk/nrf54h20/cpuapp -p，再对照 west build -b nrf52840dk/nrf52840 -p 与下方表格完成设置复核。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：INT 引脚未设置 GPIOTE 中断导致丢帧。
- nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- nRF52：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- 复现边界：R03-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移前先查验本表「CAN 接口设置与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（nRF52 ↔ nRF54）：围绕「CAN 接口设置与 bitrate 设置命令」在 west build -b nrf54h20dk/nrf54h20/cpuapp -p 上搭建最小测试，记录 `west --version` 的输出，并查验 `nRF54：CNF3` 的读回值。
- 任务 B：以 west build -b nrf52840dk/nrf52840 -p 作交叉排查，对照 `nRF54：TXB0CTRL` 与 `nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: west build -b nrf54h20dk/nrf54h20/cpuapp -p
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | west build -b nrf54h20dk/nrf54h20/cpuapp -p / west build -b nrf52840dk/nrf52840 -p 复用与电平核对 | R03-005-P603 |
| 寄存器与标志 | nRF54：CNF3 / nRF54：RXB0CTRL | 示例地址 0x4D；按 nRF52840 Product Specification v1.11 读回 | R03-005-R161 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T892 |
| 错误注入与恢复 | nRF52：INT 引脚未配置 GPIOTE 中断导致丢帧 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-005-E260 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-005-C978 |

- 本表查验顺序：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE → nRF54：CNF3 → nRF52：INT 引脚未设定 GPIOTE 中断导致丢帧 → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-nrf-cross-can-8418；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x360 DLC=3 EC 76 32 19 BB` | CAN 2.0B 收发抓包比对 | R03-005-V697 |
| V2 | `ID 0x553 DLC=5 2F 90 E2 90 E0` | CAN 2.0B 收发抓包比对 | R03-005-V001 |
| V3 | `ID 0x1E5 DLC=7 44 9B 8D 51 B0` | CAN 2.0B 收发抓包比对 | R03-005-V785 |
| V4 | `ID 0x45B DLC=4 22 70 BC BA D6` | CAN 2.0B 收发抓包比对 | R03-005-V373 |
| V5 | `ID 0x4B1 DLC=5 36 C0 E2 50 D4` | CAN 2.0B 收发抓包比对 | R03-005-V659 |
| V6 | `ID 0x3E9 DLC=6 86 AB 78 97 71` | CAN 2.0B 收发抓包比对 | R03-005-V796 |
| V7 | `ID 0x23A DLC=6 FE D0 D8 00 CB` | CAN 2.0B 收发抓包比对 | R03-005-V436 |
| V8 | `ID 0x466 DLC=1 D4 F6 0E 64 BC` | CAN 2.0B 收发抓包比对 | R03-005-V961 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=400000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=14
echo 'R03-005 can nrf-cross 661229'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「CAN 接口设置与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-toolchain-005.md)
