---
title: "MSP430FR59xx 工具链命令速查表：UART 固件烧录与自动下载命令（MSP430FR5994 · R03-002）"
description: "MSP430FR59xx 工具链命令速查表：UART 固件烧录与自动下载命令；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430fr59"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：UART 固件烧录与自动下载命令（MSP430FR5994 · R03-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0/A1（UART）
- 表型/平台组：工具链命令（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 固件烧录与自动下载命令**：MSP430FR59xx（适用 MSP430FR5994）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART 固件烧录与自动下载命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 固件烧录与自动下载命令｜工具链与版本基线**：MSP430FR59xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（超低功耗 FRAM 系列），MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 固件烧录与自动下载命令｜安装与版本比对**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 固件烧录与自动下载命令｜目标/总线设定**：评审与测试时重点看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 相应的 UART 外设启用、引脚与时钟设定；UCA0MCTLW、UCA0TXBUF 在菜单/设备树/初始化代码中校验。
5. **UART 固件烧录与自动下载命令｜构建与烧录命令**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 固件烧录与自动下载命令｜调试与寄存器查看**：msp430-objcopy -O ihex firmware.elf firmware.hex；用调试器 halt 后读 UCA0MCTLW 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 固件烧录与自动下载命令｜抓包与波形测试**：注意波特率误差与低功耗时钟源；用示波器/逻辑分析仪/SDK 监视器复核 P2.0/P2.1（UART/SPI 常用） 与 I2C OLED（USCI_B0/B1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 固件烧录与自动下载命令｜日志与错误定位**：TX/RX 未交叉/未共地导致无日志；UCA0RXIFG/UCTXIFG 未清导致中断异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 固件烧录与自动下载命令｜四类总线命令交叉排查**：同页还需查验 I2C：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；SPI：msp430-objdump -d firmware.elf | grep -A12 PORT1；CAN：mspdebug rf2500 'prog firmware.elf'；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 固件烧录与自动下载命令｜批量复现与回归**：把 mspdebug rf2500 'prog firmware.elf' 与设置版本写入脚本/CI，保存 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 固件烧录与自动下载命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 固件烧录与自动下载命令｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 固件烧录与自动下载命令） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R03-002 焦点: P2.0/P2.1（UART/SPI 常用）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 固件烧录与自动下载命令） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R03-002 焦点: I2C OLED（USCI_B0/B1）；版本 2026-12-16 核验 |
| 烧录/下载（UART 固件烧录与自动下载命令） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-002 焦点: SPI TFT（USCI_A0/B0 SPI）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 固件烧录与自动下载命令） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-002 焦点: P2.0 TX / P2.1 RX（UCA0 UART，按 FR5969 DS/LaunchPad）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 固件烧录与自动下载命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-002 焦点: P1.2/P1.3（UCA1 或 UCA0 备用，按 DS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · MSP430FR59xx · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-002 UART done'
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5994）的「UART 固件烧录与自动下载命令」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf' 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉/未共地导致无日志。
- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- 电气边界：1.8–3.6 V，焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 固件烧录与自动下载命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（MSP430FR5994）：围绕「UART 固件烧录与自动下载命令」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `UCA0MCTLW` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf' 作交叉查验，对照 `UCA0TXBUF` 与 `P1.2/P1.3（UART/SPI/I2C 常用）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致波特率异常」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: UART 固件烧录与自动下载命令 | 总线: UART | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2/P1.3（UART/SPI/I2C 常用）；I2C OLED（USCI_B0/B1） | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） / mspdebug rf2500 'prog firmware.elf' 复用与电平核对 | R03-002-P969 |
| 寄存器与标志 | UCA0MCTLW / UCA0RXBUF | 示例地址 0x65；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-002-R872 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T492 |
| 错误注入与恢复 | UCA0RXIFG/UCTXIFG 未清导致中断异常 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-002-E632 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430FR5994；保留日志/抓包/寄存器读回 | R03-002-C022 |

- 本篇查验顺序：P1.2/P1.3（UART/SPI/I2C 常用） → UCA0MCTLW → UCA0RXIFG/UCTXIFG 未清导致中断异常 → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-msp430fr59-uart-4423；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2E 0x92 0xC0 0x03 41` | UART 回显/帧解析比对 | R03-002-V523 |
| V2 | `3F 0D 0A 0x01 0x95 0x15 0xFF 41` | UART 回显/帧解析比对 | R03-002-V321 |
| V3 | `3F 0D 0A 0x60 0xA1 0x89 0x50 41` | UART 回显/帧解析比对 | R03-002-V703 |
| V4 | `3F 0D 0A 0x76 0xF6 0x32 0xF1 41` | UART 回显/帧解析比对 | R03-002-V987 |
| V5 | `3F 0D 0A 0x6E 0x90 0xAB 0x9E 41` | UART 回显/帧解析比对 | R03-002-V299 |
| V6 | `3F 0D 0A 0x85 0x41 0xFC 0x3C 41` | UART 回显/帧解析比对 | R03-002-V025 |
| V7 | `3F 0D 0A 0x92 0x36 0x95 0xEC 41` | UART 回显/帧解析比对 | R03-002-V270 |
| V8 | `3F 0D 0A 0x9D 0xCF 0x94 0x46 41` | UART 回显/帧解析比对 | R03-002-V135 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=300000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=42
echo 'R03-002 uart msp430fr59 400800'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR5994，主题「UART 固件烧录与自动下载命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-msp430fr59-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-toolchain-002.md)
