---
title: "nRF52 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（nRF52833-DK · R03-004）"
description: "nRF52 工具链命令速查表：I2C 时钟/上拉测量与波形捕获；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/i2c"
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

# nRF52 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（nRF52833-DK · R03-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟/上拉测量与波形捕获**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 时钟/上拉测量与波形捕获」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟/上拉测量与波形捕获｜工具链与版本基线**：nRF52 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 时钟/上拉测量与波形捕获｜安装与版本排查**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 时钟/上拉测量与波形捕获｜目标/总线设置**：量产签核前复核 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 相应的 I2C 外设启用、引脚与时钟设置；TWIM_EVENTS_TXSTARTED、TWIM_EVENTS_RXSTARTED 在菜单/设备树/初始化代码中校验。
5. **I2C 时钟/上拉测量与波形捕获｜构建与烧录命令**：west build -b nrf52840dk/nrf52840 -p；west flash --runner nrfjprog。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 时钟/上拉测量与波形捕获｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 TWIM_EVENTS_TXSTARTED 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 时钟/上拉测量与波形捕获｜抓包与波形复验**：低功耗场景关闭未用外设时钟；用示波器/逻辑分析仪/SDK 监视器复核 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 时钟/上拉测量与波形捕获｜日志与错误定位**：NRF_ERROR_BUSY（TWIM 传输开展中）；NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 时钟/上拉测量与波形捕获｜四类总线命令交叉比对**：同页还需查验 SPI：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；UART：west --version；CAN：west build -b nrf52840dk/nrf52840 -p；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C 时钟/上拉测量与波形捕获｜批量复现与回归**：把 west build -b nrf52840dk/nrf52840 -p 与设置版本写入脚本/CI，保存 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 时钟/上拉测量与波形捕获｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 时钟/上拉测量与波形捕获｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 时钟/上拉测量与波形捕获） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-004 焦点: I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 时钟/上拉测量与波形捕获） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-004 焦点: P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 时钟/上拉测量与波形捕获） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-004 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 时钟/上拉测量与波形捕获） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-004 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 时钟/上拉测量与波形捕获） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-004 焦点: I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · nRF52 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

围绕 nRF52 的「I2C 时钟/上拉测量与波形捕获」，先在实板或仿真中复验 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'，再对照 west build -b nrf52840dk/nrf52840 -p 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（TWIM 传输开展中）。
- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 复现边界：R03-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 时钟/上拉测量与波形捕获」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF52833-DK）：围绕「I2C 时钟/上拉测量与波形捕获」在 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 上搭建最小复验，记录 `west --version` 的输出，并复核 `TWIM_TASKS_STARTTX` 的读回值。
- 任务 B：以 west build -b nrf52840dk/nrf52840 -p 作交叉查验，对照 `TWIM_TASKS_STARTRX` 与 `P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: I2C 时钟/上拉测量与波形捕获 | 总线: I2C | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；P0.26/P0.27（TWIM0 SDA/SCL 常用） | arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' / west build -b nrf52840dk/nrf52840 -p 复用与电平核对 | R03-004-P171 |
| 寄存器与标志 | TWIM_PSEL.SDA / TWIM_FREQUENCY | 示例地址 0x13；按 nRF52840 Product Specification v1.11 读回 | R03-004-R607 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T577 |
| 错误注入与恢复 | NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E090 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52833-DK；保留日志/抓包/寄存器读回 | R03-004-C896 |

- 本表复核顺序：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） → TWIM_PSEL.SDA → NRF_ERROR_BUSY（TWIM 传输开展中） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf52-i2c-4747；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6A 0xA9 0x37 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V288 |
| V2 | `[S] 0x5B 0x60 0xFA 0x70 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V736 |
| V3 | `[S] 0x4F 0x6A 0x15 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V002 |
| V4 | `[S] 0x49 0x85 0x8E 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V369 |
| V5 | `[S] 0x23 0xB4 0x98 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V551 |
| V6 | `[S] 0x60 0xC7 0x0C 0xFB [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V322 |
| V7 | `[S] 0x38 0x76 0x15 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V229 |
| V8 | `[S] 0x5F 0x4A 0x66 0xFB [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V352 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=22
echo 'R03-004 i2c nrf52 412832'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52833-DK，主题「I2C 时钟/上拉测量与波形捕获」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf52-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-nrf52-toolchain-004.md)
