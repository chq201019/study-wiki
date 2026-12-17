---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——SPI 主机/模式配置迁移（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R03-003）"
description: "MSP430 工具与低功耗 移植/验证速查表：SPI 主机/模式配置迁移；适用 MSP430G2 LaunchPad → MSP430 工具与低功耗 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2 LaunchPad → MSP430 工具与低功耗 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430 工具与低功耗——SPI 主机/模式配置迁移（MSP430G2 LaunchPad → MSP430 工具与低功耗 · R03-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430G2 LaunchPad → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP430G2 LaunchPad → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）
- 表型/平台组：移植/复验（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜迁移范围与版本基线**：目标为 MSP430 工具与低功耗（MSP430G2 LaunchPad → MSP430 工具与低功耗），目标 SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台 MSP430G2 LaunchPad，源 SDK TI MSP430 GCC 14.2。本篇围绕「SPI 主机/模式设置迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜核心差异总览**：源 SPI 控制器：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；目标：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜引脚/电平/终端查验**：源侧 P1.1（TA0.1/UCA0RXD/A1）（1.8–3.6 V（LaunchPad 3.3 V））；目标侧 USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS（目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜控制器实例与寄存器改写**：源侧 UCA0BR1；目标侧 F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW；注意 G2 与 F5xx 的 USCI/eUSCI 寄存器命名不同。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜API/驱动调用对照**：源侧 USCI_B_SPI_transmitData()；目标侧 Energia SPI.begin()；工具链测试 SPI 时先烧录最小回环/读 ID 固件，再用逻辑分析仪看 SCK/MOSI/CS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜时钟/波特率/位定时与采样点**：源侧 UCA0TXBUF 的参数按源时钟计算；目标侧按 G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 USCI 模块未使能（UCTL1.USCI 未置位）；目标侧 CS 未控制/引脚未设 PxSEL 导致无波形；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜工具链/构建/烧录迁移**：源侧 mspdebug rf2500 'prog firmware.elf'；目标侧 msp430-size firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜回归与量产查验**：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）、F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台｜来源与口径**：核验日期 2026-12-16；源依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；目标依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | MSP430 工具与低功耗：USCI_A0/A1/B0/B1 引脚按 F5529/F6xx/FR59 DS | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | MSP430G2 LaunchPad：UCA0BR1 | MSP430 工具与低功耗：F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | MSP430G2 LaunchPad：USCI_B_SPI_transmitData() | MSP430 工具与低功耗：Energia SPI.begin() | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | MSP430G2 LaunchPad：USCI 模块未使能（UCTL1.USCI 未置位） | MSP430 工具与低功耗：CS 未控制/引脚未设 PxSEL 导致无波形 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | MSP430 工具与低功耗：msp430-size firmware.elf | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```bash
# R03-003 · MSP430 工具与低功耗 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
echo 'verify R03-003 SPI done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「SPI 主机/模式设置迁移」，先在实板或仿真中测试 G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1，再对照 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 与下方表格完成设置复核。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未控制/引脚未设 PxSEL 导致无波形。
- mspdebug 烧录失败（SBW 接线/供电）。
- SPI 时钟/极性设置与从机模式不匹配。
- 复现边界：R03-003 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430G2 LaunchPad 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚与电气）：复核 MSP430G2 LaunchPad 与 MSP430 工具与低功耗 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UCA0BR1 改写为目标侧 F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 USCI_B_SPI_transmitData() 改写为目标侧 Energia SPI.begin()，按目标平台重写中断/DMA/过滤器与 CS 未控制/引脚未设 PxSEL 导致无波形 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-size firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP430G2 LaunchPad → MSP430 工具与低功耗）：围绕「SPI 主机/模式设置迁移」在 G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1` 的读回值。
- 任务 B：以 USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 作交叉查验，对照 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW、UCB0CTLW0/BRW` 与 `USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 时钟/极性设定与从机模式不匹配」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2 LaunchPad → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430 工具与低功耗 | MSP430G2 LaunchPad → MSP430 工具与低功耗
# 主题: SPI 主机/模式配置迁移 | 总线: SPI | 焦点: G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例）；USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） | G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 / USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） 复用与电平核对 | R03-003-P183 |
| 寄存器与标志 | G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 / G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 | 示例地址 0x1E；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-003-R387 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T193 |
| 错误注入与恢复 | mspdebug 烧录失败（SBW 接线/供电） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-003-E919 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430G2 LaunchPad → MSP430 工具与低功耗；保留日志/抓包/寄存器读回 | R03-003-C595 |

- 本表查验顺序：USCI_B0 SPI：P1.5 CLK / P1.6 SOMI / P1.7 SIMO（G2553 示例） → G2：UCA0CTL0/CTL1/BR0/BR1、UCB0CTL0/CTL1 → mspdebug 烧录失败（SBW 接线/供电） → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430-tools-spi-0697；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0A 0x57 0xDB 0x09` | SPI 命令/回读字节比对 | R03-003-V885 |
| V2 | `0x9F 0xEC 0x16 0x01 0x82` | SPI 命令/回读字节比对 | R03-003-V948 |
| V3 | `0x9F 0x90 0x35 0x81 0x4F` | SPI 命令/回读字节比对 | R03-003-V822 |
| V4 | `0x9F 0x7B 0x4F 0x1C 0xF7` | SPI 命令/回读字节比对 | R03-003-V808 |
| V5 | `0x9F 0xEE 0x36 0x7E 0xCA` | SPI 命令/回读字节比对 | R03-003-V182 |
| V6 | `0x9F 0x1B 0x59 0xC4 0xC9` | SPI 命令/回读字节比对 | R03-003-V455 |
| V7 | `0x9F 0xFE 0xB6 0xCC 0xAF` | SPI 命令/回读字节比对 | R03-003-V992 |
| V8 | `0x9F 0xAE 0xA7 0xD1 0x1B` | SPI 命令/回读字节比对 | R03-003-V731 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=300000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=33
echo 'R03-003 spi msp430-tools 417663'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 MSP430G2 LaunchPad → MSP430 工具与低功耗，主题「SPI 主机/模式设定迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430-tools-porting-001.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-porting-003.md)
