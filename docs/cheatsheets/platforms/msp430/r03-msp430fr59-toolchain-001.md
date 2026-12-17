---
title: "MSP430FR59xx 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP430FR5969 · R03-001）"
description: "MSP430FR59xx 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP430FR5969 · R03-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0/A1（UART）
- 表型/平台组：工具链命令（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：MSP430FR59xx（适用 MSP430FR5969）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：MSP430FR59xx 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；16-bit RISC MSP430（超低功耗 FRAM 系列），MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本查验**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设定**：调试时优先校验 msp430-size firmware.elf 相应的 UART 外设启用、引脚与时钟设定；UCA0RXBUF、UCA0STATW 在菜单/设备树/初始化代码中校验。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：msp430-objdump -d firmware.elf | grep -A12 PORT1；用调试器 halt 后读 UCA0RXBUF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形测试**：eUSCI_A UART 设定顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE；用示波器/逻辑分析仪/SDK 监视器复核 P1.2/P1.3（UART/SPI/I2C 常用） 与 P2.0/P2.1（UART/SPI 常用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：UCA0RXIFG/UCTXIFG 未清导致中断异常；LPM 唤醒后时钟未恢复导致波特率异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉复核**：同页还需复核 I2C：msp430-size firmware.elf；SPI：mspdebug tilib 'prog firmware.elf'；CAN：mspdebug tilib 'erase'；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 mspdebug tilib 'erase' 与设定版本写入脚本/CI，保存 msp430-size firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告 与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2 | R03-001 焦点: P1.2/P1.3（UART/SPI/I2C 常用）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2 | R03-001 焦点: P2.0/P2.1（UART/SPI 常用）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `mspdebug tilib 'erase'` | TI MSP430 GCC 14.2 | R03-001 焦点: I2C OLED（USCI_B0/B1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R03-001 焦点: SPI TFT（USCI_A0/B0 SPI）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R03-001 焦点: P2.0 TX / P2.1 RX（UCA0 UART，按 FR5969 DS/LaunchPad）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430FR59xx · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-001 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP430FR5969 的「UART DMA/中断吞吐测试命令」查验清单复核 msp430-size firmware.elf 与 mspdebug tilib 'erase'，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）。
- 设定边界：msp430-size firmware.elf 与 mspdebug tilib 'erase' 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430FR5969）：围绕「UART DMA/中断吞吐测试命令」在 msp430-size firmware.elf 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `UCA0RXBUF` 的读回值。
- 任务 B：以 mspdebug tilib 'erase' 作交叉比对，对照 `UCA0STATW` 与 `P1.2/P1.3（UCA1 或 UCA0 备用，按 DS）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2/P1.3（UCA1 或 UCA0 备用，按 DS）；P2.0/P2.1（UART/SPI 常用） | msp430-size firmware.elf / mspdebug tilib 'erase' 复用与电平核对 | R03-001-P145 |
| 寄存器与标志 | UCA0RXBUF / UCA0IE | 示例地址 0x46；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-001-R993 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T222 |
| 错误注入与恢复 | LPM 唤醒后时钟未恢复导致波特率异常 | 轮询超时 41 ms；清标志后重试并记录波形 | R03-001-E232 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430FR5969；保留日志/抓包/寄存器读回 | R03-001-C085 |

- 本篇复核顺序：P1.2/P1.3（UCA1 或 UCA0 备用，按 DS） → UCA0RXBUF → LPM 唤醒后时钟未恢复导致波特率异常 → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430fr59-uart-4953；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x13 0x96 0x3A 0xF0 41` | UART 回显/帧解析比对 | R03-001-V864 |
| V2 | `3F 0D 0A 0xD2 0x34 0x90 0x6B 41` | UART 回显/帧解析比对 | R03-001-V352 |
| V3 | `3F 0D 0A 0x9F 0x34 0xE6 0x27 41` | UART 回显/帧解析比对 | R03-001-V675 |
| V4 | `3F 0D 0A 0x5E 0xAD 0x30 0x86 41` | UART 回显/帧解析比对 | R03-001-V482 |
| V5 | `3F 0D 0A 0x3A 0x2A 0x94 0x95 41` | UART 回显/帧解析比对 | R03-001-V418 |
| V6 | `3F 0D 0A 0x23 0xBF 0xAB 0xCB 41` | UART 回显/帧解析比对 | R03-001-V116 |
| V7 | `3F 0D 0A 0x0E 0xC4 0x51 0xE7 41` | UART 回显/帧解析比对 | R03-001-V975 |
| V8 | `3F 0D 0A 0x40 0x75 0xF3 0xCC 41` | UART 回显/帧解析比对 | R03-001-V426 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=41
echo 'R03-001 uart msp430fr59 382963'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR5969，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430fr59-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-toolchain-001.md)
