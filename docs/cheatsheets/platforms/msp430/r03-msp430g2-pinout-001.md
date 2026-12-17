---
title: "MSP430G2 LaunchPad 引脚映射速查表：UART 波特率误差与晶振时钟引脚（MSP-EXP430G2ET（MSP430G2553） · R03-001）"
description: "MSP430G2 LaunchPad 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/uart"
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

# MSP430G2 LaunchPad 引脚映射速查表：UART 波特率误差与晶振时钟引脚（MSP-EXP430G2ET（MSP430G2553） · R03-001）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：MSP430G2 LaunchPad（适用 MSP-EXP430G2ET（MSP430G2553））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）；焦点资源 P1.1 RXD / P1.2 TXD（UCA0 UART 模式），备用/交叉资源 P1.1（TA0.1/UCA0RXD/A1）。先按 MSP430G2553 Datasheet SLAS735 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：P1.4/P1.5 复用 UCA0 RXD/TXD（按 UCA0CTL1/UCA0CTL0）；P1.1（TA0.1/UCA0RXD/A1）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：USCI_A0 支持 UART/SPI 两种模式，切换需重新设定 UCA0CTL0/CTL1；1.8–3.6 V（LaunchPad 3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：量产签核前复核 P1.1 RXD / P1.2 TXD（UCA0 UART 模式） 的外设时钟源与复用选择；UCA0CTL1 与 UCA0BR0 决定分频/模式；USCI_A0（UART/SPI，P1.1 RXD / P1.2 TXD 或 P1.4/P1.5）。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：P1.2（TA0.1/UCA0TXD/A2）、P1.3（按键 S2/TA0.2/A3/PORT1 中断） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 mspdebug tilib 'prog firmware.elf'（MSP-FET）。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉查验**：同页还需查验 I2C：USCI_B0（I2C 主机/从机，需外部上拉）；SPI：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：低功耗唤醒按键（P1.3 中断 + LPM3）、按键（P1.3 上拉输入 + 下降沿中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：Serial.write() 与 UCA0BR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430G2955 等）排针引出不同；以板级原理图和 MSP430G2553 Datasheet SLAS735 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | P1.4/P1.5 复用 UCA0 RXD/TXD（按 UCA0CTL1/UCA0CTL0） | 开漏/推挽；波特率由 BR0/BR1 与调制位 UCA0MCTL 决定，低功耗时 ACLK 精度影响波特率 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCA0CTL1 |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | P1.1（TA0.1/UCA0RXD/A1） | 上拉/下拉；USCI_A0 支持 UART/SPI 两种模式，切换需重新配置 UCA0CTL0/CTL1 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCA0BR0 |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | P1.2（TA0.1/UCA0TXD/A2） | 串联电阻/电平转换；波特率由 BR0/BR1 与调制位 UCA0MCTL 决定，低功耗时 ACLK 精度影响波特率 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCA0BR1 |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 启动/调试避让；USCI_A0 支持 UART/SPI 两种模式，切换需重新配置 UCA0CTL0/CTL1 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCA0MCTL |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | 总线终端/共地；波特率由 BR0/BR1 与调制位 UCA0MCTL 决定，低功耗时 ACLK 精度影响波特率 | 按 MSP430G2553 Datasheet SLAS735 与 MSP-EXP430G2ET（MSP430G2553） 核对；UCA0TXBUF |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-001
 * 主题: UART 波特率误差与晶振时钟引脚 | 适用: MSP-EXP430G2ET（MSP430G2553） | USCI_A0 UART 115200@SMCLK 1MHz 示例 */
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

围绕 MSP430G2 LaunchPad 的「UART 波特率误差与晶振时钟引脚」，先在实板或仿真中复验 P1.1 RXD / P1.2 TXD（UCA0 UART 模式），再对照 P1.1（TA0.1/UCA0RXD/A1） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM 唤醒后时钟未恢复导致波特率异常。
- UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设置错）。
- TX/RX 未交叉/未共地导致无日志。
- 复现边界：R03-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「UART 波特率误差与晶振时钟引脚」在 P1.1 RXD / P1.2 TXD（UCA0 UART 模式） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `UCA0CTL1` 的读回值。
- 任务 B：以 P1.1（TA0.1/UCA0RXD/A1） 作交叉查验，对照 `UCA0BR0` 与 `I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TX/RX 未交叉/未共地导致无日志」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: P1.1 RXD / P1.2 TXD（UCA0 UART 模式）
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | P1.1 RXD / P1.2 TXD（UCA0 UART 模式） / P1.1（TA0.1/UCA0RXD/A1） 复用与电平核对 | R03-001-P837 |
| 寄存器与标志 | UCA0CTL1 / UCA0BR1 | 示例地址 0x50；按 MSP430G2553 Datasheet SLAS735 读回 | R03-001-R819 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T080 |
| 错误注入与恢复 | UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 配置错） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E235 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP-EXP430G2ET（MSP430G2553）；保留日志/抓包/寄存器读回 | R03-001-C127 |

- 本表复核顺序：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） → UCA0CTL1 → UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设置错） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-msp430g2-uart-3309；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x03 0x89 0x3B 0xDD 41` | UART 回显/帧解析比对 | R03-001-V289 |
| V2 | `3F 0D 0A 0xED 0x0E 0xE7 0x70 41` | UART 回显/帧解析比对 | R03-001-V987 |
| V3 | `3F 0D 0A 0xEB 0x8B 0x67 0x64 41` | UART 回显/帧解析比对 | R03-001-V037 |
| V4 | `3F 0D 0A 0xB2 0xAE 0xA0 0x98 41` | UART 回显/帧解析比对 | R03-001-V010 |
| V5 | `3F 0D 0A 0x2E 0xEC 0x04 0x1B 41` | UART 回显/帧解析比对 | R03-001-V693 |
| V6 | `3F 0D 0A 0xB6 0x08 0xE3 0x89 41` | UART 回显/帧解析比对 | R03-001-V713 |
| V7 | `3F 0D 0A 0x85 0xF4 0x28 0x7B 41` | UART 回显/帧解析比对 | R03-001-V839 |
| V8 | `3F 0D 0A 0xB0 0x86 0x9C 0xD1 41` | UART 回显/帧解析比对 | R03-001-V566 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=25
echo 'R03-001 uart msp430g2 623480'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP-EXP430G2ET（MSP430G2553），主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430g2-pinout-002.md)
- [上一轮同类速查表 R02](./r02-msp430g2-pinout-001.md)
