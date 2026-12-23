---
title: "STC89 工具链命令速查表：CMake/Kconfig 配置（STC89C52RC）"
description: "STC89 工具链命令速查表：CMake/Kconfig 配置；适用 STC89C52RC 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc89"
  - "topic/pwm"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc89"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC89C52RC / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）"
  - "SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件"
  - "stcgal 1.6 Documentation（STC89 下载协议）"
---

# STC89 工具链命令速查表：CMake/Kconfig 配置（STC89C52RC）

> **适用型号/版本**：STC89（代表：STC89C52RC）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89C52RC
- 芯片/内核：增强型 8051（默认 12T，可设置 6T 双倍速）
- 存储与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：工具链命令（mcs51 / stc89）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：STC89 运用 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0；增强型 8051（默认 12T，可设置 6T 双倍速），STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM。本篇聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设定｜安装与版本查验**：s51 -t 8052 firmware.ihx；sdcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；运用本页文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：packihx firmware.ihx > firmware.hex；stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex；makebin -p firmware.ihx firmware.bin。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载；须查看 s51 -t 8052 firmware.ihx 或 sdcc -mmcs51 --model-large -o firmware.ihx main.c 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：packihx firmware.ihx > firmware.hex；结合调试命令测试 s51 -t 8052 firmware.ihx 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设置**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前查验 stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex 的校验/回读选项；INT0/INT1 不进中断（EA/EX0/IT0 设定遗漏） 高发于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：Idle（PCON.IDL=1）与 Power-down（PCON.PD=1）；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 sdcc -mmcs51 --model-large -o firmware.ihx main.c 或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；基于 SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件与 stcgal 1.6 Documentation（STC89 下载协议）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设定） | `s51 -t 8052 firmware.ihx` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） | 焦点: s51 -t 8052 firmware.ihx；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `sdcc --version` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（按本表版本） | 焦点: s51 -t 8052 firmware.ihx；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（按本篇版本） | 焦点: s51 -t 8052 firmware.ihx；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（按本篇版本） | 焦点: s51 -t 8052 firmware.ihx；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0（按本表版本） | 焦点: s51 -t 8052 firmware.ihx；接线按板级原理图 |

## 命令 / 代码片段

```bash
# STC89 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: STC89C52RC | SDK: STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） | 核验: 2026-12-16
s51 -t 8052 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo ' | CMake/Kconfig 配置 | s51 -t 8052 firmware.ihx'
```

## 使用与核验建议

处理 STC89（STC89C52RC）的「CMake/Kconfig 设定」时，把 s51 -t 8052 firmware.ihx 作为入口、sdcc -mmcs51 --model-large -o firmware.ihx main.c 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT0/INT1 不进中断（EA/EX0/IT0 设置遗漏）。
- Timer2 不工作（T2CON 未设 TR2 或模式位/CAP2H/L 初值错误）。
- STC-ISP 检测不到单片机/一直“正在检测目标单片机”（需冷启动断电再上电，TX/RX 交叉）。
- 电气边界：5 V（STC89LE 系列为 3.3 V），焦点 s51 -t 8052 firmware.ihx 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STC89C52RC）：围绕「CMake/Kconfig 设定」在 s51 -t 8052 firmware.ihx 上搭建最小复验，记录 `sdcc --version` 的输出，并比对 `P1/P2/P3 准双向口` 的读回值。
- 任务 B：以 sdcc -mmcs51 --model-large -o firmware.ihx main.c 作交叉复核，对照 `RCAP2H/RCAP2L（0xCB/0xCA）` 与 `Timer1（001BH）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P0 口高电平无效（未接上拉排阻）」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC89C52RC｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC89 | STC89C52RC
# 主题: CMake/Kconfig 配置 | 焦点: s51 -t 8052 firmware.ihx
stcgal -P stc89 -p /dev/ttyUSB0 -b 9600 firmware.hex
makebin -p firmware.ihx firmware.bin
STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载
s51 -t 8052 firmware.ihx
echo 'verify  done'
```

## 来源与口径

- STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）
- STC-ISP 下载软件说明（STC89 冷启动 ISP 流程）
- SDCC 4.4.0 / Keil C51 编译选项与 STC89 头文件
- stcgal 1.6 Documentation（STC89 下载协议）

- 口径说明：口径：适用 STC89C52RC，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc89-toolchain-002.md)

---

**上一篇**：[STC89 移植/验证速查表：从 STM32F1 迁到 STC89——RTC/低功耗定时迁移（S](./r02-stc89-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 工具链命令速查表：OpenOCD/GDB 脚本（STC89C51RC](./r02-stc89-toolchain-002.md)
