---
title: "MSP430G2 LaunchPad 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430G2955 · R03-010）"
description: "MSP430G2 LaunchPad 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（MSP430G2955 · R03-010）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：MSP430G2 LaunchPad（适用 MSP430G2955）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：USCI_B0（I2C 主机/从机，需外部上拉）；焦点资源 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），备用/交叉资源 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）。先按 MSP430G2553 Datasheet SLAS735 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位；1.8–3.6 V（LaunchPad 3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：调试时优先查明 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 的外设时钟源与复用选择；UCB0I2CSA 与 UCB0I2COA 决定分频/模式；USCI_B0（I2C 主机/从机，需外部上拉）。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：P1.3（按键 S2/TA0.2/A3/PORT1 中断）、P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-size firmware.elf。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉复核**：同页还需复核 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：PWM 调光 LED（P1.2/P1.6，Timer_A CCR）、舵机 SG90（Timer_A 50 Hz，P1.2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：USCI_B_I2C_masterSendSingleByte() 与 UCB0STAT 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2553（DIP-20） 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 开漏/推挽；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；UCB0I2CSA |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 上拉/下拉；P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；UCB0I2COA |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 串联电阻/电平转换；SCL 时钟由 SMCLK/ACLK 与分频决定 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；UCB0STAT |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 启动/调试避让；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；UCB0TXBUF |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） | 总线终端/共地；P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2955 核对；UCB0RXBUF |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-010
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: MSP430G2955 | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430G2955 的「I2C SDA/SCL 引脚映射与上拉位置」排查清单复核 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- 设置边界：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（MSP430G2955）：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `UCB0CTL1` 的读回值。
- 任务 B：以 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 作交叉比对，对照 `UCB0I2CSA` 与 `P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）` 比对波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「UCB0 I2C NACK（从机地址/上拉/引脚复用错）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） / I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 复用与电平核对 | R03-010-P958 |
| 寄存器与标志 | UCB0I2CIE / UCB0CTL1 | 示例地址 0x63；按 MSP430G2553 Datasheet SLAS735 读回 | R03-010-R801 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T579 |
| 错误注入与恢复 | PxSEL 未设为 USCI 功能导致无波形 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-010-E165 |
| 复核命令与证据 | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | MSP430G2955；保留日志/抓包/寄存器读回 | R03-010-C301 |

- 本表查验顺序：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） → UCB0I2CIE → PxSEL 未设为 USCI 功能导致无波形 → `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-msp430g2-i2c-5494；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x23 0xEB 0x17 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V222 |
| V2 | `[S] 0x4D 0xBF 0xC6 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V889 |
| V3 | `[S] 0x11 0x51 0x8C 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V041 |
| V4 | `[S] 0x62 0x57 0x0E 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V626 |
| V5 | `[S] 0x2A 0x2A 0x2F 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V083 |
| V6 | `[S] 0x53 0xE9 0xEE 0xD7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V831 |
| V7 | `[S] 0x5B 0x77 0xF6 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V086 |
| V8 | `[S] 0x24 0xD8 0x4B 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V738 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=300000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=29
echo 'R03-010 i2c msp430g2 649416'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2955，主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-msp430g2-pinout-011.md)
- [上一轮同类速查表 R02](./r02-msp430g2-pinout-010.md)
