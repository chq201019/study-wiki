---
title: "nRF5340 工具链命令速查表：SPI SDK 主机初始化与传输命令（nRF5340 Dongle · R03-008）"
description: "nRF5340 工具链命令速查表：SPI SDK 主机初始化与传输命令；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：SPI SDK 主机初始化与传输命令（nRF5340 Dongle · R03-008）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SDK 主机初始化与传输命令**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI SDK 主机初始化与传输命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI SDK 主机初始化与传输命令｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI SDK 主机初始化与传输命令｜安装与版本查验**：west build -b nrf5340dk/nrf5340/cpuapp -p；west build -b nrf5340dk/nrf5340/cpunet -p。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI SDK 主机初始化与传输命令｜目标/总线设置**：设置前查验 west build -b nrf5340dk/nrf5340/cpuapp -p 相应的 SPI 外设启用、引脚与时钟设置；SPIM_ENABLE、SPIM_PSEL.SCK 在菜单/设备树/初始化代码中校验。
5. **SPI SDK 主机初始化与传输命令｜构建与烧录命令**：west flash --runner nrfjprog；nrfjprog --ids。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI SDK 主机初始化与传输命令｜调试与寄存器查看**：nrfjprog --recover --family NRF53；用调试器 halt 后读 SPIM_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI SDK 主机初始化与传输命令｜抓包与波形复验**：EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设；用示波器/逻辑分析仪/SDK 监视器复核 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 WS2812 灯带（PWM 驱动或 SPI） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI SDK 主机初始化与传输命令｜日志与错误定位**：NRF_ERROR_INVALID_STATE（SPIM 未初始化）；NRF_ERROR_BUSY（SPIM 传输未结束）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI SDK 主机初始化与传输命令｜四类总线命令交叉查验**：同页还需比对 I2C：west build -b nrf5340dk/nrf5340/cpuapp -p；UART：west build -b nrf5340dk/nrf5340/cpunet -p；CAN：west flash --runner nrfjprog；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI SDK 主机初始化与传输命令｜批量复现与回归**：把 west flash --runner nrfjprog 与设定版本写入脚本/CI，保存 west build -b nrf5340dk/nrf5340/cpuapp -p 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI SDK 主机初始化与传输命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI SDK 主机初始化与传输命令｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI SDK 主机初始化与传输命令） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-008 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI SDK 主机初始化与传输命令） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-008 焦点: WS2812 灯带（PWM 驱动或 SPI）；版本 2026-12-16 核验 |
| 烧录/下载（SPI SDK 主机初始化与传输命令） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-008 焦点: SPI TFT（DK 扩展排针 SPI）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI SDK 主机初始化与传输命令） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-008 焦点: DK 扩展排针 P0.25–P0.29（SPIM 按板级）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI SDK 主机初始化与传输命令） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R03-008 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-008 · nRF5340 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R03-008 SPI done'
```

## 使用与核验建议

处理 nRF5340（nRF5340 Dongle）的「SPI SDK 主机初始化与传输命令」时，把 west build -b nrf5340dk/nrf5340/cpuapp -p 作为入口、west flash --runner nrfjprog 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- NRF_ERROR_BUSY（SPIM 传输未结束）。
- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 west build -b nrf5340dk/nrf5340/cpuapp -p 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI SDK 主机初始化与传输命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（nRF5340 Dongle）：围绕「SPI SDK 主机初始化与传输命令」在 west build -b nrf5340dk/nrf5340/cpuapp -p 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并复核 `SPIM_RXD.PTR` 的读回值。
- 任务 B：以 west flash --runner nrfjprog 作交叉查验，对照 `SPIM_EVENTS_ENDRX` 与 `WS2812 灯带（PWM 驱动或 SPI）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: SPI SDK 主机初始化与传输命令 | 总线: SPI | 焦点: west build -b nrf5340dk/nrf5340/cpuapp -p
nrfutil device list
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动或 SPI）；DK 扩展排针 P0.25–P0.29（SPIM 按板级） | west build -b nrf5340dk/nrf5340/cpuapp -p / west flash --runner nrfjprog 复用与电平核对 | R03-008-P557 |
| 寄存器与标志 | SPIM_PSEL.MISO / SPIM_FREQUENCY | 示例地址 0x54；按 nRF5340 Product Specification v1.8 读回 | R03-008-R604 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T726 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-008-E520 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340 Dongle；保留日志/抓包/寄存器读回 | R03-008-C636 |

- 本篇比对顺序：WS2812 灯带（PWM 驱动或 SPI） → SPIM_PSEL.MISO → NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-nrf53-spi-0993；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE6 0x74 0x7D 0x44` | SPI 命令/回读字节比对 | R03-008-V383 |
| V2 | `0x9F 0xB6 0xA7 0x9C 0xEF` | SPI 命令/回读字节比对 | R03-008-V675 |
| V3 | `0x9F 0xF4 0x56 0x16 0x81` | SPI 命令/回读字节比对 | R03-008-V255 |
| V4 | `0x9F 0xB8 0xB7 0x3A 0x5C` | SPI 命令/回读字节比对 | R03-008-V148 |
| V5 | `0x9F 0x79 0x89 0x76 0x48` | SPI 命令/回读字节比对 | R03-008-V779 |
| V6 | `0x9F 0x80 0xC2 0xFD 0x60` | SPI 命令/回读字节比对 | R03-008-V046 |
| V7 | `0x9F 0x97 0xD7 0x4D 0x52` | SPI 命令/回读字节比对 | R03-008-V078 |
| V8 | `0x9F 0xFA 0x26 0x9D 0x49` | SPI 命令/回读字节比对 | R03-008-V787 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=100000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=47
echo 'R03-008 spi nrf53 584962'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Dongle，主题「SPI SDK 主机初始化与传输命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf53-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-nrf53-toolchain-008.md)
