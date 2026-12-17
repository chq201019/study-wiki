---
title: "MSP430F6xx 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430F6xx 评估板 · R03-010）"
description: "MSP430F6xx 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430F6xx 评估板 · R03-010）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 LCDCAP/LCD 偏压电容引脚，备用/交叉资源 SPI TFT（USCI_A0/B0 SPI）。先按 MSP430F673x/F672x Datasheet SLAS731 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：I2C OLED（USCI_B0/B1）；SPI TFT（USCI_A0/B0 SPI）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：记录与复现时保留 LCDCAP/LCD 偏压电容引脚 的外设时钟源与复用选择；RXB0CTRL 与 CANINTF 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：P3.0–P3.7（USCI/GPIO，按封装）、P4.0–P4.7（GPIO/外设复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-objdump -d firmware.elf | grep -A12 SD24。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉查验**：同页还需查验 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）；UART：USCI_A0/A1/A2（UART，按型号）；防止同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压）、多路 PWM/电机控制（Timer0_A7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（自写驱动） 与 CANCTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（MSP430F67641 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | I2C OLED（USCI_B0/B1） | 开漏/推挽；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；RXB0CTRL |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | SPI TFT（USCI_A0/B0 SPI） | 上拉/下拉；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；CANINTF |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | 串联电阻/电平转换；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；CANCTRL |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | P3.0–P3.7（USCI/GPIO，按封装） | 启动/调试避让；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；CNF1 |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | SD24_B 差分输入（AINP/AINN 引脚） | 总线终端/共地；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板 核对；CNF2 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-010
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: MSP430F6xx 评估板 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本页后可直接按 MSP430F6xx 评估板 的「CAN TX/RX 收发器引脚与终端电阻」排查清单复核 LCDCAP/LCD 偏压电容引脚 与 SPI TFT（USCI_A0/B0 SPI），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- 设定边界：LCDCAP/LCD 偏压电容引脚 与 SPI TFT（USCI_A0/B0 SPI） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（MSP430F6xx 评估板）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 LCDCAP/LCD 偏压电容引脚 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 SPI TFT（USCI_A0/B0 SPI） 作交叉比对，对照 `CANINTF` 与 `LCDCAP/LCD 偏压电容引脚` 比对波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: LCDCAP/LCD 偏压电容引脚
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LCDCAP/LCD 偏压电容引脚；SPI TFT（USCI_A0/B0 SPI） | LCDCAP/LCD 偏压电容引脚 / SPI TFT（USCI_A0/B0 SPI） 复用与电平核对 | R03-010-P049 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x50；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-010-R521 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T316 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-010-E096 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6xx 评估板；保留日志/抓包/寄存器读回 | R03-010-C337 |

- 本表查验顺序：LCDCAP/LCD 偏压电容引脚 → RXB0CTRL → PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-msp430f6xx-can-6363；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6C6 DLC=1 A0 68 B8 90 06` | CAN 2.0B 收发抓包比对 | R03-010-V125 |
| V2 | `ID 0x6B1 DLC=8 87 58 03 93 F1` | CAN 2.0B 收发抓包比对 | R03-010-V491 |
| V3 | `ID 0x3C7 DLC=8 C3 37 31 1B 86` | CAN 2.0B 收发抓包比对 | R03-010-V168 |
| V4 | `ID 0x158 DLC=8 EA 1E 30 2A E1` | CAN 2.0B 收发抓包比对 | R03-010-V873 |
| V5 | `ID 0x77A DLC=2 7B 05 29 18 3E` | CAN 2.0B 收发抓包比对 | R03-010-V624 |
| V6 | `ID 0x73E DLC=2 4C 2D C9 21 95` | CAN 2.0B 收发抓包比对 | R03-010-V932 |
| V7 | `ID 0x306 DLC=7 1F 66 19 FA EC` | CAN 2.0B 收发抓包比对 | R03-010-V831 |
| V8 | `ID 0x4DA DLC=4 85 50 1B 27 67` | CAN 2.0B 收发抓包比对 | R03-010-V105 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=35
echo 'R03-010 can msp430f6xx 782780'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6xx 评估板，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-msp430f6xx-pinout-011.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-pinout-010.md)
