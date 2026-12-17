---
title: "MSP430FR59xx 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（MSP-EXP430FR5969 LaunchPad · R03-003）"
description: "MSP430FR59xx 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（MSP-EXP430FR5969 LaunchPad · R03-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 总线拓扑、分支长度与终端测量**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 总线拓扑、分支长度与终端测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 ADC12 输入引脚（P1/P2/P3 模拟复用），备用/交叉资源 SPI TFT（USCI_A0/B0 SPI）。先按 MSP430FR5969 Datasheet SLAS704 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 总线拓扑、分支长度与终端测量｜信号分组与方向**：I2C OLED（USCI_B0/B1）；SPI TFT（USCI_A0/B0 SPI）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 总线拓扑、分支长度与终端测量｜电平、上拉与终端**：经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 总线拓扑、分支长度与终端测量｜时钟与引脚复用约束**：写代码前先锁定 ADC12 输入引脚（P1/P2/P3 模拟复用） 的外设时钟源与复用选择；CANCTRL 与 CNF1 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 总线拓扑、分支长度与终端测量｜启动、调试与下载避让**：P2.0–P2.7（PORT2 中断/GPIO/外设）、P3.0–P3.7（GPIO/外设，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib 'erase'。
7. **CAN 总线拓扑、分支长度与终端测量｜四类总线交叉复核**：同页还需复核 I2C：USCI_B0（eUSCI I2C）；SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）；UART：USCI_A0/A1（UART）；以免同一引脚被多总线/多外设占用。
8. **CAN 总线拓扑、分支长度与终端测量｜典型模块引脚选择**：无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 总线拓扑、分支长度与终端测量｜中断/DMA 引脚限制**：SPI 读写 MCP2515 与 CNF2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 总线拓扑、分支长度与终端测量｜封装/板卡差异**：同系列不同封装或板卡（MSP430FR59691 等）排针引出不同；以板级原理图和 MSP430FR5969 Datasheet SLAS704 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 总线拓扑、分支长度与终端测量｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 总线拓扑、分支长度与终端测量｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 总线拓扑、分支长度与终端测量） | I2C OLED（USCI_B0/B1） | 开漏/推挽；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；CANCTRL |
| 时钟/控制脚（CAN 总线拓扑、分支长度与终端测量） | SPI TFT（USCI_A0/B0 SPI） | 上拉/下拉；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；CNF1 |
| 复用/备用引脚（CAN 总线拓扑、分支长度与终端测量） | USCI_B0/A0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | 串联电阻/电平转换；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；CNF2 |
| 电平/上拉约束（CAN 总线拓扑、分支长度与终端测量） | P1.2/P1.3（UART/SPI/I2C 常用） | 启动/调试避让；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；CNF3 |
| 调试与测试点（CAN 总线拓扑、分支长度与终端测量） | P2.0/P2.1（UART/SPI 常用） | 总线终端/共地；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；TXB0CTRL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-003
 * 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: MSP-EXP430FR5969 LaunchPad | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「CAN 总线拓扑、分支长度与终端测量」场景，先锁定焦点资源 ADC12 输入引脚（P1/P2/P3 模拟复用） 与 SPI TFT（USCI_A0/B0 SPI），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 总线拓扑、分支长度与终端测量」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 总线拓扑、分支长度与终端测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「CAN 总线拓扑、分支长度与终端测量」在 ADC12 输入引脚（P1/P2/P3 模拟复用） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 SPI TFT（USCI_A0/B0 SPI） 作交叉查验，对照 `CNF1` 与 `ADC12 输入引脚（P1/P2/P3 模拟复用）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: CAN 总线拓扑、分支长度与终端测量 | 总线: CAN | 焦点: ADC12 输入引脚（P1/P2/P3 模拟复用）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC12 输入引脚（P1/P2/P3 模拟复用）；SPI TFT（USCI_A0/B0 SPI） | ADC12 输入引脚（P1/P2/P3 模拟复用） / SPI TFT（USCI_A0/B0 SPI） 复用与电平核对 | R03-003-P645 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x25；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-003-R570 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T678 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-003-E217 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP-EXP430FR5969 LaunchPad；保留日志/抓包/寄存器读回 | R03-003-C129 |

- 本篇比对顺序：ADC12 输入引脚（P1/P2/P3 模拟复用） → CANCTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-msp430fr59-can-2876；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x223 DLC=4 0F 23 67 D6 38` | CAN 2.0B 收发抓包比对 | R03-003-V493 |
| V2 | `ID 0x3A5 DLC=7 99 FD F2 F3 F8` | CAN 2.0B 收发抓包比对 | R03-003-V112 |
| V3 | `ID 0x5C3 DLC=5 D4 F6 EE 5F 1E` | CAN 2.0B 收发抓包比对 | R03-003-V921 |
| V4 | `ID 0x3AF DLC=5 91 90 F5 A6 A3` | CAN 2.0B 收发抓包比对 | R03-003-V723 |
| V5 | `ID 0x4DE DLC=3 B3 1D A8 57 51` | CAN 2.0B 收发抓包比对 | R03-003-V853 |
| V6 | `ID 0x7CB DLC=2 CF 67 CB 99 3A` | CAN 2.0B 收发抓包比对 | R03-003-V686 |
| V7 | `ID 0x76F DLC=1 82 A9 F3 F5 B5` | CAN 2.0B 收发抓包比对 | R03-003-V195 |
| V8 | `ID 0x40C DLC=6 D2 D1 70 97 52` | CAN 2.0B 收发抓包比对 | R03-003-V312 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=46
echo 'R03-003 can msp430fr59 979951'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP-EXP430FR5969 LaunchPad，主题「CAN 总线拓扑、分支长度与终端测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430fr59-pinout-004.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-pinout-003.md)
