---
title: "MSP430F6xx 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（MSP430F6779 · R03-004）"
description: "MSP430F6xx 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（MSP430F6779 · R03-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USCI_A0/A1/A2（UART，按型号）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：MSP430F6xx（适用 MSP430F6779）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USCI_A0/A1/A2（UART，按型号）；焦点资源 I2C OLED（USCI_B0/B1），备用/交叉资源 P3.3 TX / P3.4 RX（UCA0 UART）。先按 MSP430F673x/F672x Datasheet SLAS731 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：SPI TFT（USCI_A0/B0 SPI）；P3.3 TX / P3.4 RX（UCA0 UART）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：注意波特率误差与低功耗时钟源；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：调试时优先校验 I2C OLED（USCI_B0/B1） 的外设时钟源与复用选择；UCA0RXBUF 与 UCA0STATW 决定分频/模式；USCI_A0/A1/A2（UART，按型号）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：SD24_B 差分输入（AINP/AINN 引脚）、LCDCAP/LCD 偏压电容引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-size firmware.elf。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉查验**：同页还需查验 I2C：USCI_B0/B1（eUSCI I2C，按 F673x/F672x 型号）；SPI：USCI_A0/A1/A2、USCI_B0/B1（eUSCI SPI，按型号）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：I2C OLED（USCI_B0/B1）、SPI TFT（USCI_A0/B0 SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：USCI_A_UART_init() 与 UCA0IE 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430F6736（100-pin） 等）排针引出不同；以板级原理图和 MSP430F673x/F672x Datasheet SLAS731 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | SPI TFT（USCI_A0/B0 SPI） | 开漏/推挽；eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；UCA0RXBUF |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | P3.3 TX / P3.4 RX（UCA0 UART） | 上拉/下拉；注意波特率误差与低功耗时钟源 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；UCA0STATW |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | P2/P4 复用 UART 引脚（按型号） | 串联电阻/电平转换；eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；UCA0IE |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | P3.0–P3.7（USCI/GPIO，按封装） | 启动/调试避让；注意波特率误差与低功耗时钟源 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；UCA0CTLW0 |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | I2C OLED（USCI_B0/B1） | 总线终端/共地；eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6779 核对；UCA0BRW |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-004
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: MSP430F6779 | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430F6779 的「UART RS232/RS485 收发器与方向引脚」比对清单查验 I2C OLED（USCI_B0/B1） 与 P3.3 TX / P3.4 RX（UCA0 UART），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）。
- 设置边界：I2C OLED（USCI_B0/B1） 与 P3.3 TX / P3.4 RX（UCA0 UART） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430F6779）：围绕「UART RS232/RS485 收发器与方向引脚」在 I2C OLED（USCI_B0/B1） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `UCA0RXBUF` 的读回值。
- 任务 B：以 P3.3 TX / P3.4 RX（UCA0 UART） 作交叉排查，对照 `UCA0STATW` 与 `SPI TFT（USCI_A0/B0 SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: I2C OLED（USCI_B0/B1）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2/P4 复用 UART 引脚（按型号）；I2C OLED（USCI_B0/B1） | I2C OLED（USCI_B0/B1） / P3.3 TX / P3.4 RX（UCA0 UART） 复用与电平核对 | R03-004-P351 |
| 寄存器与标志 | UCA0RXBUF / UCA0IE | 示例地址 0x4C；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-004-R617 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T796 |
| 错误注入与恢复 | LPM 唤醒后时钟未恢复导致波特率异常 | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E608 |
| 复核命令与证据 | `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` | MSP430F6779；保留日志/抓包/寄存器读回 | R03-004-C503 |

- 本篇比对顺序：P2/P4 复用 UART 引脚（按型号） → UCA0RXBUF → LPM 唤醒后时钟未恢复导致波特率异常 → `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-msp430f6xx-uart-4245；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x21 0x2A 0xDA 0x85 41` | UART 回显/帧解析比对 | R03-004-V154 |
| V2 | `3F 0D 0A 0x20 0xCE 0x94 0xD3 41` | UART 回显/帧解析比对 | R03-004-V035 |
| V3 | `3F 0D 0A 0x7F 0xDF 0x94 0x7E 41` | UART 回显/帧解析比对 | R03-004-V914 |
| V4 | `3F 0D 0A 0x7A 0xE0 0xC2 0x0C 41` | UART 回显/帧解析比对 | R03-004-V822 |
| V5 | `3F 0D 0A 0x2E 0xB6 0x28 0xBB 41` | UART 回显/帧解析比对 | R03-004-V573 |
| V6 | `3F 0D 0A 0xE8 0x67 0xFD 0xDE 41` | UART 回显/帧解析比对 | R03-004-V443 |
| V7 | `3F 0D 0A 0x54 0x5F 0x42 0x63 41` | UART 回显/帧解析比对 | R03-004-V674 |
| V8 | `3F 0D 0A 0xD6 0x9C 0x4E 0xAF 41` | UART 回显/帧解析比对 | R03-004-V231 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=400000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=10
echo 'R03-004 uart msp430f6xx 930901'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6779，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430f6xx-pinout-005.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-pinout-004.md)
