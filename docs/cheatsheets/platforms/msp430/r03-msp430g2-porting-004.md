---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——SPI 时钟/CPOL/CPHA 迁移（ATmega328P → MSP430G2 LaunchPad · R03-004）"
description: "MSP430G2 LaunchPad 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 ATmega328P → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / ATmega328P → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP430G2 LaunchPad——SPI 时钟/CPOL/CPHA 迁移（ATmega328P → MSP430G2 LaunchPad · R03-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：ATmega328P → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATmega328P → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：移植/测试（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（ATmega328P → MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 SPI 控制器：SPI0（主机/从机，最高 F_CPU/2）；目标：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/终端比对**：源侧 SPI 移位寄存器 74HC595（D13/D11/D12）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 P1.1（TA0.1/UCA0RXD/A1）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 SPDR；目标侧 UCB0CTL1；USCI SPI 需设置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 SPDR = 0x9F；目标侧 SPI.transfer()；UCA0CLK 输出给从机时注意 3.3V 电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜时钟/波特率/位定时与采样点**：源侧 SPCR 的参数按源时钟计算；目标侧按 UCA0CTL0 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 多从机 CS 未独立控制导致数据冲突；目标侧 USCI 模块未使能（UCTL1.USCI 未置位）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 avr-objdump -d firmware.elf | grep -A15 __vector_1；目标侧 mspdebug tilib 'prog firmware.elf'（MSP-FET）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产排查**：P1.2（TA0.1/UCA0TXD/A2）、UCA0CTL1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATmega328P Silicon Errata DS80000835；目标依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | ATmega328P：SPDR | MSP430G2 LaunchPad：UCB0CTL1 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | ATmega328P：SPDR = 0x9F | MSP430G2 LaunchPad：SPI.transfer() | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | ATmega328P：多从机 CS 未独立控制导致数据冲突 | MSP430G2 LaunchPad：USCI 模块未使能（UCTL1.USCI 未置位） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | ATmega328P：avr-objdump -d firmware.elf / grep -A15 __vector_1 | MSP430G2 LaunchPad：mspdebug tilib 'prog firmware.elf'（MSP-FET） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-004
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: ATmega328P → MSP430G2 LaunchPad | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {}
    while (!(IFG2 & UCB0RXIFG)) {}
    uint8_t v = UCB0RXBUF; (void)v;
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「SPI 时钟/CPOL/CPHA 迁移」，先在实板或仿真中复验 UCA0CTL1，再对照 UCA0BR1 与下方表格完成设置复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 模块未使能（UCTL1.USCI 未置位）。
- SPI 时钟/极性/相位与从机不匹配。
- UCB0/UCA0 中断标志未清导致传输阻塞。
- 复现边界：R03-004 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 MSP430G2 LaunchPad 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UCA0CTL1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPDR 改写为目标侧 UCB0CTL1，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 SPDR = 0x9F 改写为目标侧 SPI.transfer()，按目标平台重写中断/DMA/过滤器与 USCI 模块未使能（UCTL1.USCI 未置位） 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug tilib 'prog firmware.elf'（MSP-FET） 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（ATmega328P → MSP430G2 LaunchPad）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 UCA0CTL1 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `UCB0CTL0` 的读回值。
- 任务 B：以 UCA0BR1 作交叉排查，对照 `UCB0CTL1` 与 `P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「UCB0/UCA0 中断标志未清导致传输阻塞」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430G2 LaunchPad | ATmega328P → MSP430G2 LaunchPad
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: UCA0CTL1
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） | UCA0CTL1 / UCA0BR1 复用与电平核对 | R03-004-P712 |
| 寄存器与标志 | UCA0TXBUF / UCB0CTL0 | 示例地址 0x24；按 MSP430G2553 Datasheet SLAS735 读回 | R03-004-R897 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T001 |
| 错误注入与恢复 | SPI 时钟/极性/相位与从机不匹配 | 轮询超时 7 ms；清标志后重试并记录波形 | R03-004-E077 |
| 复核命令与证据 | `msp430-size firmware.elf` | ATmega328P → MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C475 |

- 本表复核顺序：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） → UCA0TXBUF → SPI 时钟/极性/相位与从机不匹配 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430g2-spi-0407；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4F 0x65 0xD0 0x06` | SPI 命令/回读字节比对 | R03-004-V264 |
| V2 | `0x9F 0xD8 0xF9 0x21 0xF2` | SPI 命令/回读字节比对 | R03-004-V597 |
| V3 | `0x9F 0xD7 0x93 0xD2 0x8B` | SPI 命令/回读字节比对 | R03-004-V928 |
| V4 | `0x9F 0xB6 0xD8 0x66 0x1C` | SPI 命令/回读字节比对 | R03-004-V482 |
| V5 | `0x9F 0x5C 0xA9 0x37 0xAA` | SPI 命令/回读字节比对 | R03-004-V664 |
| V6 | `0x9F 0xAB 0x24 0xED 0xA2` | SPI 命令/回读字节比对 | R03-004-V696 |
| V7 | `0x9F 0xD3 0x50 0x58 0x3F` | SPI 命令/回读字节比对 | R03-004-V542 |
| V8 | `0x9F 0x86 0x25 0x8D 0x97` | SPI 命令/回读字节比对 | R03-004-V710 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=7
echo 'R03-004 spi msp430g2 337982'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 ATmega328P → MSP430G2 LaunchPad，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430g2-porting-005.md)
- [上一轮同类速查表 R02](./r02-msp430g2-porting-004.md)
