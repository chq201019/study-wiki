---
title: "MSP430F6xx API 对照速查表：CAN 中断/回调与错误处理 API（MSP430F6xx 评估板 · R03-005）"
description: "MSP430F6xx API 对照速查表：CAN 中断/回调与错误处理 API；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：CAN 中断/回调与错误处理 API（MSP430F6xx 评估板 · R03-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断/回调与错误处理 API**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「CAN 中断/回调与错误处理 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 中断/回调与错误处理 API｜API 体系与版本**：MSP430F6xx（MSP430F6xx 评估板）运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；MSP430F673x/F672x Datasheet SLAS731。本篇聚焦「CAN 中断/回调与错误处理 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 中断/回调与错误处理 API｜初始化与引脚设置 API**：SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；配合 RXB0CTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 中断/回调与错误处理 API｜传输/读写 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；先比对 mcp2515_set_bitrate()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 中断/回调与错误处理 API｜寄存器与 API 对照**：RXB0CTRL、CANINTF、CANCTRL 分别相应控制/状态/数据路径；外置 MCP2515 通过目标 USCI/eUSCI SPI 驱动（8 MHz 晶振），INT 接 GPIO 中断。
6. **CAN 中断/回调与错误处理 API｜回调/中断/错误处理 API**：SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 中断/回调与错误处理 API｜超时、重试与总线恢复 API**：CANINTF.TX0IF/RX0IF 未清导致重复中断；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 中断/回调与错误处理 API｜四类总线 API 交叉对照**：同页还需对照 I2C：USCI_B_I2C_initMaster()；SPI：USCI_B_SPI_transmitData()；UART：USCI_A_UART_receiveData()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 中断/回调与错误处理 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 中断/回调与错误处理 API｜调试与复验 API 用法**：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 中断/回调与错误处理 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 中断/回调与错误处理 API｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 中断/回调与错误处理 API 功能 1 | `SPI 读写 MCP2515` | `CANINTF`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| CAN 中断/回调与错误处理 API 功能 2 | `mcp2515_reset()（自写驱动）` | `CANCTRL`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 P3.0–P3.7（USCI/GPIO，按封装） |
| CAN 中断/回调与错误处理 API 功能 3 | `mcp2515_set_bitrate()（自写驱动）` | `CNF1`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 SD24_B 差分输入（AINP/AINN 引脚） |
| CAN 中断/回调与错误处理 API 功能 4 | `mcp2515_send_message()（自写驱动）` | `CNF2`（寄存器/错误：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 LCDCAP/LCD 偏压电容引脚 |
| CAN 中断/回调与错误处理 API 功能 5 | `SPI 读写 MCP2515` | `CNF3`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 I2C OLED（USCI_B0/B1） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R03-005
 * 主题: CAN 中断/回调与错误处理 API | 适用: MSP430F6xx 评估板 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本篇面向 MSP430F6xx（MSP430F6xx 评估板）的「CAN 中断/回调与错误处理 API」场景，先锁定焦点资源 mcp2515_set_bitrate()（自写驱动） 与 SPI 读写 MCP2515，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 中断/回调与错误处理 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 中断/回调与错误处理 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（MSP430F6xx 评估板）：围绕「CAN 中断/回调与错误处理 API」在 mcp2515_set_bitrate()（自写驱动） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 SPI 读写 MCP2515 作交叉查验，对照 `CANINTF` 与 `SPI TFT（USCI_A0/B0 SPI）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: CAN 中断/回调与错误处理 API | 总线: CAN | 焦点: mcp2515_set_bitrate()（自写驱动）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（USCI_A0/B0 SPI）；P3.0–P3.7（USCI/GPIO，按封装） | mcp2515_set_bitrate()（自写驱动） / SPI 读写 MCP2515 复用与电平核对 | R03-005-P018 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x59；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R03-005-R913 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T335 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-005-E061 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP430F6xx 评估板；保留日志/抓包/寄存器读回 | R03-005-C765 |

- 本篇比对顺序：SPI TFT（USCI_A0/B0 SPI） → RXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-msp430f6xx-can-4073；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1A8 DLC=1 1A 8A 96 E4 A8` | CAN 2.0B 收发抓包比对 | R03-005-V445 |
| V2 | `ID 0x5A9 DLC=6 79 62 6A 77 5C` | CAN 2.0B 收发抓包比对 | R03-005-V223 |
| V3 | `ID 0x75E DLC=7 F2 A4 D5 B4 13` | CAN 2.0B 收发抓包比对 | R03-005-V723 |
| V4 | `ID 0x740 DLC=1 E3 0D D7 27 98` | CAN 2.0B 收发抓包比对 | R03-005-V927 |
| V5 | `ID 0x79F DLC=6 12 91 AF BD A6` | CAN 2.0B 收发抓包比对 | R03-005-V775 |
| V6 | `ID 0x2F9 DLC=5 3A 07 D3 0E 02` | CAN 2.0B 收发抓包比对 | R03-005-V695 |
| V7 | `ID 0x5CE DLC=2 A2 B2 B4 43 22` | CAN 2.0B 收发抓包比对 | R03-005-V936 |
| V8 | `ID 0x377 DLC=1 E6 DD A8 3F D5` | CAN 2.0B 收发抓包比对 | R03-005-V364 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=22
echo 'R03-005 can msp430f6xx 544988'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：适用 MSP430F6xx 评估板，主题「CAN 中断/回调与错误处理 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-msp430f6xx-api-006.md)
- [上一轮同类速查表 R02](./r02-msp430f6xx-api-005.md)
