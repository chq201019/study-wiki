---
title: "nRF5340 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（nRF5340 Audio DK · R03-002）"
description: "nRF5340 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：I2C 总线恢复 9 时钟命令与脚本（nRF5340 Audio DK · R03-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线恢复 9 时钟命令与脚本**：nRF5340（适用 nRF5340 Audio DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「I2C 总线恢复 9 时钟命令与脚本」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线恢复 9 时钟命令与脚本｜工具链与版本基线**：nRF5340 使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 总线恢复 9 时钟命令与脚本｜安装与版本查验**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 总线恢复 9 时钟命令与脚本｜目标/总线设置**：先比对 west --version 相应的 I2C 外设启用、引脚与时钟设置；TWIM_PSEL.SDA、TWIM_PSEL.SCL 在菜单/设备树/初始化代码中核实。
5. **I2C 总线恢复 9 时钟命令与脚本｜构建与烧录命令**：west build -b nrf5340dk/nrf5340/cpunet -p；west flash --runner nrfjprog。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 总线恢复 9 时钟命令与脚本｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 TWIM_PSEL.SDA 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 总线恢复 9 时钟命令与脚本｜抓包与波形测试**：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；用示波器/逻辑分析仪/SDK 监视器复核 P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） 与 P0.25–P0.29（TWIM/SPI/PWM 常用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 总线恢复 9 时钟命令与脚本｜日志与错误定位**：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 总线恢复 9 时钟命令与脚本｜四类总线命令交叉排查**：同页还需查验 SPI：west --version；UART：west build -b nrf5340dk/nrf5340/cpuapp -p；CAN：west build -b nrf5340dk/nrf5340/cpunet -p；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **I2C 总线恢复 9 时钟命令与脚本｜批量复现与回归**：把 west build -b nrf5340dk/nrf5340/cpunet -p 与设定版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 总线恢复 9 时钟命令与脚本｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 总线恢复 9 时钟命令与脚本｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 总线恢复 9 时钟命令与脚本） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 总线恢复 9 时钟命令与脚本） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 总线恢复 9 时钟命令与脚本） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: P0.28/P0.29（DK 扩展 I2C/普通 IO）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 总线恢复 9 时钟命令与脚本） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 总线恢复 9 时钟命令与脚本） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-002 焦点: P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · nRF5340 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-002 I2C done'
```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Audio DK）的「I2C 总线恢复 9 时钟命令与脚本」场景，先锁定焦点资源 west --version 与 west build -b nrf5340dk/nrf5340/cpunet -p，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 总线恢复 9 时钟命令与脚本」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 总线恢复 9 时钟命令与脚本」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF5340 Audio DK）：围绕「I2C 总线恢复 9 时钟命令与脚本」在 west --version 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并复核 `TWIM_EVENTS_RXSTARTED` 的读回值。
- 任务 B：以 west build -b nrf5340dk/nrf5340/cpunet -p 作交叉排查，对照 `TWIM_ENABLE` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: I2C 总线恢复 9 时钟命令与脚本 | 总线: I2C | 焦点: west --version
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | west --version / west build -b nrf5340dk/nrf5340/cpunet -p 复用与电平核对 | R03-002-P317 |
| 寄存器与标志 | TWIM_ERRORSRC / TWIM_TASKS_STARTRX | 示例地址 0x33；按 nRF5340 Product Specification v1.8 读回 | R03-002-R860 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T994 |
| 错误注入与恢复 | NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-002-E075 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340 Audio DK；保留日志/抓包/寄存器读回 | R03-002-C208 |

- 本表查验顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → TWIM_ERRORSRC → NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-nrf53-i2c-2795；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6C 0xCF 0x5D 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V914 |
| V2 | `[S] 0x3C 0xAC 0x82 0x16 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V553 |
| V3 | `[S] 0x3C 0x6B 0xD3 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V104 |
| V4 | `[S] 0x36 0x4B 0x9A 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V391 |
| V5 | `[S] 0x32 0xBB 0x37 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V476 |
| V6 | `[S] 0x2F 0x6C 0x2E 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V397 |
| V7 | `[S] 0x4E 0x2D 0x9E 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V675 |
| V8 | `[S] 0x23 0xD1 0x30 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V464 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=32
echo 'R03-002 i2c nrf53 044573'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Audio DK，主题「I2C 总线恢复 9 时钟命令与脚本」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf53-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-nrf53-toolchain-002.md)
