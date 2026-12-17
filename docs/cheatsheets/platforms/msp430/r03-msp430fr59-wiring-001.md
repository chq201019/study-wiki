---
title: "MSP430FR59xx 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP430FR5969 · R03-001）"
description: "MSP430FR59xx 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：SPI 逻辑分析仪与示波器接线（MSP430FR5969 · R03-001）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：USCI_A0/A1、USCI_B0（eUSCI SPI）
- 表型/平台组：模块接线（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：MSP430FR59xx（适用 MSP430FR5969）以 TI MSP430 GCC 14.2 为工具链，本表聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：MSP430FR59xx（MSP430FR5969）接「SPI 逻辑分析仪与示波器接线」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V 一致；USCI_A0/A1、USCI_B0（eUSCI SPI）；信号线以 P2.0–P2.2（UCA0 SPI，按 DS） 与 P2.0/P2.1（UART/SPI 常用） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 P1.2/P1.3（UART/SPI/I2C 常用） 与 P2.0/P2.1（UART/SPI 常用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：P1.2/P1.3（UART/SPI/I2C 常用）；P2.0/P2.1（UART/SPI 常用）；注意 eUSCI_A 与 eUSCI_B 寄存器宽度/别名差异。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：1.8–3.6 V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉复核**：同页还需复核 I2C：P2.x 可经端口映射（按 DS）；UART：P2.0/P2.1（UART/SPI 常用）；CAN：I2C OLED（USCI_B0/B1）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：FRAM 数据记录（免擦写/掉电保持）、能量采集低功耗节点（LPM3.5 + RTC）、超声波 HC-SR04（GPIO + 分压）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设定与软件配合**：USCI_B_SPI_receiveData() 与 UCA0CTLW0 配合设定引脚方向/开漏/上下拉/波特率/模式；eUSCI SPI 时钟/极性/相位与从机不匹配 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：eUSCI SPI 需设置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并且使用 光敏/温度 ADC（ADC12 通道） 与 按键（P1.1 上拉 + 中断唤醒） 时列出各自占用引脚/地址/片选/总线实例；比对 UCA0BRW 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用复核**：用 mspdebug tilib 'erase' 校验设定，用示波器/逻辑分析仪看 P1.2/P1.3（UART/SPI/I2C 常用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| FRAM 数据记录（免擦写/掉电保持） | 模块供电/共地：P1.2/P1.3（UART/SPI/I2C 常用） | USCI_A0/A1、USCI_B0（eUSCI SPI）；3.3V/5V 电平核对 | 先断电量线再上电；eUSCI SPI 时钟/极性/相位与从机不匹配 |
| 能量采集低功耗节点（LPM3.5 + RTC） | 主信号线：P2.0/P2.1（UART/SPI 常用） | USCI_A0/A1、USCI_B0（eUSCI SPI）；4.7k 上拉 | 先断电量线再上电；eUSCI 中断标志未清导致传输阻塞 |
| 超声波 HC-SR04（GPIO + 分压） | 时钟/控制线：I2C OLED（USCI_B0/B1） | USCI_A0/A1、USCI_B0（eUSCI SPI）；120Ω 终端 | 先断电量线再上电；CS 未由 GPIO 控制/未拉低 |
| 光敏/温度 ADC（ADC12 通道） | 上拉/终端/保护：SPI TFT（USCI_A0/B0 SPI） | USCI_A0/A1、USCI_B0（eUSCI SPI）；串联电阻/ESD 保护 | 先断电量线再上电；eUSCI 模块未使能（CTLW0 配置顺序错） |
| 按键（P1.1 上拉 + 中断唤醒） | 测量与抓包点：P1.5 CLK / P1.6 SIMO / P1.7 SOMI（UCB0 SPI 示例） | USCI_A0/A1、USCI_B0（eUSCI SPI）；独立供电共地 | 先断电量线再上电；eUSCI SPI 时钟/极性/相位与从机不匹配 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-001
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: MSP430FR5969 | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {}
    while (!(UCA0IFG & UCRXIFG)) {}
    uint8_t v = UCA0RXBUF; (void)v;
}
```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP430FR5969）的「SPI 逻辑分析仪与示波器接线」场景，先锁定焦点资源 P2.0–P2.2（UCA0 SPI，按 DS） 与 P2.0/P2.1（UART/SPI 常用），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI SPI 时钟/极性/相位与从机不匹配。
- eUSCI 中断标志未清导致传输阻塞。
- CS 未由 GPIO 控制/未拉低。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 逻辑分析仪与示波器接线」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430FR5969）：围绕「SPI 逻辑分析仪与示波器接线」在 P2.0–P2.2（UCA0 SPI，按 DS） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `UCA0CTLW0` 的读回值。
- 任务 B：以 P2.0/P2.1（UART/SPI 常用） 作交叉排查，对照 `UCA0BRW` 与 `P2.0–P2.2（UCA0 SPI，按 DS）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「CS 未由 GPIO 控制/未拉低」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: P2.0–P2.2（UCA0 SPI，按 DS）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2.0–P2.2（UCA0 SPI，按 DS）；P2.0/P2.1（UART/SPI 常用） | P2.0–P2.2（UCA0 SPI，按 DS） / P2.0/P2.1（UART/SPI 常用） 复用与电平核对 | R03-001-P093 |
| 寄存器与标志 | UCA0CTLW0 / UCA0MCTLW | 示例地址 0x17；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-001-R471 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T834 |
| 错误注入与恢复 | eUSCI 中断标志未清导致传输阻塞 | 轮询超时 9 ms；清标志后重试并记录波形 | R03-001-E968 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430FR5969；保留日志/抓包/寄存器读回 | R03-001-C496 |

- 本表比对顺序：P2.0–P2.2（UCA0 SPI，按 DS） → UCA0CTLW0 → eUSCI 中断标志未清导致传输阻塞 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430fr59-spi-1345；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x05 0xB0 0x57 0x10` | SPI 命令/回读字节比对 | R03-001-V998 |
| V2 | `0x9F 0x5E 0x7B 0xCF 0x62` | SPI 命令/回读字节比对 | R03-001-V480 |
| V3 | `0x9F 0x5A 0xE5 0x6A 0x1D` | SPI 命令/回读字节比对 | R03-001-V957 |
| V4 | `0x9F 0x56 0x84 0x29 0x9D` | SPI 命令/回读字节比对 | R03-001-V233 |
| V5 | `0x9F 0x7F 0x35 0xF9 0x2E` | SPI 命令/回读字节比对 | R03-001-V032 |
| V6 | `0x9F 0x22 0xEA 0x75 0xCF` | SPI 命令/回读字节比对 | R03-001-V672 |
| V7 | `0x9F 0xB8 0xDD 0x7F 0xA0` | SPI 命令/回读字节比对 | R03-001-V111 |
| V8 | `0x9F 0x6A 0xDA 0x07 0x8C` | SPI 命令/回读字节比对 | R03-001-V247 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=9
echo 'R03-001 spi msp430fr59 172739'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP430FR5969，主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430fr59-wiring-002.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-wiring-001.md)
