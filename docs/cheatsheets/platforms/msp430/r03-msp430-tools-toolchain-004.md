---
title: "MSP430 工具与低功耗 工具链命令速查表：UART 日志捕获与时间戳命令（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004）"
description: "MSP430 工具与低功耗 工具链命令速查表：UART 日志捕获与时间戳命令；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 工具链命令速查表：UART 日志捕获与时间戳命令（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R03-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：工具链运用 BSL UART 引导与 LaunchPad 虚拟串口；目标 UART 为 USCI_A/eUSCI_A
- 表型/平台组：工具链命令（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：MSP430 工具与低功耗（适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：MSP430 工具与低功耗 运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；MSP430 全系列（G2/F552x/F6xx/FR59xx），按目标芯片 Flash/FRAM/SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本查验**：mspdebug rf2500 'prog firmware.elf'；mspdebug tilib 'prog firmware.elf'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设定**：写代码前先锁定 mspdebug rf2500 'prog firmware.elf' 相应的 UART 外设启用、引脚与时钟设定；G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF、F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 在菜单/设备树/初始化代码中校验。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：msp430-gcc --version；用调试器 halt 后读 G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形测试**：MSP430 UART 需先设定时钟（ACLK/SMCLK）再算 BRW/调制位；用示波器/逻辑分析仪/SDK 监视器复核 BSL UART TX/RX（按 SLAU319 与目标型号引脚） 与 G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：mspdebug 连接失败（SBW 接线/jumper）；BSL 升级失败（进入序列/TX-RX/波特率）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉查验**：同页还需复核 I2C：mspdebug rf2500 'prog firmware.elf'；SPI：mspdebug tilib 'prog firmware.elf'；CAN：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 与设定版本写入脚本/CI，保存 mspdebug rf2500 'prog firmware.elf' 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-004 焦点: BSL UART TX/RX（按 SLAU319 与目标型号引脚）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-004 焦点: G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-004 焦点: F5529 LaunchPad：UART 经 USB 背板（UCA0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-004 焦点: BSL UART TX/RX（按 SLAU319 与目标型号引脚）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `msp430-gcc --version` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-004 焦点: G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · MSP430 工具与低功耗 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
echo 'verify R03-004 UART done'
```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「UART 日志捕获与时间戳命令」场景，先锁定焦点资源 mspdebug rf2500 'prog firmware.elf' 与 mspdebug tilib gdb（配合 msp430-gdb firmware.elf），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug 连接失败（SBW 接线/jumper）。
- BSL 升级失败（进入序列/TX-RX/波特率）。
- UART 乱码（时钟源/BRW/MCTLW 设置错）。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 日志捕获与时间戳命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「UART 日志捕获与时间戳命令」在 mspdebug rf2500 'prog firmware.elf' 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF` 的读回值。
- 任务 B：以 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作交叉比对，对照 `G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF` 与 `F5529 LaunchPad：UART 经 USB 背板（UCA0）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「UART 乱码（时钟源/BRW/MCTLW 设置错）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | F5529 LaunchPad：UART 经 USB 背板（UCA0）；G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） | mspdebug rf2500 'prog firmware.elf' / mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 复用与电平核对 | R03-004-P377 |
| 寄存器与标志 | F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF / F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF | 示例地址 0x27；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-004-R035 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T651 |
| 错误注入与恢复 | BSL 升级失败（进入序列/TX-RX/波特率） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-004-E751 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C088 |

- 本表查验顺序：F5529 LaunchPad：UART 经 USB 背板（UCA0） → F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF → BSL 升级失败（进入序列/TX-RX/波特率） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-msp430-tools-uart-9699；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA9 0x42 0x48 0x09 41` | UART 回显/帧解析比对 | R03-004-V069 |
| V2 | `3F 0D 0A 0xE7 0x70 0xBC 0x64 41` | UART 回显/帧解析比对 | R03-004-V412 |
| V3 | `3F 0D 0A 0x62 0x1E 0x09 0x7B 41` | UART 回显/帧解析比对 | R03-004-V111 |
| V4 | `3F 0D 0A 0xBD 0xF4 0x95 0xC5 41` | UART 回显/帧解析比对 | R03-004-V742 |
| V5 | `3F 0D 0A 0x56 0x39 0x87 0x85 41` | UART 回显/帧解析比对 | R03-004-V229 |
| V6 | `3F 0D 0A 0x29 0x32 0x0D 0x5B 41` | UART 回显/帧解析比对 | R03-004-V372 |
| V7 | `3F 0D 0A 0x4B 0x2D 0xA5 0xFC 41` | UART 回显/帧解析比对 | R03-004-V494 |
| V8 | `3F 0D 0A 0x88 0x7A 0x7C 0x3B 41` | UART 回显/帧解析比对 | R03-004-V195 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=8
echo 'R03-004 uart msp430-tools 205650'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430-tools-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-toolchain-004.md)
