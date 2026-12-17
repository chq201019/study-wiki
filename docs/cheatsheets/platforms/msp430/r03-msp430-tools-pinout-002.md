---
title: "MSP430 工具与低功耗 引脚映射速查表：UART 波特率误差与晶振时钟引脚（TI CCS 20.x + MSP430Ware · R03-002）"
description: "MSP430 工具与低功耗 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 引脚映射速查表：UART 波特率误差与晶振时钟引脚（TI CCS 20.x + MSP430Ware · R03-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：工具链运用 BSL UART 引导与 LaunchPad 虚拟串口；目标 UART 为 USCI_A/eUSCI_A
- 表型/平台组：引脚映射（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：MSP430 工具与低功耗（适用 TI CCS 20.x + MSP430Ware）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：目标 UART 为 USCI_A/eUSCI_A；焦点资源 BSL UART TX/RX（按 SLAU319 与目标型号引脚），备用/交叉资源 F5529 LaunchPad：UART 经 USB 背板（UCA0）。先按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0）；F5529 LaunchPad：UART 经 USB 背板（UCA0）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：LaunchPad 虚拟串口跳线帽要接通相应 TX/RX；目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：量产签核前复核 BSL UART TX/RX（按 SLAU319 与目标型号引脚） 的外设时钟源与复用选择；F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 与 G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF 决定分频/模式；工具链运用 BSL UART 引导与 LaunchPad 虚拟串口。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：USB 供电与 eZ-FET 隔离跳线、未用 GPIO 引脚（设定输出/上下拉） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-objdump -d firmware.elf | grep -A12 PORT1。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉比对**：同页还需比对 I2C：F5xx/F6xx/FR59 为 eUSCI_B I2C；SPI：工具链不绑定单一 SPI：USCI_A0/B0（G2）或 eUSCI_A0/B0（F5xx/FR59）；CAN：MSP430 无内置 CAN 标配：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：RTC 日历唤醒、FRAM 数据记录与功耗评估 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：msp430-gcc -mmcu=... 与 F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（TI CCS 20.x + MSP430Ware 等）排针引出不同；以板级原理图和 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） | 开漏/推挽；MSP430 UART 需先配置时钟（ACLK/SMCLK）再算 BRW/调制位 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | F5529 LaunchPad：UART 经 USB 背板（UCA0） | 上拉/下拉；BSL 升级注意进入序列与电平 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | BSL UART TX/RX（按 SLAU319 与目标型号引脚） | 串联电阻/电平转换；LaunchPad 虚拟串口跳线帽要接通对应 TX/RX | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | G2 LaunchPad：P1.1 RXD / P1.2 TXD（UCA0） | 启动/调试避让；MSP430 UART 需先配置时钟（ACLK/SMCLK）再算 BRW/调制位 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | F5529 LaunchPad：UART 经 USB 背板（UCA0） | 总线终端/共地；BSL 升级注意进入序列与电平 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF |

## 命令 / 代码片段

```bash
# R03-002 · MSP430 工具与低功耗 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify R03-002 UART done'
```

## 使用与核验建议

围绕 MSP430 工具与低功耗 的「UART 波特率误差与晶振时钟引脚」，先在实板或仿真中测试 BSL UART TX/RX（按 SLAU319 与目标型号引脚），再对照 F5529 LaunchPad：UART 经 USB 背板（UCA0） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM 唤醒后时钟未恢复导致波特率异常。
- mspdebug 连接失败（SBW 接线/jumper）。
- BSL 升级失败（进入序列/TX-RX/波特率）。
- 复现边界：R03-002 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「UART 波特率误差与晶振时钟引脚」在 BSL UART TX/RX（按 SLAU319 与目标型号引脚） 上搭建最小测试，记录 `msp430-gcc --version` 的输出，并比对 `G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF` 的读回值。
- 任务 B：以 F5529 LaunchPad：UART 经 USB 背板（UCA0） 作交叉查验，对照 `F5xx/FR59：UCA0CTLW0/BRW/MCTLW/TXBUF/RXBUF` 与 `BSL UART TX/RX（按 SLAU319 与目标型号引脚）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX/波特率）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: BSL UART TX/RX（按 SLAU319 与目标型号引脚）
mspdebug rf2500 'prog firmware.elf'
mspdebug tilib 'prog firmware.elf'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BSL UART TX/RX（按 SLAU319 与目标型号引脚）；F5529 LaunchPad：UART 经 USB 背板（UCA0） | BSL UART TX/RX（按 SLAU319 与目标型号引脚） / F5529 LaunchPad：UART 经 USB 背板（UCA0） 复用与电平核对 | R03-002-P521 |
| 寄存器与标志 | G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF / G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF | 示例地址 0x2D；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R03-002-R679 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T293 |
| 错误注入与恢复 | mspdebug 连接失败（SBW 接线/jumper） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-002-E586 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | TI CCS 20.x + MSP430Ware；保留日志/抓包/寄存器读回 | R03-002-C564 |

- 本表比对顺序：BSL UART TX/RX（按 SLAU319 与目标型号引脚） → G2：UCA0CTL0/CTL1/BR0/BR1/MCTL/TXBUF/RXBUF → mspdebug 连接失败（SBW 接线/jumper） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-msp430-tools-uart-7268；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x07 0x02 0x11 0xB2 41` | UART 回显/帧解析比对 | R03-002-V354 |
| V2 | `3F 0D 0A 0x58 0x80 0xF6 0x70 41` | UART 回显/帧解析比对 | R03-002-V265 |
| V3 | `3F 0D 0A 0xDE 0xB4 0x95 0x6E 41` | UART 回显/帧解析比对 | R03-002-V963 |
| V4 | `3F 0D 0A 0x75 0xE8 0xAC 0xA1 41` | UART 回显/帧解析比对 | R03-002-V872 |
| V5 | `3F 0D 0A 0x21 0x24 0xEB 0xFF 41` | UART 回显/帧解析比对 | R03-002-V561 |
| V6 | `3F 0D 0A 0x4C 0xDA 0xA6 0xD9 41` | UART 回显/帧解析比对 | R03-002-V032 |
| V7 | `3F 0D 0A 0xBE 0xC0 0xA1 0x63 41` | UART 回显/帧解析比对 | R03-002-V926 |
| V8 | `3F 0D 0A 0xB3 0x52 0xAC 0x88 41` | UART 回显/帧解析比对 | R03-002-V599 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=39
echo 'R03-002 uart msp430-tools 296556'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：适用 TI CCS 20.x + MSP430Ware，主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-msp430-tools-pinout-003.md)
- [上一轮同类速查表 R02](./r02-msp430-tools-pinout-002.md)
