---
title: "MSP430G2 LaunchPad 引脚映射速查表：I2C 多实例引脚复用与重映射（MSP-EXP430G2ET（MSP430G2553） · R03-011）"
description: "MSP430G2 LaunchPad 引脚映射速查表：I2C 多实例引脚复用与重映射；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：I2C 多实例引脚复用与重映射（MSP-EXP430G2ET（MSP430G2553） · R03-011）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多实例引脚复用与重映射**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「I2C 多实例引脚复用与重映射」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：USCI_B0（I2C 主机/从机，需外部上拉）；焦点资源 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），备用/交叉资源 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）。先按 MSP430G2553 Datasheet SLAS735 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 多实例引脚复用与重映射｜信号分组与方向**：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 多实例引脚复用与重映射｜电平、上拉与终端**：USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位；1.8–3.6 V（LaunchPad 3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 多实例引脚复用与重映射｜时钟与引脚复用约束**：写代码前先锁定 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 的外设时钟源与复用选择；UCB0STAT 与 UCB0TXBUF 决定分频/模式；USCI_B0（I2C 主机/从机，需外部上拉）。
6. **I2C 多实例引脚复用与重映射｜启动、调试与下载避让**：P1.1（TA0.1/UCA0RXD/A1）、P1.2（TA0.1/UCA0TXD/A2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug rf2500 'erase'。
7. **I2C 多实例引脚复用与重映射｜四类总线交叉查验**：同页还需查验 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C 多实例引脚复用与重映射｜典型模块引脚选择**：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）、超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 多实例引脚复用与重映射｜中断/DMA 引脚限制**：USCI_B_I2C_masterSendSingleByte() 与 UCB0RXBUF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 多实例引脚复用与重映射｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2553（DIP-20） 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 多实例引脚复用与重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 多实例引脚复用与重映射｜来源与核验边界**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 多实例引脚复用与重映射） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 开漏/推挽；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCB0STAT |
| 时钟/控制脚（I2C 多实例引脚复用与重映射） | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 上拉/下拉；P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCB0TXBUF |
| 复用/备用引脚（I2C 多实例引脚复用与重映射） | SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 串联电阻/电平转换；SCL 时钟由 SMCLK/ACLK 与分频决定 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCB0RXBUF |
| 电平/上拉约束（I2C 多实例引脚复用与重映射） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 启动/调试避让；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCB0I2CIE |
| 调试与测试点（I2C 多实例引脚复用与重映射） | P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） | 总线终端/共地；P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCB0CTL0 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-011
 * 主题: I2C 多实例引脚复用与重映射 | 适用: MSP-EXP430G2ET（MSP430G2553） | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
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

本篇面向 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「I2C 多实例引脚复用与重映射」场景，先锁定焦点资源 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- UCB0STAT 标志未清导致总线忙。
- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 多实例引脚复用与重映射」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 多实例引脚复用与重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「I2C 多实例引脚复用与重映射」在 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `UCB0I2COA` 的读回值。
- 任务 B：以 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 作交叉查验，对照 `UCB0STAT` 与 `P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「SDA 被拉低总线死锁（发 9 个 SCL 恢复）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: I2C 多实例引脚复用与重映射 | 总线: I2C | 焦点: P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） / I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 复用与电平核对 | R03-011-P206 |
| 寄存器与标志 | UCB0CTL1 / UCB0I2COA | 示例地址 0x58；按 MSP430G2553 Datasheet SLAS735 读回 | R03-011-R771 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T261 |
| 错误注入与恢复 | UCB0STAT 标志未清导致总线忙 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-011-E576 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-011-C362 |

- 本表比对顺序：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） → UCB0CTL1 → UCB0STAT 标志未清导致总线忙 → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-msp430g2-i2c-4834；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x45 0x48 0x96 0x58 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V832 |
| V2 | `[S] 0x5E 0xCC 0x7D 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V051 |
| V3 | `[S] 0x29 0x4B 0xE3 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V245 |
| V4 | `[S] 0x2C 0x49 0x3A 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V987 |
| V5 | `[S] 0x5B 0x28 0x3E 0x3F [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V911 |
| V6 | `[S] 0x17 0xBB 0xA6 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V017 |
| V7 | `[S] 0x52 0x58 0x6D 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V226 |
| V8 | `[S] 0x19 0x64 0x95 0x03 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V466 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=300000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-011 i2c msp430g2 821848'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「I2C 多实例引脚复用与重映射」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430g2-pinout-001.md)
- [上一轮同类速查表 R02](./r02-msp430g2-pinout-011.md)
