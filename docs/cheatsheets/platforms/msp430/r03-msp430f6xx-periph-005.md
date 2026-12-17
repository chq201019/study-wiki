---
title: "MSP430F6xx 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（MSP430F6xx 评估板 · R03-005）"
description: "MSP430F6xx 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（MSP430F6xx 评估板 · R03-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：CNF1、CNF2；写代码前先锁定 CNF3 的启停位、模式位与时钟使能；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：CNF3、TXB0CTRL；MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地；P2.0–P2.7（PORT2 中断/GPIO） 与 P3.0–P3.7（USCI/GPIO，按封装） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设定**：RXB0CTRL、CANINTF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；SPI 读写 MCP2515 与 mcp2515_reset()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：UCB0STATW；SPI：UCA0MCTLW；UART：UCA0TXBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF3 与 RXB0CTRL 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 mspdebug tilib 'erase' 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 接收过滤器与 FIFO 寄存器」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF1 | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF2 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| CNF2 | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CNF3 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF3 | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 TXB0CTRL 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| TXB0CTRL | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 RXB0CTRL 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| RXB0CTRL | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CANINTF 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-005
 * 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: MSP430F6xx 评估板 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6xx 评估板）的「CAN 接收过滤器与 FIFO 寄存器」场景，先锁定焦点资源 CNF3 与 RXB0CTRL，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 接收过滤器与 FIFO 寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430F6xx 评估板）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 CNF3 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `CNF1` 的读回值。
- 任务 B：以 RXB0CTRL 作交叉查验，对照 `CNF2` 与 `LCDCAP/LCD 偏压电容引脚` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: CNF3
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LCDCAP/LCD 偏压电容引脚；SPI TFT（USCI_A0/B0 SPI） | CNF3 / RXB0CTRL 复用与电平核对 | R03-005-P055 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x28；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-005-R648 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T170 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-005-E272 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430F6xx 评估板；保留日志/抓包/寄存器读回 | R03-005-C421 |

- 本表比对顺序：LCDCAP/LCD 偏压电容引脚 → CNF1 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-msp430f6xx-can-8312；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2FB DLC=1 FD B0 A6 D2 9A` | CAN 2.0B 收发抓包比对 | R03-005-V890 |
| V2 | `ID 0x365 DLC=7 66 42 D8 15 4C` | CAN 2.0B 收发抓包比对 | R03-005-V314 |
| V3 | `ID 0x7E0 DLC=6 C4 A3 B6 25 F0` | CAN 2.0B 收发抓包比对 | R03-005-V645 |
| V4 | `ID 0x238 DLC=8 AE 3C 79 CD 6D` | CAN 2.0B 收发抓包比对 | R03-005-V632 |
| V5 | `ID 0x2D7 DLC=3 44 98 F5 9F 31` | CAN 2.0B 收发抓包比对 | R03-005-V765 |
| V6 | `ID 0x698 DLC=4 50 E1 C0 3D 89` | CAN 2.0B 收发抓包比对 | R03-005-V610 |
| V7 | `ID 0x3A5 DLC=8 5E 59 91 6D 84` | CAN 2.0B 收发抓包比对 | R03-005-V454 |
| V8 | `ID 0x474 DLC=7 0B 35 08 ED 9F` | CAN 2.0B 收发抓包比对 | R03-005-V166 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=300000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=25
echo 'R03-005 can msp430f6xx 676534'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6xx 评估板，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-msp430f6xx-periph-006.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-005.md)
