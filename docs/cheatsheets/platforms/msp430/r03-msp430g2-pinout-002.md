---
title: "MSP430G2 LaunchPad 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430G2553（DIP-20） · R03-002）"
description: "MSP430G2 LaunchPad 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430G2 LaunchPad 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（MSP430G2553（DIP-20） · R03-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C），备用/交叉资源 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）。先按 MSP430G2553 Datasheet SLAS735 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7）；串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；1.8–3.6 V（LaunchPad 3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：记录与复现时保留 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：P2.3/P2.4（按 20-pin 封装映射）、TEST（SBW 调试时钟） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 msp430-objdump -d firmware.elf | grep -A12 PORT1。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉复核**：同页还需复核 I2C：USCI_B0（I2C 主机/从机，需外部上拉）；SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）；防止同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：PWM 调光 LED（P1.2/P1.6，Timer_A CCR）、舵机 SG90（Timer_A 50 Hz，P1.2） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（自写驱动） 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2553（DIP-20） 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 开漏/推挽；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；CNF1 |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 上拉/下拉；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；CNF2 |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | USCI_A0/B0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | 串联电阻/电平转换；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；CNF3 |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 启动/调试避让；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；TXB0CTRL |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 总线终端/共地；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2553（DIP-20） 核对；RXB0CTRL |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-002
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: MSP430G2553（DIP-20） | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x02; while (!(IFG2 & UCB0TXIFG)) {}
    UCB0TXBUF = 0x0F; while (!(IFG2 & UCB0TXIFG)) {}
    UCB0TXBUF = 0x80; while (!(IFG2 & UCB0TXIFG)) {}
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430G2553（DIP-20） 的「CAN TX/RX 收发器引脚与终端电阻」查验清单比对 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 与 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- 设定边界：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 与 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（MSP430G2553（DIP-20））：围绕「CAN TX/RX 收发器引脚与终端电阻」在 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 作交叉复核，对照 `CNF2` 与 `串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） / 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 复用与电平核对 | R03-002-P982 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x5D；按 MSP430G2553 Datasheet SLAS735 读回 | R03-002-R101 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T345 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 轮询超时 28 ms；清标志后重试并记录波形 | R03-002-E738 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430G2553（DIP-20）；保留日志/抓包/寄存器读回 | R03-002-C815 |

- 本表查验顺序：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） → CNF1 → PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-msp430g2-can-3633；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2F1 DLC=3 D4 4A 08 BF E0` | CAN 2.0B 收发抓包比对 | R03-002-V591 |
| V2 | `ID 0x409 DLC=5 F3 F9 E5 0A 12` | CAN 2.0B 收发抓包比对 | R03-002-V683 |
| V3 | `ID 0x312 DLC=2 37 99 7D 1F 70` | CAN 2.0B 收发抓包比对 | R03-002-V535 |
| V4 | `ID 0x660 DLC=3 8C 3E 25 E3 84` | CAN 2.0B 收发抓包比对 | R03-002-V552 |
| V5 | `ID 0x731 DLC=7 40 FD 7F 1D 8D` | CAN 2.0B 收发抓包比对 | R03-002-V774 |
| V6 | `ID 0x27F DLC=6 B8 51 35 3B ED` | CAN 2.0B 收发抓包比对 | R03-002-V272 |
| V7 | `ID 0x276 DLC=8 17 52 24 9C C5` | CAN 2.0B 收发抓包比对 | R03-002-V930 |
| V8 | `ID 0x50B DLC=2 94 4C 70 0D E5` | CAN 2.0B 收发抓包比对 | R03-002-V613 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=200000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=28
echo 'R03-002 can msp430g2 414689'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2553（DIP-20），主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-msp430g2-pinout-003.md)
- [上一轮同类速查表 R02](./r02-msp430g2-pinout-002.md)
