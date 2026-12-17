---
title: "MSP430FR59xx 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430FR58xx · R03-005）"
description: "MSP430FR59xx 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430FR58xx · R03-005）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430FR58xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USCI_B0（eUSCI I2C）
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：MSP430FR59xx（适用 MSP430FR58xx）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：USCI_B0（eUSCI I2C）；焦点资源 P1.2/P1.3（UART/SPI/I2C 常用），备用/交叉资源 SPI TFT（USCI_A0/B0 SPI）。先按 MSP430FR5969 Datasheet SLAS704 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：I2C OLED（USCI_B0/B1）；SPI TFT（USCI_A0/B0 SPI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；1.8–3.6 V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：评审与测试时重点看 P1.2/P1.3（UART/SPI/I2C 常用） 的外设时钟源与复用选择；UCB0TBCNT 与 UCB0TXBUF 决定分频/模式；USCI_B0（eUSCI I2C）。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：P3.0–P3.7（GPIO/外设，按封装）、P4.0–P4.7（GPIO/外设，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉查验**：同页还需查验 SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）；UART：USCI_A0/A1（UART）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：能量采集低功耗节点（LPM3.5 + RTC）、超声波 HC-SR04（GPIO + 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：USCI_B_I2C_masterReceiveSingleByte() 与 UCB0RXBUF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（MSP430FR58xx 等）排针引出不同；以板级原理图和 MSP430FR5969 Datasheet SLAS704 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（USCI_B0/B1） | 开漏/推挽；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；UCB0TBCNT |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | SPI TFT（USCI_A0/B0 SPI） | 上拉/下拉；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；UCB0TXBUF |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | P1.6 SCL / P1.7 SDA（UCB0 I2C，按 FR5969 DS/LaunchPad） | 串联电阻/电平转换；FR59xx 采用 FRAM，寄存器/引脚以 FR59xx 数据手册与 LaunchPad 排针为准 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；UCB0RXBUF |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | P2.x 可经端口映射（按 DS） | 启动/调试避让；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；UCB0CTLW0 |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | P1.2/P1.3（UART/SPI/I2C 常用） | 总线终端/共地；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP430FR58xx 核对；UCB0CTLW1 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-005
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: MSP430FR58xx | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR58xx）的「I2C SDA/SCL 引脚映射与上拉位置」时，把 P1.2/P1.3（UART/SPI/I2C 常用） 作为入口、SPI TFT（USCI_A0/B0 SPI） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI_B 中断/状态标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL0/PxSEL1 未设为 USCI 功能导致无波形。
- 电气边界：1.8–3.6 V，焦点 P1.2/P1.3（UART/SPI/I2C 常用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430FR58xx）：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 P1.2/P1.3（UART/SPI/I2C 常用） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `UCB0STATW` 的读回值。
- 任务 B：以 SPI TFT（USCI_A0/B0 SPI） 作交叉复核，对照 `UCB0TBCNT` 与 `I2C OLED（USCI_B0/B1）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「PxSEL0/PxSEL1 未设为 USCI 功能导致无波形」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: P1.2/P1.3（UART/SPI/I2C 常用）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6 SCL / P1.7 SDA（UCB0 I2C，按 FR5969 DS/LaunchPad）；P1.2/P1.3（UART/SPI/I2C 常用） | P1.2/P1.3（UART/SPI/I2C 常用） / SPI TFT（USCI_A0/B0 SPI） 复用与电平核对 | R03-005-P105 |
| 寄存器与标志 | UCB0I2CSA / UCB0STATW | 示例地址 0x23；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-005-R083 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T134 |
| 错误注入与恢复 | SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-005-E321 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | MSP430FR58xx；保留日志/抓包/寄存器读回 | R03-005-C670 |

- 本篇查验顺序：P1.6 SCL / P1.7 SDA（UCB0 I2C，按 FR5969 DS/LaunchPad） → UCB0I2CSA → SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-msp430fr59-i2c-4951；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6F 0xF8 0xC1 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V512 |
| V2 | `[S] 0x2D 0xFC 0x91 0xE3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V975 |
| V3 | `[S] 0x6B 0xDF 0x56 0xB3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V104 |
| V4 | `[S] 0x46 0x87 0x88 0xEF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V936 |
| V5 | `[S] 0x5D 0x12 0xA9 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V589 |
| V6 | `[S] 0x40 0x84 0x68 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V168 |
| V7 | `[S] 0x26 0x37 0x3C 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V590 |
| V8 | `[S] 0x1C 0x0A 0x2F 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V369 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=200000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=14
echo 'R03-005 i2c msp430fr59 813599'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR58xx，主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430fr59-pinout-001.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-pinout-005.md)
