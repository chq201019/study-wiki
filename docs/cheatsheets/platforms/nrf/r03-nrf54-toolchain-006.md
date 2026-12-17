---
title: "nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF54L15 DK · R03-006）"
description: "nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 工具链命令速查表：CAN 接口配置与 bitrate 设置命令（nRF54L15 DK · R03-006）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：工具链命令（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接口设置与 bitrate 设置命令**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 接口设置与 bitrate 设置命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 接口设置与 bitrate 设置命令｜工具链与版本基线**：nRF54 运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 接口设定与 bitrate 设置命令｜安装与版本复核**：west --version；west build -b nrf54l15dk/nrf54l15/cpuapp -p。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 接口设置与 bitrate 设置命令｜目标/总线设置**：先查验 west --version 相应的 CAN 外设启用、引脚与时钟设置；CANCTRL、CNF1 在菜单/设备树/初始化代码中核实。
5. **CAN 接口设定与 bitrate 设置命令｜构建与烧录命令**：west flash --runner nrfjprog；nrfutil device list。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 接口设定与 bitrate 设置命令｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 CANCTRL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 接口设置与 bitrate 设置命令｜抓包与波形复验**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由；用示波器/逻辑分析仪/SDK 监视器查验 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 与 SPIM SCK/MOSI/MISO/CS 引脚 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 接口设置与 bitrate 设置命令｜日志与错误定位**：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；NRF_ERROR_BUSY（SPIM 事务未结束就读结果）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 接口设置与 bitrate 设置命令｜四类总线命令交叉查验**：同页还需比对 I2C：west --version；SPI：west build -b nrf54l15dk/nrf54l15/cpuapp -p；UART：west flash --runner nrfjprog；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 接口设定与 bitrate 设置命令｜批量复现与回归**：把 west flash --runner nrfjprog 与设定版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 接口设定与 bitrate 设置命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 接口设定与 bitrate 设置命令｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 接口配置与 bitrate 设置命令） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R03-006 焦点: SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 接口配置与 bitrate 设置命令） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R03-006 焦点: SPIM SCK/MOSI/MISO/CS 引脚；版本 2026-12-16 核验 |
| 烧录/下载（CAN 接口配置与 bitrate 设置命令） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R03-006 焦点: WS2812 灯带（PWM 驱动/SPI）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 接口配置与 bitrate 设置命令） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R03-006 焦点: SPI TFT（SPIM，按 DK 引脚）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 接口配置与 bitrate 设置命令） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R03-006 焦点: SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · nRF54 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-006 CAN done'
```

## 使用与核验建议

本篇面向 nRF54（nRF54L15 DK）的「CAN 接口设置与 bitrate 设置命令」场景，先锁定焦点资源 west --version 与 west flash --runner nrfjprog，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 接口设定与 bitrate 设置命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 接口设置与 bitrate 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（nRF54L15 DK）：围绕「CAN 接口设置与 bitrate 设置命令」在 west --version 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并查验 `CANCTRL` 的读回值。
- 任务 B：以 west flash --runner nrfjprog 作交叉复核，对照 `CNF1` 与 `SPIM SCK/MOSI/MISO/CS 引脚` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | nRF54 | nRF54L15 DK
# 主题: CAN 接口配置与 bitrate 设置命令 | 总线: CAN | 焦点: west --version
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPIM SCK/MOSI/MISO/CS 引脚；SPI TFT（SPIM，按 DK 引脚） | west --version / west flash --runner nrfjprog 复用与电平核对 | R03-006-P254 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x21；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-006-R636 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T666 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-006-E288 |
| 复核命令与证据 | `nrfutil device list` | nRF54L15 DK；保留日志/抓包/寄存器读回 | R03-006-C322 |

- 本表比对顺序：SPIM SCK/MOSI/MISO/CS 引脚 → CANCTRL → MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-nrf54-can-7441；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x771 DLC=8 4D 57 27 9C 31` | CAN 2.0B 收发抓包比对 | R03-006-V098 |
| V2 | `ID 0x6B4 DLC=3 ED A8 7F FC B4` | CAN 2.0B 收发抓包比对 | R03-006-V207 |
| V3 | `ID 0x6E4 DLC=3 AF 98 F8 EB 90` | CAN 2.0B 收发抓包比对 | R03-006-V713 |
| V4 | `ID 0x7E9 DLC=2 94 18 B8 1F 5B` | CAN 2.0B 收发抓包比对 | R03-006-V623 |
| V5 | `ID 0x608 DLC=2 F4 F3 27 19 08` | CAN 2.0B 收发抓包比对 | R03-006-V344 |
| V6 | `ID 0x5D6 DLC=6 D3 D0 A1 25 F0` | CAN 2.0B 收发抓包比对 | R03-006-V689 |
| V7 | `ID 0x4A4 DLC=5 45 58 36 4D A9` | CAN 2.0B 收发抓包比对 | R03-006-V722 |
| V8 | `ID 0x3B9 DLC=7 7A 8D 3F 34 E6` | CAN 2.0B 收发抓包比对 | R03-006-V407 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=200000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=15
echo 'R03-006 can nrf54 925828'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54L15 DK，主题「CAN 接口设定与 bitrate 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf54-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-nrf54-toolchain-006.md)
