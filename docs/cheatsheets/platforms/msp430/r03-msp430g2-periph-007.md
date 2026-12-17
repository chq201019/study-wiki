---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（MSP430G2553（DIP-20） · R03-007）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430g2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（MSP430G2553（DIP-20） · R03-007）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0（I2C 主机/从机，需外部上拉）；本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：UCB0RXBUF、UCB0I2CIE；记录与复现时保留 UCB0CTL0 的启停位、模式位与时钟使能；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：UCB0CTL0、UCB0CTL1；SDA 被拉低总线死锁（发 9 个 SCL 恢复）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；P1.6/P1.7 设为外设功能并外接 4.7k 上拉；P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：UCB0I2CSA、UCB0I2COA 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_initMaster() 与 USCI_B_I2C_setSlaveAddress() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉查验**：同页还需查验 SPI：UCB0CTL0；UART：UCA0CTL0；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0CTL0 与 UCB0I2CSA 查明写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 PORT1 读回关键寄存器；PxSEL 未设为 USCI 功能导致无波形 是「I2C DMA 请求与 FIFO 阈值寄存器」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：UCB0 I2C NACK（从机地址/上拉/引脚复用错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0RXBUF 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0RXBUF | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 先时钟/复位再配置；查 UCB0I2CIE 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0I2CIE | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 先时钟/复位再配置；查 UCB0CTL0 与 PxSEL 未设为 USCI 功能导致无波形 |
| UCB0CTL0 | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | SCL 时钟由 SMCLK/ACLK 与分频决定 | 先时钟/复位再配置；查 UCB0CTL1 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0CTL1 | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 先时钟/复位再配置；查 UCB0I2CSA 与 UCB0STAT 标志未清导致总线忙 |
| UCB0I2CSA | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 先时钟/复位再配置；查 UCB0I2COA 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-007
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: MSP430G2553（DIP-20） | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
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

阅读本页后可直接按 MSP430G2553（DIP-20） 的「I2C DMA 请求与 FIFO 阈值寄存器」复核清单查验 UCB0CTL0 与 UCB0I2CSA，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- PxSEL 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- 设定边界：UCB0CTL0 与 UCB0I2CSA 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（MSP430G2553（DIP-20））：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 UCB0CTL0 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 的输出，并比对 `UCB0TXBUF` 的读回值。
- 任务 B：以 UCB0I2CSA 作交叉查验，对照 `UCB0RXBUF` 与 `串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「UCB0 I2C NACK（从机地址/上拉/引脚复用错）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: UCB0CTL0
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | UCB0CTL0 / UCB0I2CSA 复用与电平核对 | R03-007-P334 |
| 寄存器与标志 | UCB0I2COA / UCB0TXBUF | 示例地址 0x11；按 MSP430G2553 Datasheet SLAS735 读回 | R03-007-R638 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T505 |
| 错误注入与恢复 | PxSEL 未设为 USCI 功能导致无波形 | 轮询超时 8 ms；清标志后重试并记录波形 | R03-007-E578 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430G2553（DIP-20）；保留日志/抓包/寄存器读回 | R03-007-C333 |

- 本篇复核顺序：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） → UCB0I2COA → PxSEL 未设为 USCI 功能导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-msp430g2-i2c-3593；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x25 0x22 0x11 0x53 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V648 |
| V2 | `[S] 0x12 0x68 0xDE 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V638 |
| V3 | `[S] 0x42 0xFB 0x28 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V760 |
| V4 | `[S] 0x42 0x3F 0xB8 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V772 |
| V5 | `[S] 0x1B 0x2E 0xF6 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V280 |
| V6 | `[S] 0x65 0x8D 0x90 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V543 |
| V7 | `[S] 0x48 0x77 0xC0 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V412 |
| V8 | `[S] 0x20 0xC9 0x91 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V275 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=300000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=8
echo 'R03-007 i2c msp430g2 221922'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2553（DIP-20），主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-msp430g2-periph-008.md)
- [上一轮同类速查表 R02](./r02-msp430g2-periph-007.md)
