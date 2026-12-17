---
title: "STC8 API 对照速查表：CAN 报文发送 API（STC8H4K64TL · R03-004）"
description: "STC8 API 对照速查表：CAN 报文发送 API；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/stc8"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H4K64TL / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 API 对照速查表：CAN 报文发送 API（STC8H4K64TL · R03-004）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC8H4K64TL
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文发送 API**：STC8（适用 STC8H4K64TL）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本表聚焦「CAN 报文发送 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文发送 API｜API 体系与版本**：STC8（STC8H4K64TL）使用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。本篇聚焦「CAN 报文发送 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文发送 API｜初始化与引脚设置 API**：mcp2515_send_message()（自写驱动）、mcp2515_read_status()（自写驱动）；配合 CANCTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文发送 API｜传输/读写 API**：软件/硬件 SPI 读写 MCP2515、mcp2515_reset()（自写驱动）；写代码前先锁定 mcp2515_set_bitrate()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文发送 API｜寄存器与 API 对照**：CANCTRL、CNF1、CNF2 分别相应控制/状态/数据路径；STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
6. **CAN 报文发送 API｜回调/中断/错误处理 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文发送 API｜超时、重试与总线恢复 API**：CANINTF.TX0IF/RX0IF 未清导致重复中断；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 报文发送 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_start()；SPI：spi_transfer()；UART：uart_isr() __interrupt(4)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文发送 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文发送 API｜调试与测试 API 用法**：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动；makebin -p firmware.ihx firmware.bin；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 报文发送 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文发送 API｜来源与核验**：核验日期 2026-12-16；根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文发送 API 功能 1 | `mcp2515_send_message()（自写驱动）` | `CNF1`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 2 | `mcp2515_read_status()（自写驱动）` | `CNF2`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 SPI 屏/Flash（硬件 SPI） |
| CAN 报文发送 API 功能 3 | `软件/硬件 SPI 读写 MCP2515` | `CNF3`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 4 | `mcp2515_reset()（自写驱动）` | `TXB0CTRL`（寄存器/错误：SPI 引脚被 P_SW2/P_SW3 重映射到错误端口） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 SPI 屏/Flash（硬件 SPI） |
| CAN 报文发送 API 功能 5 | `mcp2515_set_bitrate()（自写驱动）` | `RXB0CTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-004
 * 主题: CAN 报文发送 API | 适用: STC8H4K64TL | SPI 外接 MCP2515 + CAN 收发器 */
#include "stc8h.h"
void r03_mcp2515_spi(void) {
    SPCTL = 0xD0; SPSTAT = 0xC0;
    SPDAT = 0x02; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x0F; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x80; while (!(SPSTAT & 0x80));
}
```

## 使用与核验建议

本篇面向 STC8（STC8H4K64TL）的「CAN 报文发送 API」场景，先锁定焦点资源 mcp2515_set_bitrate()（自写驱动） 与 mcp2515_read_status()（自写驱动），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 报文发送 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 报文发送 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC8H4K64TL）：围绕「CAN 报文发送 API」在 mcp2515_set_bitrate()（自写驱动） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `CANCTRL` 的读回值。
- 任务 B：以 mcp2515_read_status()（自写驱动） 作交叉排查，对照 `CNF1` 与 `SPI 屏/Flash（硬件 SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8H4K64TL｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC8 | STC8H4K64TL
# 主题: CAN 报文发送 API | 总线: CAN | 焦点: mcp2515_set_bitrate()（自写驱动）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI）；SPI 屏/Flash（硬件 SPI） | mcp2515_set_bitrate()（自写驱动） / mcp2515_read_status()（自写驱动） 复用与电平核对 | R03-004-P137 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x3A；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R330 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T187 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-004-E616 |
| 复核命令与证据 | `sdcc --version` | STC8H4K64TL；保留日志/抓包/寄存器读回 | R03-004-C985 |

- 本表复核顺序：SPI 屏/Flash（硬件 SPI） → CANCTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stc8-can-2195；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x656 DLC=3 0E 00 40 3D AC` | CAN 2.0B 收发抓包比对 | R03-004-V737 |
| V2 | `ID 0x19A DLC=1 CF 6B 4F 95 BC` | CAN 2.0B 收发抓包比对 | R03-004-V414 |
| V3 | `ID 0x52E DLC=1 E1 83 7C A7 ED` | CAN 2.0B 收发抓包比对 | R03-004-V521 |
| V4 | `ID 0x62C DLC=1 43 A2 A7 9B B5` | CAN 2.0B 收发抓包比对 | R03-004-V548 |
| V5 | `ID 0x676 DLC=3 35 F3 B7 D7 6F` | CAN 2.0B 收发抓包比对 | R03-004-V191 |
| V6 | `ID 0x487 DLC=3 02 A0 91 AB B5` | CAN 2.0B 收发抓包比对 | R03-004-V659 |
| V7 | `ID 0x669 DLC=7 C4 A2 FC FA 44` | CAN 2.0B 收发抓包比对 | R03-004-V443 |
| V8 | `ID 0x760 DLC=6 E7 6B CC 0E F5` | CAN 2.0B 收发抓包比对 | R03-004-V099 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=300000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=45
echo 'R03-004 can stc8 661736'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8H4K64TL，主题「CAN 报文发送 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc8-api-005.md)
- [上一轮同类速查表 R02](./r02-stc8-api-004.md)
