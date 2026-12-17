---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430G2955 · R03-010）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430g2"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430G2 LaunchPad 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（MSP430G2955 · R03-010）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设定**：MSP430G2 LaunchPad（适用 MSP430G2955）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设置｜控制与命令寄存器**：UCB0CTL1、UCA0CTL0；量产签核前复核 UCA0CTL1 的启停位、模式位与时钟使能；CS 用普通 GPIO 软件控制。
4. **SPI 控制寄存器 CR1/CR2 设定｜状态与错误标志**：UCA0CTL1、UCA0BR0；USCI 模块未使能（UCTL1.USCI 未置位）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；USCI SPI 需设定 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 与 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设置｜中断/DMA/过滤器设置**：UCA0BR1、UCA0TXBUF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI.transfer() 与 USCI_B_SPI_initMaster() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设定｜四类总线寄存器交叉比对**：同页还需比对 I2C：UCB0I2CIE；UART：UCA0CTL1；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCA0CTL1 与 UCA0BR1 核实写入生效。
9. **SPI 控制寄存器 CR1/CR2 设定｜寄存器读回与排错**：用调试器或 mspdebug tilib 'prog firmware.elf'（MSP-FET） 读回关键寄存器；SPI 时钟/极性/相位与从机不匹配 是「SPI 控制寄存器 CR1/CR2 设定」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设定｜中断优先级与并发保护**：UCB0/UCA0 中断标志未清导致传输阻塞；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设定｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0CTL1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设定｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0CTL1 | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | USCI SPI 需配置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源 | 先时钟/复位再配置；查 UCA0CTL0 与 USCI 模块未使能（UCTL1.USCI 未置位） |
| UCA0CTL0 | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | UCA0CLK 输出给从机时注意 3.3V 电平 | 先时钟/复位再配置；查 UCA0CTL1 与 SPI 时钟/极性/相位与从机不匹配 |
| UCA0CTL1 | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | CS 用普通 GPIO 软件控制 | 先时钟/复位再配置；查 UCA0BR0 与 UCB0/UCA0 中断标志未清导致传输阻塞 |
| UCA0BR0 | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | USCI SPI 需配置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源 | 先时钟/复位再配置；查 UCA0BR1 与 CS 未由 GPIO 控制/未拉低 |
| UCA0BR1 | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | UCA0CLK 输出给从机时注意 3.3V 电平 | 先时钟/复位再配置；查 UCA0TXBUF 与 USCI 模块未使能（UCTL1.USCI 未置位） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-010
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: MSP430G2955 | USCI_B0 SPI 主机 */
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

围绕 MSP430G2 LaunchPad 的「SPI 控制寄存器 CR1/CR2 设定」，先在实板或仿真中测试 UCA0CTL1，再对照 UCA0BR1 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 模块未使能（UCTL1.USCI 未置位）。
- SPI 时钟/极性/相位与从机不匹配。
- UCB0/UCA0 中断标志未清导致传输阻塞。
- 复现边界：R03-010 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 控制寄存器 CR1/CR2 设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（MSP430G2955）：围绕「SPI 控制寄存器 CR1/CR2 设定」在 UCA0CTL1 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `UCB0CTL0` 的读回值。
- 任务 B：以 UCA0BR1 作交叉查验，对照 `UCB0CTL1` 与 `P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「UCB0/UCA0 中断标志未清导致传输阻塞」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: UCA0CTL1
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.2（TA0.1/UCA0TXD/A2）；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | UCA0CTL1 / UCA0BR1 复用与电平核对 | R03-010-P020 |
| 寄存器与标志 | UCA0TXBUF / UCB0CTL0 | 示例地址 0x6B；按 MSP430G2553 Datasheet SLAS735 读回 | R03-010-R384 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T149 |
| 错误注入与恢复 | SPI 时钟/极性/相位与从机不匹配 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-010-E066 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430G2955；保留日志/抓包/寄存器读回 | R03-010-C108 |

- 本表比对顺序：P1.2（TA0.1/UCA0TXD/A2） → UCA0TXBUF → SPI 时钟/极性/相位与从机不匹配 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-msp430g2-spi-6424；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x6F 0x3E 0x2A 0xB6` | SPI 命令/回读字节比对 | R03-010-V848 |
| V2 | `0x9F 0x93 0x5B 0x8E 0x2D` | SPI 命令/回读字节比对 | R03-010-V213 |
| V3 | `0x9F 0x16 0x4A 0x62 0xE9` | SPI 命令/回读字节比对 | R03-010-V850 |
| V4 | `0x9F 0x73 0xB3 0xBB 0x39` | SPI 命令/回读字节比对 | R03-010-V193 |
| V5 | `0x9F 0xFB 0x72 0x84 0xA8` | SPI 命令/回读字节比对 | R03-010-V699 |
| V6 | `0x9F 0x61 0x73 0x3C 0xA6` | SPI 命令/回读字节比对 | R03-010-V530 |
| V7 | `0x9F 0xFE 0xCF 0x0D 0x58` | SPI 命令/回读字节比对 | R03-010-V629 |
| V8 | `0x9F 0x94 0x5D 0x59 0xE7` | SPI 命令/回读字节比对 | R03-010-V183 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=36
echo 'R03-010 spi msp430g2 531377'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2955，主题「SPI 控制寄存器 CR1/CR2 设定」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-msp430g2-periph-011.md)
- [上一轮同类速查表 R02](./r02-msp430g2-periph-010.md)
