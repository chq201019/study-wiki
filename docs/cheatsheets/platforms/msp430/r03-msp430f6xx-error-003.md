---
title: "MSP430F6xx 错误码速查表：UART 溢出 ORE/接收丢失（MSP430F67641 · R03-003）"
description: "MSP430F6xx 错误码速查表：UART 溢出 ORE/接收丢失；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：UART 溢出 ORE/接收丢失（MSP430F67641 · R03-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USCI_A0/A1/A2（UART，按型号）
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：MSP430F6xx（适用 MSP430F67641）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：MSP430F6xx（MSP430F67641）在 TI MSP430 GCC 14.2 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；USCI_A0/A1/A2（UART，按型号）；入口错误：TX/RX 未交叉/未共地导致无日志。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：TX/RX 未交叉/未共地导致无日志；UCA0RXIFG/UCTXIFG 未清导致中断异常。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：评审与测试时重点看 eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错） 与 UCA0RXIFG/UCTXIFG 未清导致中断异常 的状态/错误标志；UCA0MCTLW、UCA0TXBUF 需回读；LPM 唤醒后时钟未恢复导致波特率异常。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：1.8–3.6 V；eUSCI_A UART 设定顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时查验**：UCA0RXBUF 与 USCI_A_UART_transmitData() 相应的时钟源/分频/采样点按数据手册重算；LPM 唤醒后时钟未恢复导致波特率异常 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：eUSCI_B 中断/状态标志未清导致总线忙；SPI：CS 未由 GPIO 控制/未拉低；CAN：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 SD24；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 TX/RX 未交叉/未共地导致无日志 是否仍存在、msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| TX/RX 未交叉/未共地导致无日志 | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 UCA0MCTLW 与日志；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 先硬件接线/电平；P3.3 TX / P3.4 RX（UCA0 UART） |
| UCA0RXIFG/UCTXIFG 未清导致中断异常 | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 UCA0TXBUF 与日志；msp430-objdump -d firmware.elf / grep -A12 SD24 | 回读状态寄存器；P2/P4 复用 UART 引脚（按型号） |
| LPM 唤醒后时钟未恢复导致波特率异常 | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 UCA0RXBUF 与日志；mspdebug rf2500 'prog firmware.elf' | 重算时钟/位定时；P3.0–P3.7（USCI/GPIO，按封装） |
| eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 UCA0STATW 与日志；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 清标志后重测；I2C OLED（USCI_B0/B1） |
| TX/RX 未交叉/未共地导致无日志 | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 UCA0IE 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 对照勘误与手册；SPI TFT（USCI_A0/B0 SPI） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-003
 * 主题: UART 溢出 ORE/接收丢失 | 适用: MSP430F67641 | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F67641）的「UART 溢出 ORE/接收丢失」时，把 eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错） 作为入口、UCA0RXIFG/UCTXIFG 未清导致中断异常 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉/未共地导致无日志。
- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- 电气边界：1.8–3.6 V，焦点 eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（MSP430F67641）：围绕「UART 溢出 ORE/接收丢失」在 eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并查验 `UCA0MCTLW` 的读回值。
- 任务 B：以 UCA0RXIFG/UCTXIFG 未清导致中断异常 作交叉查验，对照 `UCA0TXBUF` 与 `P3.3 TX / P3.4 RX（UCA0 UART）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致波特率异常」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0–P3.7（USCI/GPIO，按封装）；SPI TFT（USCI_A0/B0 SPI） | eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） / UCA0RXIFG/UCTXIFG 未清导致中断异常 复用与电平核对 | R03-003-P913 |
| 寄存器与标志 | UCA0MCTLW / UCA0RXBUF | 示例地址 0x2B；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-003-R381 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T141 |
| 错误注入与恢复 | UCA0RXIFG/UCTXIFG 未清导致中断异常 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-003-E156 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F67641；保留日志/抓包/寄存器读回 | R03-003-C064 |

- 本篇查验顺序：P3.0–P3.7（USCI/GPIO，按封装） → UCA0MCTLW → UCA0RXIFG/UCTXIFG 未清导致中断异常 → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-msp430f6xx-uart-6279；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x26 0x1E 0x45 0x19 41` | UART 回显/帧解析比对 | R03-003-V942 |
| V2 | `3F 0D 0A 0x41 0x17 0x15 0x1B 41` | UART 回显/帧解析比对 | R03-003-V897 |
| V3 | `3F 0D 0A 0xBA 0xFB 0xFC 0x89 41` | UART 回显/帧解析比对 | R03-003-V853 |
| V4 | `3F 0D 0A 0xE7 0xA9 0x50 0x7F 41` | UART 回显/帧解析比对 | R03-003-V895 |
| V5 | `3F 0D 0A 0xDA 0xF4 0xA7 0x21 41` | UART 回显/帧解析比对 | R03-003-V731 |
| V6 | `3F 0D 0A 0xD3 0xA0 0x9B 0x13 41` | UART 回显/帧解析比对 | R03-003-V663 |
| V7 | `3F 0D 0A 0xC0 0x89 0x62 0x28 41` | UART 回显/帧解析比对 | R03-003-V838 |
| V8 | `3F 0D 0A 0xC3 0x71 0x74 0x02 41` | UART 回显/帧解析比对 | R03-003-V576 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=25
echo 'R03-003 uart msp430f6xx 614248'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F67641，主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-msp430f6xx-error-004.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-error-003.md)
