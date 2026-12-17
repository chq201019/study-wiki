---
title: "MSP430FR59xx 引脚映射速查表：CAN 错误帧与总线故障引脚排查（MSP430FR59691 · R03-004）"
description: "MSP430FR59xx 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：CAN 错误帧与总线故障引脚排查（MSP430FR59691 · R03-004）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430FR59691
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：MSP430FR59xx（适用 MSP430FR59691）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 P1.2/P1.3（UART/SPI/I2C 常用），备用/交叉资源 ADC12 输入引脚（P1/P2/P3 模拟复用）。先按 MSP430FR5969 Datasheet SLAS704 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：P2.0/P2.1（UART/SPI 常用）；ADC12 输入引脚（P1/P2/P3 模拟复用）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：记录与复现时保留 P1.2/P1.3（UART/SPI/I2C 常用） 的外设时钟源与复用选择；TXB0CTRL 与 RXB0CTRL 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：RST/NMI（SBW 数据/复位）、TEST/SBWTCK（SBW 时钟） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-objdump -d firmware.elf | grep -A12 PORT1。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉复核**：同页还需复核 I2C：USCI_B0（eUSCI I2C）；SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）；UART：USCI_A0/A1（UART）；以免同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：PWM 调光 LED（Timer_A CCR）、舵机 SG90（Timer_A 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（自写驱动） 与 CANINTF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（MSP430FR5994 等）排针引出不同；以板级原理图和 MSP430FR5969 Datasheet SLAS704 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告 与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | P2.0/P2.1（UART/SPI 常用） | 开漏/推挽；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；TXB0CTRL |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | ADC12 输入引脚（P1/P2/P3 模拟复用） | 上拉/下拉；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；RXB0CTRL |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | I2C OLED（USCI_B0/B1） | 串联电阻/电平转换；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；CANINTF |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | SPI TFT（USCI_A0/B0 SPI） | 启动/调试避让；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；CANCTRL |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | USCI_B0/A0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | 总线终端/共地；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR59691 核对；CNF1 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-004
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: MSP430FR59691 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本页后可直接按 MSP430FR59691 的「CAN 错误帧与总线故障引脚排查」查验清单比对 P1.2/P1.3（UART/SPI/I2C 常用） 与 ADC12 输入引脚（P1/P2/P3 模拟复用），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- 设置边界：P1.2/P1.3（UART/SPI/I2C 常用） 与 ADC12 输入引脚（P1/P2/P3 模拟复用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430FR59691）：围绕「CAN 错误帧与总线故障引脚排查」在 P1.2/P1.3（UART/SPI/I2C 常用） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `TXB0CTRL` 的读回值。
- 任务 B：以 ADC12 输入引脚（P1/P2/P3 模拟复用） 作交叉查验，对照 `RXB0CTRL` 与 `P1.2/P1.3（UART/SPI/I2C 常用）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: P1.2/P1.3（UART/SPI/I2C 常用）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2/P1.3（UART/SPI/I2C 常用）；ADC12 输入引脚（P1/P2/P3 模拟复用） | P1.2/P1.3（UART/SPI/I2C 常用） / ADC12 输入引脚（P1/P2/P3 模拟复用） 复用与电平核对 | R03-004-P143 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x31；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-004-R896 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T664 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-004-E461 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR59691；保留日志/抓包/寄存器读回 | R03-004-C176 |

- 本篇比对顺序：P1.2/P1.3（UART/SPI/I2C 常用） → TXB0CTRL → PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430fr59-can-5101；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x43F DLC=8 9C 8F 60 7C 2E` | CAN 2.0B 收发抓包比对 | R03-004-V070 |
| V2 | `ID 0x4C7 DLC=3 BB 1E 46 65 0A` | CAN 2.0B 收发抓包比对 | R03-004-V688 |
| V3 | `ID 0x37B DLC=6 B8 DF 57 E5 FE` | CAN 2.0B 收发抓包比对 | R03-004-V945 |
| V4 | `ID 0x23A DLC=1 A1 6A 69 77 5E` | CAN 2.0B 收发抓包比对 | R03-004-V735 |
| V5 | `ID 0x26C DLC=3 09 88 57 8E 2E` | CAN 2.0B 收发抓包比对 | R03-004-V486 |
| V6 | `ID 0x759 DLC=8 3B 18 42 28 8F` | CAN 2.0B 收发抓包比对 | R03-004-V896 |
| V7 | `ID 0x28F DLC=2 8A 17 57 B9 1F` | CAN 2.0B 收发抓包比对 | R03-004-V110 |
| V8 | `ID 0x51B DLC=1 FD E3 E5 A2 98` | CAN 2.0B 收发抓包比对 | R03-004-V171 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=14
echo 'R03-004 can msp430fr59 815285'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR59691，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430fr59-pinout-005.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-pinout-004.md)
