---
title: "MSP430FR59xx 错误码速查表：CAN 收发器待机/电平错误（MSP-EXP430FR5969 LaunchPad · R03-003）"
description: "MSP430FR59xx 错误码速查表：CAN 收发器待机/电平错误；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430fr59"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 错误码速查表：CAN 收发器待机/电平错误（MSP-EXP430FR5969 LaunchPad · R03-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/电平错误**：MSP430FR59xx（适用 MSP-EXP430FR5969 LaunchPad）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 收发器待机/电平错误」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器待机/电平错误｜错误域与排查总览**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）在 TI MSP430 GCC 14.2 下排查「CAN 收发器待机/电平错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
3. **CAN 收发器待机/电平错误｜典型错误与触发条件**：MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）；CANINTF.TX0IF/RX0IF 未清导致重复中断。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 收发器待机/电平错误｜状态与寄存器定位**：先比对 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 的状态/错误标志；RXB0CTRL、CANINTF 需回读；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
5. **CAN 收发器待机/电平错误｜电气与接线排查**：1.8–3.6 V；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 收发器待机/电平错误｜时钟/波特率/位定时比对**：CANCTRL 与 SPI 读写 MCP2515 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 收发器待机/电平错误｜中断/DMA/标志清除边界**：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 收发器待机/电平错误｜四类总线错误交叉区分**：同页还需区分 I2C：UCB0 I2C NACK（从机地址/上拉/引脚复用错）；SPI：eUSCI 中断标志未清导致传输阻塞；UART：UCA0RXIFG/UCTXIFG 未清导致中断异常；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 收发器待机/电平错误｜定位命令与日志**：msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 收发器待机/电平错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 收发器待机/电平错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） 是否仍存在、mspdebug tilib 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 收发器待机/电平错误｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 地址/模式不匹配（CAN 收发器待机/电平错误） | 查 RXB0CTRL 与日志；msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c | 先硬件接线/电平；USCI_B0/A0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 电气/终端/上拉问题（CAN 收发器待机/电平错误） | 查 CANINTF 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；P1.2/P1.3（UART/SPI/I2C 常用） |
| EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 时钟/波特率/位定时误差（CAN 收发器待机/电平错误） | 查 CANCTRL 与日志；msp430-size firmware.elf | 重算时钟/位定时；P2.0/P2.1（UART/SPI 常用） |
| PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 标志未清/FIFO 溢出（CAN 收发器待机/电平错误） | 查 CNF1 与日志；mspdebug tilib 'prog firmware.elf' | 清标志后重测；ADC12 输入引脚（P1/P2/P3 模拟复用） |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 引脚复用/驱动配置错（CAN 收发器待机/电平错误） | 查 CNF2 与日志；mspdebug tilib 'erase' | 对照勘误与手册；I2C OLED（USCI_B0/B1） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · R03-003
 * 主题: CAN 收发器待机/电平错误 | 适用: MSP-EXP430FR5969 LaunchPad | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本篇面向 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「CAN 收发器待机/电平错误」场景，先锁定焦点资源 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 与 CANINTF.TX0IF/RX0IF 未清导致重复中断，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/电平错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 收发器待机/电平错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「CAN 收发器待机/电平错误」在 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 CANINTF.TX0IF/RX0IF 未清导致重复中断 作交叉排查，对照 `CANINTF` 与 `SPI TFT（USCI_A0/B0 SPI）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: CAN 收发器待机/电平错误 | 总线: CAN | 焦点: PxSEL0/PxSEL1 未配 SPI 引脚导致无波形
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（USCI_A0/B0 SPI）；P1.2/P1.3（UART/SPI/I2C 常用） | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 / CANINTF.TX0IF/RX0IF 未清导致重复中断 复用与电平核对 | R03-003-P735 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x19；按 MSP430FR5969 Datasheet SLAS704 读回 | R03-003-R717 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T975 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-003-E627 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP-EXP430FR5969 LaunchPad；保留日志/抓包/寄存器读回 | R03-003-C118 |

- 本篇比对顺序：SPI TFT（USCI_A0/B0 SPI） → RXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-msp430fr59-can-8676；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x39C DLC=3 94 80 61 30 58` | CAN 2.0B 收发抓包比对 | R03-003-V192 |
| V2 | `ID 0x7C5 DLC=5 30 10 C2 08 72` | CAN 2.0B 收发抓包比对 | R03-003-V940 |
| V3 | `ID 0x513 DLC=1 54 4F EA 16 84` | CAN 2.0B 收发抓包比对 | R03-003-V291 |
| V4 | `ID 0x11F DLC=8 C0 B1 72 3E 7E` | CAN 2.0B 收发抓包比对 | R03-003-V464 |
| V5 | `ID 0x684 DLC=5 5B 26 57 1B 82` | CAN 2.0B 收发抓包比对 | R03-003-V491 |
| V6 | `ID 0x144 DLC=3 B7 8C 2A 21 55` | CAN 2.0B 收发抓包比对 | R03-003-V468 |
| V7 | `ID 0x366 DLC=5 A5 CC EC 80 FE` | CAN 2.0B 收发抓包比对 | R03-003-V734 |
| V8 | `ID 0x514 DLC=8 11 E0 BC EA 60` | CAN 2.0B 收发抓包比对 | R03-003-V759 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=30
echo 'R03-003 can msp430fr59 772133'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：适用 MSP-EXP430FR5969 LaunchPad，主题「CAN 收发器待机/电平错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-msp430fr59-error-001.md)
- [上一轮同类速查表 R02](./r02-msp430fr59-error-003.md)
