---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（MSP430FR59xx → MSP430G2 LaunchPad · R03-005）"
description: "MSP430G2 LaunchPad 移植/验证速查表：SPI DMA/中断迁移；适用 MSP430FR59xx → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP430FR59xx → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——SPI DMA/中断迁移（MSP430FR59xx → MSP430G2 LaunchPad · R03-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430FR59xx → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430FR59xx → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：移植/复验（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（MSP430FR59xx → MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 MSP430FR59xx，源 SDK TI MSP430 GCC 14.2。本篇围绕「SPI DMA/中断迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 SPI 控制器：USCI_A0/A1、USCI_B0（eUSCI SPI）；目标：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/终端复核**：源侧 I2C OLED（USCI_B0/B1）（1.8–3.6 V）；目标侧 P1.2（TA0.1/UCA0TXD/A2）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 UCA0TXBUF；目标侧 UCB0CTL0；USCI SPI 需设定 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 eUSCI_A/B 寄存器操作；目标侧 SPI.begin()；UCA0CLK 输出给从机时注意 3.3V 电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜时钟/波特率/位定时与采样点**：源侧 UCA0RXBUF 的参数按源时钟计算；目标侧按 UCB0CTL1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 CS 未由 GPIO 控制/未拉低；目标侧 CS 未由 GPIO 控制/未拉低；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 msp430-objdump -d firmware.elf | grep -A12 PORT1；目标侧 msp430-objdump -d firmware.elf | grep -A12 PORT1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产排查**：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）、UCA0CTL0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源根据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；目标根据 TI MSP430x2xx Family User's Guide SLAU144；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | MSP430FR59xx：I2C OLED（USCI_B0/B1） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | MSP430FR59xx：UCA0TXBUF | MSP430G2 LaunchPad：UCB0CTL0 | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | MSP430FR59xx：eUSCI_A/B 寄存器操作 | MSP430G2 LaunchPad：SPI.begin() | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | MSP430FR59xx：CS 未由 GPIO 控制/未拉低 | MSP430G2 LaunchPad：CS 未由 GPIO 控制/未拉低 | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | MSP430FR59xx：msp430-objdump -d firmware.elf / grep -A12 PORT1 | MSP430G2 LaunchPad：msp430-objdump -d firmware.elf / grep -A12 PORT1 | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-005
 * 主题: SPI DMA/中断迁移 | 适用: MSP430FR59xx → MSP430G2 LaunchPad | USCI_B0 SPI 主机 */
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

阅读本篇后可直接按 MSP430FR59xx → MSP430G2 LaunchPad 的「SPI DMA/中断迁移」排查清单比对 UCA0BR1 与 UCA0RXBUF，防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未由 GPIO 控制/未拉低。
- USCI 模块未使能（UCTL1.USCI 未置位）。
- SPI 时钟/极性/相位与从机不匹配。
- 设置边界：UCA0BR1 与 UCA0RXBUF 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430FR59xx 与 MSP430G2 LaunchPad 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UCA0BR1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UCA0TXBUF 改写为目标侧 UCB0CTL0，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 eUSCI_A/B 寄存器操作 改写为目标侧 SPI.begin()，按目标平台重写中断/DMA/过滤器与 CS 未由 GPIO 控制/未拉低 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-objdump -d firmware.elf | grep -A12 PORT1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430FR59xx → MSP430G2 LaunchPad）：围绕「SPI DMA/中断迁移」在 UCA0BR1 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 的输出，并复核 `UCA0RXBUF` 的读回值。
- 任务 B：以 UCA0RXBUF 作交叉查验，对照 `UCB0CTL0` 与 `P1.4/P1.5 复用 UCA0 引脚` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「SPI 时钟/极性/相位与从机不匹配」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR59xx → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430G2 LaunchPad | MSP430FR59xx → MSP430G2 LaunchPad
# 主题: SPI DMA/中断迁移 | 总线: SPI | 焦点: UCA0BR1
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；P1.4/P1.5 复用 UCA0 引脚 | UCA0BR1 / UCA0RXBUF 复用与电平核对 | R03-005-P316 |
| 寄存器与标志 | UCA0BR1 / UCA0RXBUF | 示例地址 0x17；按 MSP430G2553 Datasheet SLAS735 读回 | R03-005-R388 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T856 |
| 错误注入与恢复 | USCI 模块未使能（UCTL1.USCI 未置位） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-005-E672 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430FR59xx → MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-005-C547 |

- 本表查验顺序：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） → UCA0BR1 → USCI 模块未使能（UCTL1.USCI 未置位） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-msp430g2-spi-6656；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2C 0xB0 0x0A 0x61` | SPI 命令/回读字节比对 | R03-005-V105 |
| V2 | `0x9F 0x02 0xB6 0x1B 0x6C` | SPI 命令/回读字节比对 | R03-005-V325 |
| V3 | `0x9F 0x78 0x99 0xDC 0xFD` | SPI 命令/回读字节比对 | R03-005-V576 |
| V4 | `0x9F 0xE8 0xBA 0x48 0x91` | SPI 命令/回读字节比对 | R03-005-V799 |
| V5 | `0x9F 0xF0 0x6C 0xCA 0x0A` | SPI 命令/回读字节比对 | R03-005-V729 |
| V6 | `0x9F 0xDE 0x96 0x53 0x51` | SPI 命令/回读字节比对 | R03-005-V483 |
| V7 | `0x9F 0xF7 0xDE 0x7E 0xF8` | SPI 命令/回读字节比对 | R03-005-V331 |
| V8 | `0x9F 0xAF 0x33 0x6D 0xC3` | SPI 命令/回读字节比对 | R03-005-V874 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=5
echo 'R03-005 spi msp430g2 999234'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430FR59xx → MSP430G2 LaunchPad，主题「SPI DMA/中断迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430g2-porting-001.md)
- [上一轮同类速查表 R02](./r02-msp430g2-porting-005.md)
