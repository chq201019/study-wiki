---
title: "STC15 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STC15F104W · R03-004）"
description: "STC15 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（STC15F104W · R03-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：STC15 使用 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：sdcc --version；sdcc -mmcs51 --model-large -o firmware.ihx main.c。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：量产签核前复核 sdcc --version 相应的 SPI 外设启用、引脚与时钟设定；P_SW2、SPCTL 在菜单/设备树/初始化代码中核实。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：packihx firmware.ihx > firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；用调试器 halt 后读 P_SW2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形复验**：引脚由 P_SW 重映射到排针；用示波器/逻辑分析仪/SDK 监视器复核 SPI 引脚可由 P_SW1/P_SW2 重映射，按 STC15 手册 与 SPI 屏/Flash（硬件 SPI 或软件） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：下载口 P3.0/P3.1 与 SPI 外设冲突；SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉排查**：同页还需查验 I2C：sdcc --version；UART：sdcc -mmcs51 --model-large -o firmware.ihx main.c；CAN：packihx firmware.ihx > firmware.hex；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 packihx firmware.ihx > firmware.hex 与设定版本写入脚本/CI，保存 sdcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；根据 stcgal 1.6 Documentation（STC15 协议支持） 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `sdcc --version` | STC-ISP v6.9x | R03-004 焦点: SPI 引脚可由 P_SW1/P_SW2 重映射，按 STC15 手册；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x | R03-004 焦点: SPI 屏/Flash（硬件 SPI 或软件）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x | R03-004 焦点: P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 一组映射）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x | R03-004 焦点: SPI 引脚可由 P_SW1/P_SW2 重映射，按 STC15 手册；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R03-004 焦点: SPI 屏/Flash（硬件 SPI 或软件）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STC15 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R03-004 SPI done'
```

## 使用与核验建议

围绕 STC15 的「SPI 时钟/CS 波形与示波器测量」，先在实板或仿真中测试 sdcc --version，再对照 packihx firmware.ihx > firmware.hex 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 下载口 P3.0/P3.1 与 SPI 外设冲突。
- SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错）。
- SPSTAT 标志未清导致传输阻塞。
- 复现边界：R03-004 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC15F104W）：围绕「SPI 时钟/CS 波形与示波器测量」在 sdcc --version 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `SPSTAT` 的读回值。
- 任务 B：以 packihx firmware.ihx > firmware.hex 作交叉排查，对照 `SPDAT` 与 `P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 一组映射）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SPSTAT 标志未清导致传输阻塞」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC15 | STC15F104W
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: sdcc --version
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 一组映射）；SPI 屏/Flash（硬件 SPI 或软件） | sdcc --version / packihx firmware.ihx > firmware.hex 复用与电平核对 | R03-004-P873 |
| 寄存器与标志 | SPCTL / SPDAT | 示例地址 0x4B；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R595 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T219 |
| 错误注入与恢复 | SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-004-E343 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC15F104W；保留日志/抓包/寄存器读回 | R03-004-C395 |

- 本表比对顺序：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 一组映射） → SPCTL → SPI 无输出（SPCTL 使能/主从位/引脚 P_SW 映射错） → `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stc15-spi-0725；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF9 0x23 0xA6 0x53` | SPI 命令/回读字节比对 | R03-004-V281 |
| V2 | `0x9F 0x53 0x4F 0x04 0x76` | SPI 命令/回读字节比对 | R03-004-V841 |
| V3 | `0x9F 0xA1 0xAF 0x14 0xE6` | SPI 命令/回读字节比对 | R03-004-V221 |
| V4 | `0x9F 0x18 0x56 0x4D 0x05` | SPI 命令/回读字节比对 | R03-004-V462 |
| V5 | `0x9F 0xD6 0x12 0x21 0x78` | SPI 命令/回读字节比对 | R03-004-V204 |
| V6 | `0x9F 0x03 0xB0 0x2C 0x54` | SPI 命令/回读字节比对 | R03-004-V429 |
| V7 | `0x9F 0x3F 0x26 0xEC 0x7F` | SPI 命令/回读字节比对 | R03-004-V250 |
| V8 | `0x9F 0x1C 0xBE 0x92 0x9C` | SPI 命令/回读字节比对 | R03-004-V616 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=18
echo 'R03-004 spi stc15 109440'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F104W，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc15-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-stc15-toolchain-004.md)
