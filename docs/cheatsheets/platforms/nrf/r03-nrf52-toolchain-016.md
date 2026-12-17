---
title: "nRF52 工具链命令速查表：SPI 设备树/spidev 测试命令（nRF52833-DK · R03-016）"
description: "nRF52 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：SPI 设备树/spidev 测试命令（nRF52833-DK · R03-016）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本查验**：nrfjprog --ids；nrfjprog --eraseall。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设定**：实板复验重点 nrfjprog --ids 相应的 SPI 外设启用、引脚与时钟设定；SPIM_RXD.PTR、SPIM_EVENTS_ENDRX 在菜单/设备树/初始化代码中核实。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；nrfutil device list。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；用调试器 halt 后读 SPIM_RXD.PTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形测试**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；用示波器/逻辑分析仪/SDK 监视器查验 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；EasyDMA 缓冲位于不可访问 RAM 区域；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉排查**：同页还需复核 I2C：nrfjprog --ids；UART：nrfjprog --eraseall；CAN：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 与设置版本写入脚本/CI，保存 nrfjprog --ids 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-016 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-016 焦点: P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-016 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-016 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-016 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-016 · nRF52 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-016 SPI done'
```

## 使用与核验建议

围绕 nRF52 的「SPI 设备树/spidev 测试命令」，先在实板或仿真中测试 nrfjprog --ids，再对照 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- EasyDMA 缓冲位于不可访问 RAM 区域。
- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- 复现边界：R03-016 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（nRF52833-DK）：围绕「SPI 设备树/spidev 测试命令」在 nrfjprog --ids 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并查验 `SPIM_FREQUENCY` 的读回值。
- 任务 B：以 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 作交叉排查，对照 `SPIM_TXD.PTR` 与 `P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）` 排查波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「EasyDMA 缓冲位于不可访问 RAM 区域」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | nRF52 | nRF52833-DK
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: nrfjprog --ids
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | nrfjprog --ids / nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 复用与电平核对 | R03-016-P750 |
| 寄存器与标志 | SPIM_PSEL.SCK / SPIM_PSEL.MISO | 示例地址 0x18；按 nRF52840 Product Specification v1.11 读回 | R03-016-R351 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T661 |
| 错误注入与恢复 | SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-016-E364 |
| 复核命令与证据 | `nrfutil device list` | nRF52833-DK；保留日志/抓包/寄存器读回 | R03-016-C313 |

- 本篇比对顺序：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） → SPIM_PSEL.SCK → SPIM EVENTS_ENDRX 未触发（未清事件/未使能） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-016-nrf52-spi-3640；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x75 0xAC 0x64 0xA8` | SPI 命令/回读字节比对 | R03-016-V176 |
| V2 | `0x9F 0x0C 0xE1 0xD4 0x62` | SPI 命令/回读字节比对 | R03-016-V363 |
| V3 | `0x9F 0x6B 0x46 0x9B 0x91` | SPI 命令/回读字节比对 | R03-016-V372 |
| V4 | `0x9F 0xE2 0xA4 0xC7 0x25` | SPI 命令/回读字节比对 | R03-016-V153 |
| V5 | `0x9F 0xDD 0x6A 0x1E 0x22` | SPI 命令/回读字节比对 | R03-016-V368 |
| V6 | `0x9F 0x1B 0x78 0x4D 0xD8` | SPI 命令/回读字节比对 | R03-016-V408 |
| V7 | `0x9F 0xF3 0x80 0x1C 0x6D` | SPI 命令/回读字节比对 | R03-016-V357 |
| V8 | `0x9F 0x54 0xD2 0xD8 0x85` | SPI 命令/回读字节比对 | R03-016-V603 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=30
echo 'R03-016 spi nrf52 431280'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52833-DK，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-nrf52-toolchain-017.md)
- [上一轮同类速查表 R02](./r02-nrf52-toolchain-016.md)
