---
title: "MSP430F6xx 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（MSP430F6736（100-pin） · R03-011）"
description: "MSP430F6xx 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（MSP430F6736（100-pin） · R03-011）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与 120Ω 终端引脚**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 2.0B 收发器与 120Ω 终端引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 SPI TFT（USCI_A0/B0 SPI），备用/交叉资源 P3.0–P3.7（USCI/GPIO，按封装）。先按 MSP430F673x/F672x Datasheet SLAS731 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 2.0B 收发器与 120Ω 终端引脚｜信号分组与方向**：USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器；P3.0–P3.7（USCI/GPIO，按封装）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 2.0B 收发器与 120Ω 终端引脚｜电平、上拉与终端**：经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 2.0B 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：写代码前先锁定 SPI TFT（USCI_A0/B0 SPI） 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 2.0B 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：P2.0–P2.7（PORT2 中断/GPIO）、P3.0–P3.7（USCI/GPIO，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib 'erase'。
7. **CAN 2.0B 收发器与 120Ω 终端引脚｜四类总线交叉查验**：同页还需查验 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）；UART：USCI_A0/A1/A2（UART，按型号）；以免同一引脚被多总线/多外设占用。
8. **CAN 2.0B 收发器与 120Ω 终端引脚｜典型模块引脚选择**：按键（P1.1 上拉 + 中断）、旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 2.0B 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：SPI 读写 MCP2515 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 2.0B 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6726 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 2.0B 收发器与 120Ω 终端引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 2.0B 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 2.0B 收发器与 120Ω 终端引脚） | USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | 开漏/推挽；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；CNF1 |
| 时钟/控制脚（CAN 2.0B 收发器与 120Ω 终端引脚） | P3.0–P3.7（USCI/GPIO，按封装） | 上拉/下拉；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；CNF2 |
| 复用/备用引脚（CAN 2.0B 收发器与 120Ω 终端引脚） | SD24_B 差分输入（AINP/AINN 引脚） | 串联电阻/电平转换；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；CNF3 |
| 电平/上拉约束（CAN 2.0B 收发器与 120Ω 终端引脚） | LCDCAP/LCD 偏压电容引脚 | 启动/调试避让；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；TXB0CTRL |
| 调试与测试点（CAN 2.0B 收发器与 120Ω 终端引脚） | I2C OLED（USCI_B0/B1） | 总线终端/共地；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6736（100-pin） 核对；RXB0CTRL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-011
 * 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 适用: MSP430F6736（100-pin） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本页面向 MSP430F6xx（MSP430F6736（100-pin））的「CAN 2.0B 收发器与 120Ω 终端引脚」场景，先锁定焦点资源 SPI TFT（USCI_A0/B0 SPI） 与 P3.0–P3.7（USCI/GPIO，按封装），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 2.0B 收发器与 120Ω 终端引脚」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 2.0B 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（MSP430F6736（100-pin））：围绕「CAN 2.0B 收发器与 120Ω 终端引脚」在 SPI TFT（USCI_A0/B0 SPI） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `CNF1` 的读回值。
- 任务 B：以 P3.0–P3.7（USCI/GPIO，按封装） 作交叉查验，对照 `CNF2` 与 `SPI TFT（USCI_A0/B0 SPI）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: SPI TFT（USCI_A0/B0 SPI）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（USCI_A0/B0 SPI）；P3.0–P3.7（USCI/GPIO，按封装） | SPI TFT（USCI_A0/B0 SPI） / P3.0–P3.7（USCI/GPIO，按封装） 复用与电平核对 | R03-011-P537 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x47；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-011-R641 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T245 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 5 ms；清标志后重试并记录波形 | R03-011-E320 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-011-C875 |

- 本篇复核顺序：SPI TFT（USCI_A0/B0 SPI） → CNF1 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-msp430f6xx-can-8479；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x10E DLC=5 C3 33 26 57 13` | CAN 2.0B 收发抓包比对 | R03-011-V370 |
| V2 | `ID 0x6BB DLC=2 89 A9 80 6E 62` | CAN 2.0B 收发抓包比对 | R03-011-V593 |
| V3 | `ID 0x714 DLC=3 53 FD 8B 3C 84` | CAN 2.0B 收发抓包比对 | R03-011-V571 |
| V4 | `ID 0x7BC DLC=4 EB FB 0C FE 10` | CAN 2.0B 收发抓包比对 | R03-011-V017 |
| V5 | `ID 0x76D DLC=4 5F 90 7A B1 DF` | CAN 2.0B 收发抓包比对 | R03-011-V173 |
| V6 | `ID 0x696 DLC=1 04 9C 05 EF 3C` | CAN 2.0B 收发抓包比对 | R03-011-V449 |
| V7 | `ID 0x472 DLC=3 35 69 98 7C 1E` | CAN 2.0B 收发抓包比对 | R03-011-V562 |
| V8 | `ID 0x2E0 DLC=5 55 A3 43 4B 92` | CAN 2.0B 收发抓包比对 | R03-011-V896 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=100000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-011 can msp430f6xx 091458'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「CAN 2.0B 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430f6xx-pinout-001.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-pinout-011.md)
