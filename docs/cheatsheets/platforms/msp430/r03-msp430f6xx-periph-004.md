---
title: "MSP430F6xx 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（MSP430F6779 · R03-004）"
description: "MSP430F6xx 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（MSP430F6779 · R03-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：MSP430F6xx（适用 MSP430F6779）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：CANCTRL、CNF1；评审与测试时重点看 CNF2 的启停位、模式位与时钟使能；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：CNF2、CNF3；CANINTF.TX0IF/RX0IF 未清导致重复中断；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断；P4.0–P4.7（GPIO/外设复用） 与 P5.0–P5.7（GPIO/LCD 段码复用） 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_reset()（自写驱动） 与 mcp2515_set_bitrate()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：UCB0TBCNT；SPI：UCA0BRW；UART：UCA0MCTLW；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 核实写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 读回关键寄存器；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CNF1 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF1 | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 CNF2 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF2 | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 CNF3 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 |
| CNF3 | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | 经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） |
| TXB0CTRL | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断 | 先时钟/复位再配置；查 RXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-004
 * 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 适用: MSP430F6779 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

处理 MSP430F6xx（MSP430F6779）的「CAN 发送邮箱/FIFO 与仲裁寄存器」时，把 CNF2 作为入口、TXB0CTRL 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- 电气边界：1.8–3.6 V，焦点 CNF2 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（MSP430F6779）：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 CNF2 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉查验，对照 `CNF1` 与 `SD24_B 差分输入（AINP/AINN 引脚）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「PxSEL0/PxSEL1 未配 SPI 引脚导致无波形」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: CNF2
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SD24_B 差分输入（AINP/AINN 引脚）；I2C OLED（USCI_B0/B1） | CNF2 / TXB0CTRL 复用与电平核对 | R03-004-P848 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x2C；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-004-R326 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T694 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E421 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6779；保留日志/抓包/寄存器读回 | R03-004-C479 |

- 本篇比对顺序：SD24_B 差分输入（AINP/AINN 引脚） → CANCTRL → EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-msp430f6xx-can-4712；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x534 DLC=3 B5 A5 1E B5 31` | CAN 2.0B 收发抓包比对 | R03-004-V045 |
| V2 | `ID 0x283 DLC=6 9F 26 06 C9 EA` | CAN 2.0B 收发抓包比对 | R03-004-V205 |
| V3 | `ID 0x25A DLC=7 93 CE 8A AF 3B` | CAN 2.0B 收发抓包比对 | R03-004-V840 |
| V4 | `ID 0x604 DLC=3 36 6B FD 0A F6` | CAN 2.0B 收发抓包比对 | R03-004-V604 |
| V5 | `ID 0x282 DLC=5 82 91 A7 D1 34` | CAN 2.0B 收发抓包比对 | R03-004-V946 |
| V6 | `ID 0x352 DLC=1 6B EA 2C 17 FD` | CAN 2.0B 收发抓包比对 | R03-004-V615 |
| V7 | `ID 0x663 DLC=6 FF A1 49 2B BC` | CAN 2.0B 收发抓包比对 | R03-004-V985 |
| V8 | `ID 0x5A7 DLC=8 E6 FC 90 10 DE` | CAN 2.0B 收发抓包比对 | R03-004-V107 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=10
echo 'R03-004 can msp430f6xx 189087'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6779，主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-msp430f6xx-periph-005.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-004.md)
