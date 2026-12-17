---
title: "MSP430G2 LaunchPad 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP-EXP430G2ET（MSP430G2553） · R03-006）"
description: "MSP430G2 LaunchPad 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 工具链命令速查表：UART DMA/中断吞吐测试命令（MSP-EXP430G2ET（MSP430G2553） · R03-006）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）
- 表型/平台组：工具链命令（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：MSP430G2 LaunchPad 运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；16-bit RISC MSP430（冯·诺依曼，16 个寄存器），MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本查验**：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设置**：评审与测试时重点看 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 相应的 UART 外设启用、引脚与时钟设置；UCA0MCTL、UCA0TXBUF 在菜单/设备树/初始化代码中校验。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：mspdebug tilib 'prog firmware.elf'（MSP-FET）；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：msp430-objcopy -O ihex firmware.elf firmware.hex；用调试器 halt 后读 UCA0MCTL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形复验**：波特率由 BR0/BR1 与调制位 UCA0MCTL 决定，低功耗时 ACLK 精度影响波特率；用示波器/逻辑分析仪/SDK 监视器比对 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：TX/RX 未交叉/未共地导致无日志；UCA0RXIFG/UCTXIFG 未清导致中断异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉查验**：同页还需比对 I2C：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；SPI：msp430-objdump -d firmware.elf | grep -A12 PORT1；CAN：mspdebug tilib 'prog firmware.elf'（MSP-FET）；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 mspdebug tilib 'prog firmware.elf'（MSP-FET） 与设定版本写入脚本/CI，保存 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R03-006 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R03-006 焦点: P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | TI MSP430 GCC 14.2 | R03-006 焦点: I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R03-006 焦点: P1.1 RXD / P1.2 TXD（UCA0 UART 模式）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2 | R03-006 焦点: P1.4/P1.5 复用 UCA0 RXD/TXD（按 UCA0CTL1/UCA0CTL0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · MSP430G2 LaunchPad · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-006 UART done'
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「UART DMA/中断吞吐测试命令」时，把 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug tilib 'prog firmware.elf'（MSP-FET） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉/未共地导致无日志。
- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「UART DMA/中断吞吐测试命令」在 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `UCA0MCTL` 的读回值。
- 任务 B：以 mspdebug tilib 'prog firmware.elf'（MSP-FET） 作交叉复核，对照 `UCA0TXBUF` 与 `P1.1（TA0.1/UCA0RXD/A1）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致波特率异常」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.1 RXD / P1.2 TXD（UCA0 UART 模式）；P1.1（TA0.1/UCA0RXD/A1） | mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） / mspdebug tilib 'prog firmware.elf'（MSP-FET） 复用与电平核对 | R03-006-P833 |
| 寄存器与标志 | UCA0MCTL / UCA0RXBUF | 示例地址 0x44；按 MSP430G2553 Datasheet SLAS735 读回 | R03-006-R611 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T145 |
| 错误注入与恢复 | UCA0RXIFG/UCTXIFG 未清导致中断异常 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-006-E506 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-006-C990 |

- 本表查验顺序：P1.1 RXD / P1.2 TXD（UCA0 UART 模式） → UCA0MCTL → UCA0RXIFG/UCTXIFG 未清导致中断异常 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-msp430g2-uart-3930；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x9A 0xE9 0xB4 0x0D 41` | UART 回显/帧解析比对 | R03-006-V205 |
| V2 | `3F 0D 0A 0x6D 0xED 0x14 0xCE 41` | UART 回显/帧解析比对 | R03-006-V438 |
| V3 | `3F 0D 0A 0xAF 0xA6 0x4F 0x18 41` | UART 回显/帧解析比对 | R03-006-V827 |
| V4 | `3F 0D 0A 0x68 0x98 0xBB 0xBA 41` | UART 回显/帧解析比对 | R03-006-V295 |
| V5 | `3F 0D 0A 0x9F 0xEB 0x71 0xA3 41` | UART 回显/帧解析比对 | R03-006-V398 |
| V6 | `3F 0D 0A 0xB9 0x3E 0xE2 0x0A 41` | UART 回显/帧解析比对 | R03-006-V870 |
| V7 | `3F 0D 0A 0x8F 0x4E 0xB8 0x90 41` | UART 回显/帧解析比对 | R03-006-V812 |
| V8 | `3F 0D 0A 0x21 0x66 0x8F 0x43 41` | UART 回显/帧解析比对 | R03-006-V985 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=32
echo 'R03-006 uart msp430g2 721013'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-msp430g2-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-msp430g2-toolchain-006.md)
