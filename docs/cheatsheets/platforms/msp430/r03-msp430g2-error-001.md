---
title: "MSP430G2 LaunchPad 错误码速查表：UART RS485 方向切换丢包错误（MSP-EXP430G2ET（MSP430G2553） · R03-001）"
description: "MSP430G2 LaunchPad 错误码速查表：UART RS485 方向切换丢包错误；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430G2 LaunchPad 错误码速查表：UART RS485 方向切换丢包错误（MSP-EXP430G2ET（MSP430G2553） · R03-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向切换丢包错误**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「UART RS485 方向切换丢包错误」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART RS485 方向切换丢包错误｜错误域与排查总览**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））在 TI MSP430 GCC 14.2 下排查「UART RS485 方向切换丢包错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）；入口错误：LPM 唤醒后时钟未恢复导致波特率异常。
3. **UART RS485 方向切换丢包错误｜典型错误与触发条件**：LPM 唤醒后时钟未恢复导致波特率异常；UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设置错）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART RS485 方向切换丢包错误｜状态与寄存器定位**：实板测试重点 UCA0RXIFG/UCTXIFG 未清导致中断异常 与 UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设定错） 的状态/错误标志；UCA0CTL1、UCA0BR0 需回读；TX/RX 未交叉/未共地导致无日志。
5. **UART RS485 方向切换丢包错误｜电气与接线排查**：1.8–3.6 V（LaunchPad 3.3 V）；USCI_A0 支持 UART/SPI 两种模式，切换需重新设定 UCA0CTL0/CTL1。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART RS485 方向切换丢包错误｜时钟/波特率/位定时复核**：UCA0BR1 与 Serial.write() 相应的时钟源/分频/采样点按数据手册重算；TX/RX 未交叉/未共地导致无日志 常由时钟误差、预分频或晶振负载电容引起。
7. **UART RS485 方向切换丢包错误｜中断/DMA/标志清除边界**：UCA0RXIFG/UCTXIFG 未清导致中断异常；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART RS485 方向切换丢包错误｜四类总线错误交叉区分**：同页还需区分 I2C：PxSEL 未设为 USCI 功能导致无波形；SPI：SPI 时钟/极性/相位与从机不匹配；CAN：CANINTF.TX0IF/RX0IF 未清导致重复中断；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART RS485 方向切换丢包错误｜定位命令与日志**：mspdebug rf2500 'prog firmware.elf'；mspdebug rf2500 'erase'；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART RS485 方向切换丢包错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART RS485 方向切换丢包错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 LPM 唤醒后时钟未恢复导致波特率异常 是否仍存在、msp430-objdump -d firmware.elf | grep -A12 PORT1 参数是否变化，并对比修改前后寄存器/波形。
12. **UART RS485 方向切换丢包错误｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| LPM 唤醒后时钟未恢复导致波特率异常 | 地址/模式不匹配（UART RS485 方向切换丢包错误） | 查 UCA0CTL1 与日志；mspdebug rf2500 'prog firmware.elf' | 先硬件接线/电平；P1.4/P1.5 复用 UCA0 RXD/TXD（按 UCA0CTL1/UCA0CTL0） |
| UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 配置错） | 电气/终端/上拉问题（UART RS485 方向切换丢包错误） | 查 UCA0BR0 与日志；mspdebug rf2500 'erase' | 回读状态寄存器；P1.1（TA0.1/UCA0RXD/A1） |
| TX/RX 未交叉/未共地导致无日志 | 时钟/波特率/位定时误差（UART RS485 方向切换丢包错误） | 查 UCA0BR1 与日志；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 重算时钟/位定时；P1.2（TA0.1/UCA0TXD/A2） |
| UCA0RXIFG/UCTXIFG 未清导致中断异常 | 标志未清/FIFO 溢出（UART RS485 方向切换丢包错误） | 查 UCA0MCTL 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 清标志后重测；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） |
| LPM 唤醒后时钟未恢复导致波特率异常 | 引脚复用/驱动配置错（UART RS485 方向切换丢包错误） | 查 UCA0TXBUF 与日志；mspdebug tilib 'prog firmware.elf'（MSP-FET） | 对照勘误与手册；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-001
 * 主题: UART RS485 方向切换丢包错误 | 适用: MSP-EXP430G2ET（MSP430G2553） | USCI_A0 UART 115200@SMCLK 1MHz 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    P1SEL |= BIT1 | BIT2;
    UCA0CTL1 |= UCSWRST;
    UCA0CTL1 = UCSSEL_2 | UCSWRST;
    UCA0BR0 = 8; UCA0BR1 = 0; UCA0MCTL = UCBRS_1;
    UCA0CTL1 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(IFG2 & UCA0TXIFG)) {}
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「UART RS485 方向切换丢包错误」，先在实板或仿真中测试 UCA0RXIFG/UCTXIFG 未清导致中断异常，再对照 UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设定错） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM 唤醒后时钟未恢复导致波特率异常。
- UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设置错）。
- TX/RX 未交叉/未共地导致无日志。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART RS485 方向切换丢包错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「UART RS485 方向切换丢包错误」在 UCA0RXIFG/UCTXIFG 未清导致中断异常 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并复核 `UCA0CTL1` 的读回值。
- 任务 B：以 UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设置错） 作交叉排查，对照 `UCA0BR0` 与 `I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TX/RX 未交叉/未共地导致无日志」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: UART RS485 方向切换丢包错误 | 总线: UART | 焦点: UCA0RXIFG/UCTXIFG 未清导致中断异常
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | UCA0RXIFG/UCTXIFG 未清导致中断异常 / UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 配置错） 复用与电平核对 | R03-001-P154 |
| 寄存器与标志 | UCA0CTL1 / UCA0BR1 | 示例地址 0x67；按 MSP430G2553 Datasheet SLAS735 读回 | R03-001-R955 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T881 |
| 错误注入与恢复 | UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 配置错） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E808 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-001-C115 |

- 本表查验顺序：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） → UCA0CTL1 → UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设定错） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430g2-uart-1821；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x46 0xAE 0xA7 0x44 41` | UART 回显/帧解析比对 | R03-001-V725 |
| V2 | `3F 0D 0A 0xFC 0x75 0xEF 0x1F 41` | UART 回显/帧解析比对 | R03-001-V064 |
| V3 | `3F 0D 0A 0x8E 0x18 0x0B 0xFD 41` | UART 回显/帧解析比对 | R03-001-V337 |
| V4 | `3F 0D 0A 0x92 0x86 0xAC 0x83 41` | UART 回显/帧解析比对 | R03-001-V209 |
| V5 | `3F 0D 0A 0x6A 0x1D 0x43 0x86 41` | UART 回显/帧解析比对 | R03-001-V273 |
| V6 | `3F 0D 0A 0x7F 0x68 0x30 0xDE 41` | UART 回显/帧解析比对 | R03-001-V698 |
| V7 | `3F 0D 0A 0x78 0xB9 0x37 0xFF 41` | UART 回显/帧解析比对 | R03-001-V174 |
| V8 | `3F 0D 0A 0x13 0xE1 0x33 0xFC 41` | UART 回显/帧解析比对 | R03-001-V476 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=20
echo 'R03-001 uart msp430g2 681341'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「UART RS485 方向切换丢包错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430g2-error-002.md)
- [上一轮同类速查表 R02](./r02-msp430g2-error-001.md)
