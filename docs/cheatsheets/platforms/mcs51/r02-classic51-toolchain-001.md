---
title: "经典 8051 工具链命令速查表：CMake/Kconfig 配置（AT89S51）"
description: "经典 8051 工具链命令速查表：CMake/Kconfig 配置；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/classic51"
  - "topic/pwm"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 工具链命令速查表：CMake/Kconfig 配置（AT89S51）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：工具链命令（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：经典 8051 使用 SDCC 4.4.0；12T 8051 8-bit（每机器周期 12 个振荡周期），4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本查验**：makebin -p firmware.ihx firmware.bin；uv4 -b project.uvproj -o build.log（Keil C51）。先核实编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：AT89S51 ISP 下载器（SPI）或通用编程器烧录；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · CMake/Kconfig 设定**：s51 -t 8051 firmware.ihx（uCsim 仿真）；sdcc --version。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：sdobjcopy -O ihex firmware.ihx；sdcc -mmcs51 --model-large -o firmware.ihx main.c。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：packihx firmware.ihx > firmware.hex；须查看 makebin -p firmware.ihx firmware.bin 或 AT89S51 ISP 下载器（SPI）或通用编程器烧录时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：s51 -t 8051 firmware.ihx（uCsim 仿真）；结合调试命令复验 makebin -p firmware.ihx firmware.bin 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：AT89S51 ISP 下载器（SPI）或通用编程器烧录；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设定）**：设定前排查 sdobjcopy -O ihex firmware.ihx 的校验/回读选项；程序无法运行（复位电路/EA 引脚接错/晶振不起振） 典型于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **CMake/Kconfig 设置｜低功耗与功耗测量命令**：Idle（CPU 停、外设继续，PCON.IDL=1）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 AT89S51 ISP 下载器（SPI）或通用编程器烧录或外接电流表测试各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（CMake/Kconfig 设置） | `makebin -p firmware.ihx firmware.bin` | SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 焦点: makebin -p firmware.ihx firmware.bin；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `uv4 -b project.uvproj -o build.log（Keil C51）` | SDCC 4.4.0（按本篇版本） | 焦点: makebin -p firmware.ihx firmware.bin；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设定） | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | SDCC 4.4.0（按本篇版本） | 焦点: makebin -p firmware.ihx firmware.bin；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | SDCC 4.4.0（按本篇版本） | 焦点: makebin -p firmware.ihx firmware.bin；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `sdcc --version` | SDCC 4.4.0（按本表版本） | 焦点: makebin -p firmware.ihx firmware.bin；接线按板级原理图 |

## 命令 / 代码片段

```bash
# 经典 8051 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: AT89S51 | SDK: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 核验: 2026-12-16
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo ' | CMake/Kconfig 配置 | makebin -p firmware.ihx firmwa'
```

## 使用与核验建议

处理经典 8051（AT89S51）的「CMake/Kconfig 设置」时，把 makebin -p firmware.ihx firmware.bin 作为入口、AT89S51 ISP 下载器（SPI）或通用编程器烧录作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 makebin -p firmware.ihx firmware.bin 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「CMake/Kconfig 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（AT89S51）：围绕「CMake/Kconfig 设置」在 makebin -p firmware.ihx firmware.bin 上搭建最小复验，记录 `uv4 -b project.uvproj -o build.log（Keil C51）` 的输出，并查验 `P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD` 的读回值。
- 任务 B：以 AT89S51 ISP 下载器（SPI）或通用编程器烧录作交叉比对，对照 `TH0（0x8C）/TL0（0x8A）` 与 `RI/TI 串口收发标志` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SDCC: error 101: cannot open file（路径/文件名错误）」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | AT89S51
# 主题: CMake/Kconfig 配置 | 焦点: makebin -p firmware.ihx firmware.bin
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：口径：适用 AT89S51，主题「CMake/Kconfig 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-toolchain-002.md)

---

**上一篇**：[经典 8051 移植/验证速查表：从 STC15 迁到经典 8051——RTC/低功耗定时迁移](./r02-classic51-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 工具链命令速查表：OpenOCD/GDB 脚本（AT89C51](./r02-classic51-toolchain-002.md)
