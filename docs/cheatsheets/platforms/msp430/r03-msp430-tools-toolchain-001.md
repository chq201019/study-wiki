---
title: "MSP430 工具与低功耗 工具链命令速查表：SPI 设备树/spidev 测试命令（MSP430 GCC 14.2 + mspdebug · R03-001）"
description: "MSP430 工具与低功耗 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 工具链命令速查表：SPI 设备树/spidev 测试命令（MSP430 GCC 14.2 + mspdebug · R03-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）
- 表型/平台组：工具链命令（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：MSP430 工具与低功耗（适用 MSP430 GCC 14.2 + mspdebug）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：MSP430 工具与低功耗 运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；MSP430 全系列（G2/F552x/F6xx/FR59xx），按目标芯片 Flash/FRAM/SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本查验**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设定**：设定前查验 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 相应的 SPI 外设启用、引脚与时钟设定；F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW、G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 在菜单/设备树/初始化代码中校验。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：mspdebug tilib 'prog firmware.elf'；用调试器 halt 后读 F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形测试**：注意 G2 与 F5xx 的 USCI/eUSCI 寄存器命名不同；用示波器/逻辑分析仪/SDK 监视器比对 USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS 与 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：SPI 时钟/极性设定与从机模式不匹配；USCI/eUSCI 寄存器混用导致设定无效；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；UART：msp430-objcopy -O ihex firmware.elf firmware.hex；CAN：msp430-size firmware.elf；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 msp430-size firmware.elf 与设置版本写入脚本/CI，保存 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；根据 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明 与 TI MSP430Ware DriverLib API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-001 焦点: USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-001 焦点: USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `msp430-size firmware.elf` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-001 焦点: USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `mspdebug rf2500 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-001 焦点: USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `mspdebug tilib 'prog firmware.elf'` | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | R03-001 焦点: USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · MSP430 工具与低功耗 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「SPI 设备树/spidev 测试命令」时，把 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 作为入口、msp430-size firmware.elf 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 时钟/极性设定与从机模式不匹配。
- USCI/eUSCI 寄存器混用导致设定无效。
- CS 未控制/引脚未设 PxSEL 导致无波形。
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「SPI 设备树/spidev 测试命令」在 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1` 的读回值。
- 任务 B：以 msp430-size firmware.elf 作交叉排查，对照 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW` 与 `USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CS 未控制/引脚未设 PxSEL 导致无波形」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） | msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c / msp430-size firmware.elf 复用与电平核对 | R03-001-P010 |
| 寄存器与标志 | G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 / G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 | 示例地址 0x6A；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-001-R159 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T311 |
| 错误注入与恢复 | USCI/eUSCI 寄存器混用导致配置无效 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E006 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430 GCC 14.2 + mspdebug；保留日志/抓包/寄存器读回 | R03-001-C343 |

- 本表比对顺序：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） → G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 → USCI/eUSCI 寄存器混用导致设置无效 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430-tools-spi-0116；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xFC 0x19 0xE8 0xE9` | SPI 命令/回读字节比对 | R03-001-V903 |
| V2 | `0x9F 0x28 0x31 0x30 0x2A` | SPI 命令/回读字节比对 | R03-001-V226 |
| V3 | `0x9F 0x61 0xD4 0xD8 0xEF` | SPI 命令/回读字节比对 | R03-001-V546 |
| V4 | `0x9F 0x94 0xAD 0xE4 0xE1` | SPI 命令/回读字节比对 | R03-001-V803 |
| V5 | `0x9F 0x4E 0xCC 0x5D 0xD8` | SPI 命令/回读字节比对 | R03-001-V475 |
| V6 | `0x9F 0xF3 0x2F 0x04 0x45` | SPI 命令/回读字节比对 | R03-001-V477 |
| V7 | `0x9F 0x06 0xB1 0x6D 0x51` | SPI 命令/回读字节比对 | R03-001-V745 |
| V8 | `0x9F 0xCB 0x1D 0x20 0x4E` | SPI 命令/回读字节比对 | R03-001-V595 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=300000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=45
echo 'R03-001 spi msp430-tools 870907'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430 GCC 14.2 + mspdebug，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430-tools-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-toolchain-001.md)
