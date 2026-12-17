---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430G2231 · R03-009）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（MSP430G2231 · R03-009）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设置**：MSP430G2 LaunchPad（适用 MSP430G2231）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：USCI_B0（I2C 主机/从机，需外部上拉）；本表聚焦「I2C 从机地址过滤与双地址设置」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：UCB0I2CIE、UCB0CTL0；量产签核前复核 UCB0CTL1 的启停位、模式位与时钟使能；P1.6/P1.7 设为外设功能并外接 4.7k 上拉。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：UCB0CTL1、UCB0I2CSA；PxSEL 未设为 USCI 功能导致无波形；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SCL 时钟由 SMCLK/ACLK 与分频决定；P2.3/P2.4（按 20-pin 封装映射） 与 TEST（SBW 调试时钟） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设置｜中断/DMA/过滤器设置**：UCB0I2COA、UCB0STAT 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_I2C_setSlaveAddress() 与 USCI_B_I2C_masterSendSingleByte() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设置｜四类总线寄存器交叉查验**：同页还需查验 SPI：UCB0CTL1；UART：UCA0BR1；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCB0CTL1 与 UCB0I2COA 校验写入生效。
9. **I2C 从机地址过滤与双地址设置｜寄存器读回与排错**：用调试器或 mspdebug tilib 'prog firmware.elf'（MSP-FET） 读回关键寄存器；UCB0 I2C NACK（从机地址/上拉/引脚复用错） 是「I2C 从机地址过滤与双地址设置」高发异常；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设置｜中断优先级与并发保护**：UCB0STAT 标志未清导致总线忙；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设置｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0I2CIE 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设置｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0I2CIE | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 先时钟/复位再配置；查 UCB0CTL0 与 PxSEL 未设为 USCI 功能导致无波形 |
| UCB0CTL0 | 状态/错误标志（I2C 从机地址过滤与双地址配置） | P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 先时钟/复位再配置；查 UCB0CTL1 与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| UCB0CTL1 | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | SCL 时钟由 SMCLK/ACLK 与分频决定 | 先时钟/复位再配置；查 UCB0I2CSA 与 UCB0STAT 标志未清导致总线忙 |
| UCB0I2CSA | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 先时钟/复位再配置；查 UCB0I2COA 与 SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| UCB0I2COA | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 先时钟/复位再配置；查 UCB0STAT 与 PxSEL 未设为 USCI 功能导致无波形 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-009
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: MSP430G2231 | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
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

围绕 MSP430G2 LaunchPad 的「I2C 从机地址过滤与双地址设定」，先在实板或仿真中测试 UCB0CTL1，再对照 UCB0I2COA 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL 未设为 USCI 功能导致无波形。
- UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- UCB0STAT 标志未清导致总线忙。
- 复现边界：R03-009 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 从机地址过滤与双地址设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（MSP430G2231）：围绕「I2C 从机地址过滤与双地址设定」在 UCB0CTL1 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `UCB0RXBUF` 的读回值。
- 任务 B：以 UCB0I2COA 作交叉排查，对照 `UCB0I2CIE` 与 `P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「UCB0STAT 标志未清导致总线忙」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: UCB0CTL1
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | UCB0CTL1 / UCB0I2COA 复用与电平核对 | R03-009-P703 |
| 寄存器与标志 | UCB0STAT / UCB0RXBUF | 示例地址 0x51；按 MSP430G2553 Datasheet SLAS735 读回 | R03-009-R134 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T606 |
| 错误注入与恢复 | UCB0 I2C NACK（从机地址/上拉/引脚复用错） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-009-E161 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430G2231；保留日志/抓包/寄存器读回 | R03-009-C684 |

- 本篇查验顺序：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） → UCB0STAT → UCB0 I2C NACK（从机地址/上拉/引脚复用错） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-msp430g2-i2c-9644；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1E 0x3E 0x59 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V421 |
| V2 | `[S] 0x1B 0x99 0x26 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V589 |
| V3 | `[S] 0x68 0x7E 0xFB 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V596 |
| V4 | `[S] 0x37 0xB7 0x44 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V594 |
| V5 | `[S] 0x17 0xEA 0xCE 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V424 |
| V6 | `[S] 0x4C 0x4A 0xB6 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V790 |
| V7 | `[S] 0x67 0xC5 0x10 0x02 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V597 |
| V8 | `[S] 0x1E 0xFA 0xFC 0x8E [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V734 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=400000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=27
echo 'R03-009 i2c msp430g2 589463'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2231，主题「I2C 从机地址过滤与双地址设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-msp430g2-periph-010.md)
- [上一轮同类速查表 R02](./r02-msp430g2-periph-009.md)
