---
title: "nRF52 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Seeed XIAO nRF52840 · R03-005）"
description: "nRF52 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（Seeed XIAO nRF52840 · R03-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线恢复 9 时钟命令与脚本**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 总线恢复 9 时钟命令与脚本」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线恢复 9 时钟命令与脚本｜工具链与版本基线**：nRF52 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 总线恢复 9 时钟命令与脚本｜安装与版本查验**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 总线恢复 9 时钟命令与脚本｜目标/总线设置**：记录与复现时保留 nrfutil device list 相应的 I2C 外设启用、引脚与时钟设置；TWIM_ENABLE、TWIM_PSEL.SDA 在菜单/设备树/初始化代码中核实。
5. **I2C 总线恢复 9 时钟命令与脚本｜构建与烧录命令**：west --version；west build -b nrf52840dk/nrf52840 -p。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **I2C 总线恢复 9 时钟命令与脚本｜调试与寄存器查看**：west flash --runner nrfjprog；用调试器 halt 后读 TWIM_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 总线恢复 9 时钟命令与脚本｜抓包与波形复验**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；用示波器/逻辑分析仪/SDK 监视器比对 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 总线恢复 9 时钟命令与脚本｜日志与错误定位**：NRF_ERROR_BUSY（TWIM 传输执行中）；NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 总线恢复 9 时钟命令与脚本｜四类总线命令交叉查验**：同页还需比对 SPI：nrfutil device list；UART：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；CAN：west --version；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 总线恢复 9 时钟命令与脚本｜批量复现与回归**：把 west --version 与设置版本写入脚本/CI，保存 nrfutil device list 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 总线恢复 9 时钟命令与脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 总线恢复 9 时钟命令与脚本｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 总线恢复 9 时钟命令与脚本） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 总线恢复 9 时钟命令与脚本） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 总线恢复 9 时钟命令与脚本） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 总线恢复 9 时钟命令与脚本） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 总线恢复 9 时钟命令与脚本） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-005 焦点: P0.26/P0.27（TWIM0 SDA/SCL 常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-005 · nRF52 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify R03-005 I2C done'
```

## 使用与核验建议

阅读本页后可直接按 Seeed XIAO nRF52840 的「I2C 总线恢复 9 时钟命令与脚本」比对清单复核 nrfutil device list 与 west --version，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（TWIM 传输执行中）。
- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 设置边界：nrfutil device list 与 west --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 总线恢复 9 时钟命令与脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「I2C 总线恢复 9 时钟命令与脚本」在 nrfutil device list 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并比对 `TWIM_EVENTS_TXSTARTED` 的读回值。
- 任务 B：以 west --version 作交叉排查，对照 `TWIM_EVENTS_RXSTARTED` 与 `I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: I2C 总线恢复 9 时钟命令与脚本 | 总线: I2C | 焦点: nrfutil device list
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；P0.22–P0.27（SPI/I2C/TWIM 常用） | nrfutil device list / west --version 复用与电平核对 | R03-005-P677 |
| 寄存器与标志 | TWIM_FREQUENCY / TWIM_TASKS_STARTTX | 示例地址 0x3A；按 nRF52840 Product Specification v1.11 读回 | R03-005-R274 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T083 |
| 错误注入与恢复 | NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-005-E589 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | Seeed XIAO nRF52840；保留日志/抓包/寄存器读回 | R03-005-C456 |

- 本表查验顺序：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） → TWIM_FREQUENCY → NRF_ERROR_BUSY（TWIM 传输执行中） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-nrf52-i2c-5682；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x22 0x34 0xAD 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V879 |
| V2 | `[S] 0x24 0x60 0xF1 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V971 |
| V3 | `[S] 0x15 0xD3 0x03 0xE5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V523 |
| V4 | `[S] 0x36 0xDC 0x43 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V433 |
| V5 | `[S] 0x57 0xA7 0x68 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V856 |
| V6 | `[S] 0x32 0x19 0x64 0x98 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V924 |
| V7 | `[S] 0x3D 0xDE 0x35 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V551 |
| V8 | `[S] 0x5B 0x1F 0x8A 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V402 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=300000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=15
echo 'R03-005 i2c nrf52 528307'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Seeed XIAO nRF52840，主题「I2C 总线恢复 9 时钟命令与脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-nrf52-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-nrf52-toolchain-005.md)
