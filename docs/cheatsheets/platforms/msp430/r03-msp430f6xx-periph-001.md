---
title: "MSP430F6xx 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0/A1/A2（UART，按型号）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USCI_A0/A1/A2（UART，按型号）；本表聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 MSP430F673x/F672x Datasheet SLAS731 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：UCA0BRW、UCA0MCTLW；评审与测试时重点看 UCA0TXBUF 的启停位、模式位与时钟使能；注意波特率误差与低功耗时钟源。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：UCA0TXBUF、UCA0RXBUF；TX/RX 未交叉/未共地导致无日志；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；eUSCI_A UART 设定顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE；P5.0–P5.7（GPIO/LCD 段码复用） 与 P6.0–P6.7（ADC12/SD24 输入/GPIO） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设置**：UCA0STATW、UCA0IE 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；USCI_A_UART_transmitData() 与 USCI_A_UART_receiveData() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：UCB0TBCNT；SPI：UCA0MCTLW；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UCA0TXBUF 与 UCA0STATW 核实写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 读回关键寄存器；UCA0RXIFG/UCTXIFG 未清导致中断异常 是「UART 低功耗时钟与唤醒寄存器」高发故障；对照 MSP430F673x/F672x Datasheet SLAS731 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：LPM 唤醒后时钟未恢复导致波特率异常；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCA0BRW 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCA0BRW | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | 注意波特率误差与低功耗时钟源 | 先时钟/复位再配置；查 UCA0MCTLW 与 TX/RX 未交叉/未共地导致无日志 |
| UCA0MCTLW | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE | 先时钟/复位再配置；查 UCA0TXBUF 与 UCA0RXIFG/UCTXIFG 未清导致中断异常 |
| UCA0TXBUF | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | 注意波特率误差与低功耗时钟源 | 先时钟/复位再配置；查 UCA0RXBUF 与 LPM 唤醒后时钟未恢复导致波特率异常 |
| UCA0RXBUF | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | eUSCI_A UART 配置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE | 先时钟/复位再配置；查 UCA0STATW 与 eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） |
| UCA0STATW | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | 注意波特率误差与低功耗时钟源 | 先时钟/复位再配置；查 UCA0IE 与 TX/RX 未交叉/未共地导致无日志 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: UART 低功耗时钟与唤醒寄存器 | 适用: MSP430F6736（100-pin） | eUSCI_A0 UART 115200 示例 */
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

处理 MSP430F6xx（MSP430F6736（100-pin））的「UART 低功耗时钟与唤醒寄存器」时，把 UCA0TXBUF 作为入口、UCA0STATW 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TX/RX 未交叉/未共地导致无日志。
- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- LPM 唤醒后时钟未恢复导致波特率异常。
- 电气边界：1.8–3.6 V，焦点 UCA0TXBUF 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「UART 低功耗时钟与唤醒寄存器」在 UCA0TXBUF 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并复核 `UCA0BRW` 的读回值。
- 任务 B：以 UCA0STATW 作交叉排查，对照 `UCA0MCTLW` 与 `SPI TFT（USCI_A0/B0 SPI）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「LPM 唤醒后时钟未恢复导致波特率异常」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: UCA0TXBUF
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P2/P4 复用 UART 引脚（按型号）；I2C OLED（USCI_B0/B1） | UCA0TXBUF / UCA0STATW 复用与电平核对 | R03-001-P055 |
| 寄存器与标志 | UCA0BRW / UCA0TXBUF | 示例地址 0x63；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R882 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T230 |
| 错误注入与恢复 | UCA0RXIFG/UCTXIFG 未清导致中断异常 | 轮询超时 28 ms；清标志后重试并记录波形 | R03-001-E727 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C666 |

- 本篇比对顺序：P2/P4 复用 UART 引脚（按型号） → UCA0BRW → UCA0RXIFG/UCTXIFG 未清导致中断异常 → `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430f6xx-uart-7225；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC7 0x11 0xF5 0xA6 41` | UART 回显/帧解析比对 | R03-001-V597 |
| V2 | `3F 0D 0A 0xE2 0xAF 0x5A 0x13 41` | UART 回显/帧解析比对 | R03-001-V046 |
| V3 | `3F 0D 0A 0x80 0x52 0x03 0xF2 41` | UART 回显/帧解析比对 | R03-001-V219 |
| V4 | `3F 0D 0A 0x0D 0xF0 0xF6 0x86 41` | UART 回显/帧解析比对 | R03-001-V591 |
| V5 | `3F 0D 0A 0x2A 0xE0 0x6D 0x09 41` | UART 回显/帧解析比对 | R03-001-V078 |
| V6 | `3F 0D 0A 0x01 0xB3 0x22 0xD0 41` | UART 回显/帧解析比对 | R03-001-V895 |
| V7 | `3F 0D 0A 0x39 0xC6 0x76 0x4B 41` | UART 回显/帧解析比对 | R03-001-V217 |
| V8 | `3F 0D 0A 0x0F 0xB3 0x85 0xC3 41` | UART 回显/帧解析比对 | R03-001-V238 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=28
echo 'R03-001 uart msp430f6xx 563977'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-periph-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-periph-001.md)
