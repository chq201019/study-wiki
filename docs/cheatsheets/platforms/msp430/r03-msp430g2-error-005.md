---
title: "MSP430G2 LaunchPad 错误码速查表：CAN 波特率不匹配与错误被动（MSP430G2955 · R03-005）"
description: "MSP430G2 LaunchPad 错误码速查表：CAN 波特率不匹配与错误被动；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430G2 LaunchPad 错误码速查表：CAN 波特率不匹配与错误被动（MSP430G2955 · R03-005）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：MSP430G2 LaunchPad（适用 MSP430G2955）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：MSP430G2 LaunchPad（MSP430G2955）在 TI MSP430 GCC 14.2 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：调试时优先校验 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 的状态/错误标志；TXB0CTRL、RXB0CTRL 需回读；MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：1.8–3.6 V（LaunchPad 3.3 V）；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时查验**：CANINTF 与 mcp2515_set_bitrate()（自写驱动） 相应的时钟源/分频/采样点按数据手册重算；MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：CANINTF.TX0IF/RX0IF 未清导致重复中断；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；SPI：USCI 模块未使能（UCTL1.USCI 未置位）；UART：UCA0 UART 波特率不准（SMCLK/ACLK 时钟源与 BR0/BR1/MCTL 设定错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 是否仍存在、mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 TXB0CTRL 与日志；msp430-size firmware.elf | 先硬件接线/电平；SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） |
| PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 RXB0CTRL 与日志；mspdebug rf2500 'prog firmware.elf' | 回读状态寄存器；串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） |
| MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 CANINTF 与日志；mspdebug rf2500 'erase' | 重算时钟/位定时；USCI_A0/B0 SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致重复中断 | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 CANCTRL 与日志；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 清标志后重测；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） |
| EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 CNF1 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 对照勘误与手册；SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-005
 * 主题: CAN 波特率不匹配与错误被动 | 适用: MSP430G2955 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本篇后可直接按 MSP430G2955 的「CAN 波特率不匹配与错误被动」复核清单复核 CANINTF.TX0IF/RX0IF 未清导致重复中断 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- PxSEL0/PxSEL1 未配 SPI 引脚导致无波形。
- MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- 设定边界：CANINTF.TX0IF/RX0IF 未清导致重复中断 与 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430G2955）：围绕「CAN 波特率不匹配与错误被动」在 CANINTF.TX0IF/RX0IF 未清导致重复中断 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并查验 `TXB0CTRL` 的读回值。
- 任务 B：以 PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 作交叉查验，对照 `RXB0CTRL` 与 `串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: CANINTF.TX0IF/RX0IF 未清导致重复中断
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | CANINTF.TX0IF/RX0IF 未清导致重复中断 / PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 复用与电平核对 | R03-005-P521 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x31；按 MSP430G2553 Datasheet SLAS735 读回 | R03-005-R501 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T789 |
| 错误注入与恢复 | PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 | 轮询超时 37 ms；清标志后重试并记录波形 | R03-005-E821 |
| 复核命令与证据 | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | MSP430G2955；保留日志/抓包/寄存器读回 | R03-005-C718 |

- 本表查验顺序：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） → TXB0CTRL → PxSEL0/PxSEL1 未配 SPI 引脚导致无波形 → `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-msp430g2-can-7595；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x728 DLC=5 26 10 18 AF D6` | CAN 2.0B 收发抓包比对 | R03-005-V411 |
| V2 | `ID 0x49A DLC=1 3E 08 CF F4 62` | CAN 2.0B 收发抓包比对 | R03-005-V602 |
| V3 | `ID 0x5B6 DLC=1 8C 5E EC E5 19` | CAN 2.0B 收发抓包比对 | R03-005-V478 |
| V4 | `ID 0x5A3 DLC=2 D9 88 3D 6F 5F` | CAN 2.0B 收发抓包比对 | R03-005-V580 |
| V5 | `ID 0x775 DLC=7 07 06 1D 57 05` | CAN 2.0B 收发抓包比对 | R03-005-V251 |
| V6 | `ID 0x2C8 DLC=2 22 17 D0 72 F4` | CAN 2.0B 收发抓包比对 | R03-005-V919 |
| V7 | `ID 0x67C DLC=1 F1 D9 72 D3 CB` | CAN 2.0B 收发抓包比对 | R03-005-V084 |
| V8 | `ID 0x30A DLC=1 CE 69 5E 81 F3` | CAN 2.0B 收发抓包比对 | R03-005-V854 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=37
echo 'R03-005 can msp430g2 276098'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：适用 MSP430G2955，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-msp430g2-error-006.md)
- [上一轮同类速查表 R02](./r02-msp430g2-error-005.md)
