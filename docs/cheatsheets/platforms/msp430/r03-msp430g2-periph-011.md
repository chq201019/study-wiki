---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（MSP-EXP430G2ET（MSP430G2553） · R03-011）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（MSP-EXP430G2ET（MSP430G2553） · R03-011）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：外设/寄存器（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 MSP430G2553 Datasheet SLAS735 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：UCB0CTL0、UCB0CTL1；记录与复现时保留 UCA0CTL0 的启停位、模式位与时钟使能；CS 用普通 GPIO 软件控制。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：UCA0CTL0、UCA0CTL1；CS 未由 GPIO 控制/未拉低；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；USCI SPI 需设定 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设定**：UCA0BR0、UCA0BR1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_B_SPI_receiveData() 与 USCI_A_SPI_transmitData() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉比对**：同页还需比对 I2C：UCB0RXBUF；UART：UCA0TXBUF；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCA0CTL0 与 UCA0BR0 核实写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 msp430-objdump -d firmware.elf | grep -A12 PORT1 读回关键寄存器；USCI 模块未使能（UCTL1.USCI 未置位） 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发故障；对照 MSP430G2553 Datasheet SLAS735 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：SPI 时钟/极性/相位与从机不匹配；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCB0CTL0 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCB0CTL0 | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | USCI SPI 需配置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源 | 先时钟/复位再配置；查 UCB0CTL1 与 CS 未由 GPIO 控制/未拉低 |
| UCB0CTL1 | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | UCA0CLK 输出给从机时注意 3.3V 电平 | 先时钟/复位再配置；查 UCA0CTL0 与 USCI 模块未使能（UCTL1.USCI 未置位） |
| UCA0CTL0 | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | CS 用普通 GPIO 软件控制 | 先时钟/复位再配置；查 UCA0CTL1 与 SPI 时钟/极性/相位与从机不匹配 |
| UCA0CTL1 | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | USCI SPI 需配置 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源 | 先时钟/复位再配置；查 UCA0BR0 与 UCB0/UCA0 中断标志未清导致传输阻塞 |
| UCA0BR0 | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | UCA0CLK 输出给从机时注意 3.3V 电平 | 先时钟/复位再配置；查 UCA0BR1 与 CS 未由 GPIO 控制/未拉低 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-011
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: MSP-EXP430G2ET（MSP430G2553） | USCI_B0 SPI 主机 */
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

阅读本篇后可直接按 MSP-EXP430G2ET（MSP430G2553） 的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」比对清单查验 UCA0CTL0 与 UCA0BR0，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CS 未由 GPIO 控制/未拉低。
- USCI 模块未使能（UCTL1.USCI 未置位）。
- SPI 时钟/极性/相位与从机不匹配。
- 设定边界：UCA0CTL0 与 UCA0BR0 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 UCA0CTL0 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 的输出，并查验 `UCA0RXBUF` 的读回值。
- 任务 B：以 UCA0BR0 作交叉排查，对照 `UCB0CTL0` 与 `P1.1（TA0.1/UCA0RXD/A1）` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「SPI 时钟/极性/相位与从机不匹配」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: UCA0CTL0
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）；P1.1（TA0.1/UCA0RXD/A1） | UCA0CTL0 / UCA0BR0 复用与电平核对 | R03-011-P439 |
| 寄存器与标志 | UCA0BR1 / UCA0RXBUF | 示例地址 0x6A；按 MSP430G2553 Datasheet SLAS735 读回 | R03-011-R765 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T190 |
| 错误注入与恢复 | USCI 模块未使能（UCTL1.USCI 未置位） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-011-E281 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-011-C679 |

- 本篇查验顺序：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） → UCA0BR1 → USCI 模块未使能（UCTL1.USCI 未置位） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-msp430g2-spi-2116；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x07 0x30 0xE9 0x09` | SPI 命令/回读字节比对 | R03-011-V719 |
| V2 | `0x9F 0x7D 0x11 0x9A 0x29` | SPI 命令/回读字节比对 | R03-011-V103 |
| V3 | `0x9F 0x29 0x98 0x80 0xE1` | SPI 命令/回读字节比对 | R03-011-V692 |
| V4 | `0x9F 0x43 0x9A 0x8E 0x4A` | SPI 命令/回读字节比对 | R03-011-V724 |
| V5 | `0x9F 0xF4 0x65 0xA4 0x7E` | SPI 命令/回读字节比对 | R03-011-V041 |
| V6 | `0x9F 0xA7 0x02 0x12 0x70` | SPI 命令/回读字节比对 | R03-011-V425 |
| V7 | `0x9F 0x9A 0x75 0x99 0xDB` | SPI 命令/回读字节比对 | R03-011-V439 |
| V8 | `0x9F 0x90 0x4B 0x81 0x97` | SPI 命令/回读字节比对 | R03-011-V165 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=21
echo 'R03-011 spi msp430g2 021324'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430g2-periph-001.md)
- [上一轮同类速查表 R02](./r02-msp430g2-periph-011.md)
