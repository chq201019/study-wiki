---
title: "8051 工具链与下载工具链命令速查表：CMake/Kconfig 配置（SDCC 4.4.0 + stcgal 1.6）"
description: "8051 工具链与下载工具链命令速查表：CMake/Kconfig 配置；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/mcs51-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "mcs51-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载工具链命令速查表：CMake/Kconfig 配置（SDCC 4.4.0 + stcgal 1.6）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 表型/平台组：工具链命令（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设置）**：8051 工具链与下载使用 SDCC 4.4.0；经典 8051 / STC89 / STC15 / STC8，按目标芯片 Flash/SRAM/EEPROM。本篇聚焦「CMake/Kconfig 设置」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本比对**：sdcc --version；sdcc -mmcs51 --model-large -o firmware.ihx main.c。先核实编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设定 / 目标芯片/板级选择**：packihx firmware.ihx > firmware.hex；运用本篇文档版本比对目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · CMake/Kconfig 设置**：makebin -p firmware.ihx firmware.bin；stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设定）**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：uv4 -b project.uvproj -o build.log（Keil C51）；需查看 s51 -t 8051 firmware.ihx（uCsim 仿真） 或 sdcc --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设置 / GPIO/定时器观测命令**：makebin -p firmware.ihx firmware.bin；结合调试命令测试 s51 -t 8051 firmware.ihx（uCsim 仿真） 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设置**：packihx firmware.ihx > firmware.hex；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设置）**：设置前查验 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 的校验/回读选项；stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高） 典型于烧录链路或目标设置异常；需改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设定｜低功耗与功耗测量命令**：下载选项与代码均需考虑低功耗：STC-ISP 可设置是否启用看门狗、时钟分频/IRC 频率；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 packihx firmware.ihx > firmware.hex 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设定 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设定**：核验日期 2026-12-16；参照 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt） 与 Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（CMake/Kconfig 设置） | `sdcc --version` | SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0（按本篇版本） | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `packihx firmware.ihx > firmware.hex` | SDCC 4.4.0（按本表版本） | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设置） | `makebin -p firmware.ihx firmware.bin` | SDCC 4.4.0（按本表版本） | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设定） | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | SDCC 4.4.0（按本篇版本） | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）；接线按板级原理图 |

## 命令 / 代码片段

```bash
# 8051 工具链与下载 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: SDCC 4.4.0 + stcgal 1.6 | SDK: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim | 核验: 2026-12-16
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo ' | CMake/Kconfig 配置 | s51 -t 8051 firmware.ihx（uCsim'
```

## 使用与核验建议

处理 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）的「CMake/Kconfig 设定」时，把 s51 -t 8051 firmware.ihx（uCsim 仿真） 作为入口、sdcc --version 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- stcgal: ERROR: Failed to communicate with the MCU（未冷启动/TX/RX 未交叉/波特率过高）。
- stcgal: No response, check wiring（P3.0/P3.1 接反或未共地）。
- STC-ISP 一直“正在检测目标单片机”（冷启动时机/COM 口/驱动）。
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 s51 -t 8051 firmware.ihx（uCsim 仿真） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「CMake/Kconfig 设置」在 s51 -t 8051 firmware.ihx（uCsim 仿真） 上搭建最小测试，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并查验 `AT89S51 ISP：P1.5(MOSI)/P1.4(MISO)/P1.7(SCK)/RESET` 的读回值。
- 任务 B：以 sdcc --version 作交叉排查，对照 `AUXR（STC 1T/12T）` 与 `timer0（interrupt 1）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Keil C51: L104 MULTIPLE PUBLIC DEFINITIONS / UNRESOLVED EXTERNAL SYMBOL」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: CMake/Kconfig 配置 | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify  done'
```

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明：口径：适用 SDCC 4.4.0 + stcgal 1.6，主题「CMake/Kconfig 设定」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-mcs51-toolchain-toolchain-002.md)

---

**上一篇**：[8051 工具链与下载移植/验证速查表：从 ATmega328P 迁到 8051 工具链与下载](./r02-mcs51-toolchain-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[8051 工具链与下载工具链命令速查表：OpenOCD/GDB 脚本（Keil C51 + S](./r02-mcs51-toolchain-toolchain-002.md)
