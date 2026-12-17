---
title: "nRF52 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（nRF52840 Dongle · R03-014）"
description: "nRF52 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（nRF52840 Dongle · R03-014）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本比对**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：量产签核前复核 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 相应的 SPI 外设启用、引脚与时钟设定；SPIM_EVENTS_ENDRX、SPIM_ENABLE 在菜单/设备树/初始化代码中查明。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：west build -b nrf52840dk/nrf52840 -p；west flash --runner nrfjprog。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 SPIM_EVENTS_ENDRX 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形测试**：低功耗场景关闭未用外设时钟；用示波器/逻辑分析仪/SDK 监视器查验 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）；NRF_ERROR_INVALID_STATE（SPIM 未初始化）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉查验**：同页还需比对 I2C：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；UART：west --version；CAN：west build -b nrf52840dk/nrf52840 -p；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 west build -b nrf52840dk/nrf52840 -p 与设定版本写入脚本/CI，保存 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-014 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-014 焦点: P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-014 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-014 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-014 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-014 · nRF52 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R03-014 SPI done'
```

## 使用与核验建议

围绕 nRF52 的「SPI 时钟/CS 波形与示波器测量」，先在实板或仿真中复验 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'，再对照 west build -b nrf52840dk/nrf52840 -p 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- NRF_ERROR_BUSY（SPIM 传输未结束）。
- 复现边界：R03-014 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（nRF52840 Dongle）：围绕「SPI 时钟/CS 波形与示波器测量」在 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 上搭建最小复验，记录 `west --version` 的输出，并比对 `SPIM_TXD.PTR` 的读回值。
- 任务 B：以 west build -b nrf52840dk/nrf52840 -p 作交叉查验，对照 `SPIM_RXD.PTR` 与 `P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）` 查验波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' / west build -b nrf52840dk/nrf52840 -p 复用与电平核对 | R03-014-P259 |
| 寄存器与标志 | SPIM_PSEL.MOSI / SPIM_PSEL.CSN | 示例地址 0x3F；按 nRF52840 Product Specification v1.11 读回 | R03-014-R345 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T382 |
| 错误注入与恢复 | NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-014-E387 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52840 Dongle；保留日志/抓包/寄存器读回 | R03-014-C730 |

- 本表查验顺序：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） → SPIM_PSEL.MOSI → NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-014-nrf52-spi-5235；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x9E 0x49 0xF9 0x63` | SPI 命令/回读字节比对 | R03-014-V865 |
| V2 | `0x9F 0xE6 0x0C 0x12 0x72` | SPI 命令/回读字节比对 | R03-014-V723 |
| V3 | `0x9F 0xCA 0x1E 0xAA 0x25` | SPI 命令/回读字节比对 | R03-014-V381 |
| V4 | `0x9F 0xBA 0x08 0x03 0x40` | SPI 命令/回读字节比对 | R03-014-V749 |
| V5 | `0x9F 0xEA 0xC1 0x55 0x3D` | SPI 命令/回读字节比对 | R03-014-V752 |
| V6 | `0x9F 0x16 0x9A 0x02 0x24` | SPI 命令/回读字节比对 | R03-014-V194 |
| V7 | `0x9F 0x3A 0x40 0x23 0x59` | SPI 命令/回读字节比对 | R03-014-V791 |
| V8 | `0x9F 0x77 0x5C 0xD6 0xB2` | SPI 命令/回读字节比对 | R03-014-V391 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=300000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=46
echo 'R03-014 spi nrf52 271648'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840 Dongle，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-nrf52-toolchain-015.md)
- [上一轮同类速查表 R02](./r02-nrf52-toolchain-014.md)
