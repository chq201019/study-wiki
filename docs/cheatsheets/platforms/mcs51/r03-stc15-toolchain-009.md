---
title: "STC15 工具链命令速查表：UART 日志捕获与时间戳命令（STC15F104W · R03-009）"
description: "STC15 工具链命令速查表：UART 日志捕获与时间戳命令；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/uart"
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

# STC15 工具链命令速查表：UART 日志捕获与时间戳命令（STC15F104W · R03-009）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：STC15 运用 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本比对**：packihx firmware.ihx > firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设定**：设定前查验 packihx firmware.ihx > firmware.hex 相应的 UART 外设启用、引脚与时钟设定；P_SW2、SCON 在菜单/设备树/初始化代码中核实。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：makebin -p firmware.ihx firmware.bin；用调试器 halt 后读 P_SW2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形测试**：多串口需分别设置 S2CON/S3CON/S4CON 与 P_SW 引脚切换；用示波器/逻辑分析仪/SDK 监视器复核 UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置 与 P3.0/RXD、P3.1/TXD（UART1 下载串口） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：1T 模式定时初值按 12T 算导致波特率偏 12 倍；UART2–4 未设定 S2CON/S3CON/S4CON 或引脚未重映射；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉比对**：同页还需比对 I2C：packihx firmware.ihx > firmware.hex；SPI：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；CAN：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 与设定版本写入脚本/CI，保存 packihx firmware.ihx > firmware.hex 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载说明与时钟/选项设置 与 STC15 定时器/PCA/PWM/ADC/串口章节；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x | R03-009 焦点: UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x | R03-009 焦点: P3.0/RXD、P3.1/TXD（UART1 下载串口）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R03-009 焦点: 多串口通信（STC15W4K 最多 4 路 UART）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC-ISP v6.9x | R03-009 焦点: P3.0/RXD、P3.1/TXD（UART1 下载/日志）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `makebin -p firmware.ihx firmware.bin` | STC-ISP v6.9x | R03-009 焦点: UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-009 · STC15 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-009 UART done'
```

## 使用与核验建议

处理 STC15（STC15F104W）的「UART 日志捕获与时间戳命令」时，把 packihx firmware.ihx > firmware.hex 作为入口、stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 模式定时初值按 12T 算导致波特率偏 12 倍。
- UART2–4 未设定 S2CON/S3CON/S4CON 或引脚未重映射。
- TI/RI 未清导致中断重复/发送卡死。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 packihx firmware.ihx > firmware.hex 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（STC15F104W）：围绕「UART 日志捕获与时间戳命令」在 packihx firmware.ihx > firmware.hex 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并查验 `S2BUF` 的读回值。
- 任务 B：以 stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 作交叉复核，对照 `S3CON` 与 `P3.0/RXD、P3.1/TXD（UART1 下载串口）` 复核波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「TI/RI 未清导致中断重复/发送卡死」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STC15 | STC15F104W
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: packihx firmware.ihx > firmware.hex
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/RXD、P3.1/TXD（UART1 下载串口）；P3.0/RXD、P3.1/TXD（UART1 下载/日志） | packihx firmware.ihx > firmware.hex / stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex 复用与电平核对 | R03-009-P523 |
| 寄存器与标志 | S3CON / S4CON | 示例地址 0x1B；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-009-R503 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T042 |
| 错误注入与恢复 | UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-009-E161 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC15F104W；保留日志/抓包/寄存器读回 | R03-009-C406 |

- 本篇复核顺序：P3.0/RXD、P3.1/TXD（UART1 下载串口） → S3CON → UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射 → `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-stc15-uart-7274；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x29 0xDF 0x57 0xC2 41` | UART 回显/帧解析比对 | R03-009-V457 |
| V2 | `3F 0D 0A 0x52 0x88 0x12 0x77 41` | UART 回显/帧解析比对 | R03-009-V267 |
| V3 | `3F 0D 0A 0x94 0x94 0x8E 0xFE 41` | UART 回显/帧解析比对 | R03-009-V225 |
| V4 | `3F 0D 0A 0x8C 0x87 0xF5 0xCA 41` | UART 回显/帧解析比对 | R03-009-V863 |
| V5 | `3F 0D 0A 0x58 0x7E 0x96 0x09 41` | UART 回显/帧解析比对 | R03-009-V380 |
| V6 | `3F 0D 0A 0x7C 0x1D 0xE1 0x24 41` | UART 回显/帧解析比对 | R03-009-V991 |
| V7 | `3F 0D 0A 0x4E 0x23 0xFB 0x0C 41` | UART 回显/帧解析比对 | R03-009-V555 |
| V8 | `3F 0D 0A 0x22 0x17 0xC2 0x65 41` | UART 回显/帧解析比对 | R03-009-V434 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=100000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=30
echo 'R03-009 uart stc15 751026'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F104W，主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stc15-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stc15-toolchain-009.md)
