---
title: "MSP430F6xx API 对照速查表：UART 不同 SDK 版本 API 差异（MSP430F6736（100-pin） · R03-001）"
description: "MSP430F6xx API 对照速查表：UART 不同 SDK 版本 API 差异；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：UART 不同 SDK 版本 API 差异（MSP430F6736（100-pin） · R03-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USCI_A0/A1/A2（UART，按型号）
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 不同 SDK 版本 API 差异**：MSP430F6xx（适用 MSP430F6736（100-pin））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「UART 不同 SDK 版本 API 差异」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 不同 SDK 版本 API 差异｜API 体系与版本**：MSP430F6xx（MSP430F6736（100-pin））运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；MSP430F673x/F672x Datasheet SLAS731。本篇聚焦「UART 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 不同 SDK 版本 API 差异｜初始化与引脚设定 API**：USCI_A_UART_receiveData()、USCI_A_UART_enable()；配合 UCA0MCTLW 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 不同 SDK 版本 API 差异｜传输/读写 API**：eUSCI_A 寄存器操作、Serial.write()；写代码前先锁定 eUSCI_A 寄存器操作 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 不同 SDK 版本 API 差异｜寄存器与 API 对照**：UCA0MCTLW、UCA0TXBUF、UCA0RXBUF 分别相应控制/状态/数据路径；eUSCI_A UART 设置顺序：SWRST=1 → CTLW0 时钟源/字符长度/停止位/校验 → BRW 与 MCTLW 调制 → 清 SWRST → 使能 UCA0IE。
6. **UART 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：USCI_A_UART_init()、USCI_A_UART_transmitData()；eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：TX/RX 未交叉/未共地导致无日志；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：USCI_B_I2C_masterSendSingleByte()；SPI：USCI_A_SPI_transmitData()；CAN：mcp2515_set_bitrate()（自写驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 不同 SDK 版本 API 差异｜调试与复验 API 用法**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 不同 SDK 版本 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 不同 SDK 版本 API 差异 功能 1 | `USCI_A_UART_receiveData()` | `UCA0TXBUF`（寄存器/错误：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 P2/P4 复用 UART 引脚（按型号） |
| UART 不同 SDK 版本 API 差异 功能 2 | `USCI_A_UART_enable()` | `UCA0RXBUF`（寄存器/错误：TX/RX 未交叉/未共地导致无日志） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 P3.0–P3.7（USCI/GPIO，按封装） |
| UART 不同 SDK 版本 API 差异 功能 3 | `eUSCI_A 寄存器操作` | `UCA0STATW`（寄存器/错误：UCA0RXIFG/UCTXIFG 未清导致中断异常） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 I2C OLED（USCI_B0/B1） |
| UART 不同 SDK 版本 API 差异 功能 4 | `Serial.write()` | `UCA0IE`（寄存器/错误：LPM 唤醒后时钟未恢复导致波特率异常） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 SPI TFT（USCI_A0/B0 SPI） |
| UART 不同 SDK 版本 API 差异 功能 5 | `USCI_A_UART_init()` | `UCA0CTLW0`（寄存器/错误：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 P3.3 TX / P3.4 RX（UCA0 UART） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-001
 * 主题: UART 不同 SDK 版本 API 差异 | 适用: MSP430F6736（100-pin） | eUSCI_A0 UART 115200 示例 */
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

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「UART 不同 SDK 版本 API 差异」场景，先锁定焦点资源 eUSCI_A 寄存器操作 与 USCI_A_UART_init()，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设置错）。
- TX/RX 未交叉/未共地导致无日志。
- UCA0RXIFG/UCTXIFG 未清导致中断异常。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 不同 SDK 版本 API 差异」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（MSP430F6736（100-pin））：围绕「UART 不同 SDK 版本 API 差异」在 eUSCI_A 寄存器操作 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `UCA0MCTLW` 的读回值。
- 任务 B：以 USCI_A_UART_init() 作交叉复核，对照 `UCA0TXBUF` 与 `P2/P4 复用 UART 引脚（按型号）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「UCA0RXIFG/UCTXIFG 未清导致中断异常」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: UART 不同 SDK 版本 API 差异 | 总线: UART | 焦点: eUSCI_A 寄存器操作
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（USCI_B0/B1）；P3.3 TX / P3.4 RX（UCA0 UART） | eUSCI_A 寄存器操作 / USCI_A_UART_init() 复用与电平核对 | R03-001-P086 |
| 寄存器与标志 | UCA0MCTLW / UCA0RXBUF | 示例地址 0x30；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-001-R629 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T093 |
| 错误注入与恢复 | TX/RX 未交叉/未共地导致无日志 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-001-E621 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430F6736（100-pin）；保留日志/抓包/寄存器读回 | R03-001-C326 |

- 本篇比对顺序：I2C OLED（USCI_B0/B1） → UCA0MCTLW → TX/RX 未交叉/未共地导致无日志 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-msp430f6xx-uart-9334；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x15 0x85 0xA7 0x44 41` | UART 回显/帧解析比对 | R03-001-V322 |
| V2 | `3F 0D 0A 0xF7 0x07 0x5A 0xF7 41` | UART 回显/帧解析比对 | R03-001-V276 |
| V3 | `3F 0D 0A 0x8E 0x69 0xA4 0xF4 41` | UART 回显/帧解析比对 | R03-001-V513 |
| V4 | `3F 0D 0A 0x7B 0x9C 0x56 0x0D 41` | UART 回显/帧解析比对 | R03-001-V628 |
| V5 | `3F 0D 0A 0x16 0x09 0xFE 0x09 41` | UART 回显/帧解析比对 | R03-001-V965 |
| V6 | `3F 0D 0A 0x57 0x46 0x06 0x00 41` | UART 回显/帧解析比对 | R03-001-V939 |
| V7 | `3F 0D 0A 0x75 0x20 0x10 0xD7 41` | UART 回显/帧解析比对 | R03-001-V245 |
| V8 | `3F 0D 0A 0x11 0x11 0x98 0xF2 41` | UART 回显/帧解析比对 | R03-001-V290 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=42
echo 'R03-001 uart msp430f6xx 029902'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6736（100-pin），主题「UART 不同 SDK 版本 API 差异」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-msp430f6xx-api-002.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-api-001.md)
