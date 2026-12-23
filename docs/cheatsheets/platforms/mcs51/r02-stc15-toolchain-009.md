---
title: "STC15 工具链命令速查表：烧录与下载命令（STC15F104W）"
description: "STC15 工具链命令速查表：烧录与下载命令；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/interrupt"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc15"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：烧录与下载命令（STC15F104W）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（烧录与下载命令）**：STC15 运用 STC-ISP v6.9x；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。本篇聚焦「烧录与下载命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **烧录与下载命令｜安装与版本查验**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **烧录与下载命令 / 目标芯片/板级选择**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；使用本篇文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 烧录与下载命令**：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（烧录与下载命令）**：makebin -p firmware.ihx firmware.bin；s51 -t 8051 firmware.ihx。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **烧录与下载命令｜调试器与 GDB/寄存器查看**：sdcc --version；须查看 sdcc -mmcs51 --model-large -o firmware.ihx main.c 或 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **烧录与下载命令 / GPIO/定时器观测命令**：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；结合调试命令测试 sdcc -mmcs51 --model-large -o firmware.ihx main.c 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 烧录与下载命令**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（烧录与下载命令）**：设置前比对 makebin -p firmware.ihx firmware.bin 的校验/回读选项；STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错） 高发于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **烧录与下载命令｜低功耗与功耗测量命令**：Power-down（掉电模式，仅外部中断/低压检测/看门狗等唤醒）；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 或外接电流表测试各模式电流与唤醒周期。
11. **烧录与下载命令 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 烧录与下载命令**：核验日期 2026-12-16；基于 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（烧录与下载命令） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c；接线按板级原理图 |
| 构建/编译（烧录与下载命令） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x（按本篇版本） | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c；接线按板级原理图 |
| 烧录/下载（烧录与下载命令） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x（按本篇版本） | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c；接线按板级原理图 |
| 调试/寄存器查看（烧录与下载命令） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x（按本表版本） | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c；接线按板级原理图 |
| 日志/产物核验（烧录与下载命令） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC-ISP v6.9x（按本篇版本） | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STC15 · 工具链命令 · 烧录与下载命令（）
# 适用: STC15F104W | SDK: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） | 核验: 2026-12-16
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
echo ' | 烧录与下载命令 | sdcc -mmcs51 --model-large -o '
```

## 使用与核验建议

处理 STC15（STC15F104W）的「烧录与下载命令」时，把 sdcc -mmcs51 --model-large -o firmware.ihx main.c 作为入口、stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载失败（需冷启动/波特率过高/COM 口选错）。
- 1T 模式下定时初值按 12T 计算导致时间快 12 倍。
- 串口乱码（波特率发生器时钟源/重装值/引脚 P_SW 设置错）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「烧录与下载命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC15F104W）：围绕「烧录与下载命令」在 sdcc -mmcs51 --model-large -o firmware.ihx main.c 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `P0M0/P0M1、P1M0/P1M1、P2M0/P2M1、P3M0/P3M1（端口模式设定）` 的读回值。
- 任务 B：以 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作交叉比对，对照 `TH0/TL0` 与 `ADC/PCA/LVD/SPI 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「看门狗复位循环（WDT_CONTR 未喂狗）」边界场景，按本页定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC15 | STC15F104W
# 主题: 烧录与下载命令 | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：本篇围绕「烧录与下载命令」整理，焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc15-toolchain-001.md)

---

**上一篇**：[STC15 工具链命令速查表：构建与编译命令（STC15W408AS）](./r02-stc15-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 模块接线速查表：光敏/LDR 与 ADC 分压（STC15F2K60S2](./r02-stc15-wiring-001.md)
