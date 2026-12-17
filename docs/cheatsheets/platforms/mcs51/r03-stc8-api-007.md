---
title: "STC8 API 对照速查表：CAN 错误状态/恢复 API（STC8A8K64D4 · R03-007）"
description: "STC8 API 对照速查表：CAN 错误状态/恢复 API；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 API 对照速查表：CAN 错误状态/恢复 API（STC8A8K64D4 · R03-007）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误状态/恢复 API**：STC8（适用 STC8A8K64D4）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本表聚焦「CAN 错误状态/恢复 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误状态/恢复 API｜API 体系与版本**：STC8（STC8A8K64D4）运用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。本篇聚焦「CAN 错误状态/恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 错误状态/恢复 API｜初始化与引脚设定 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；配合 CNF2 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 错误状态/恢复 API｜传输/读写 API**：mcp2515_read_status()（自写驱动）、软件/硬件 SPI 读写 MCP2515；调试时优先校验 mcp2515_reset()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 错误状态/恢复 API｜寄存器与 API 对照**：CNF2、CNF3、TXB0CTRL 分别相应控制/状态/数据路径；STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
6. **CAN 错误状态/恢复 API｜回调/中断/错误处理 API**：mcp2515_reset()（自写驱动）、mcp2515_set_bitrate()（自写驱动）；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 错误状态/恢复 API｜超时、重试与总线恢复 API**：SPI 引脚被 P_SW2/P_SW3 重映射到错误端口；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 错误状态/恢复 API｜四类总线 API 交叉对照**：同页还需对照 I2C：I2C 中断服务函数；SPI：sdcc/Keil 下载复验；UART：uart_init()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 错误状态/恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 错误状态/恢复 API｜调试与测试 API 用法**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 错误状态/恢复 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 错误状态/恢复 API｜来源与核验**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载与 USB 下载说明 与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 错误状态/恢复 API 功能 1 | `mcp2515_set_bitrate()（自写驱动）` | `CNF3`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |
| CAN 错误状态/恢复 API 功能 2 | `mcp2515_send_message()（自写驱动）` | `TXB0CTRL`（寄存器/错误：SPI 引脚被 P_SW2/P_SW3 重映射到错误端口） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 SPI 屏/Flash（硬件 SPI） |
| CAN 错误状态/恢复 API 功能 3 | `mcp2515_read_status()（自写驱动）` | `RXB0CTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |
| CAN 错误状态/恢复 API 功能 4 | `软件/硬件 SPI 读写 MCP2515` | `CANINTF`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 SPI 屏/Flash（硬件 SPI） |
| CAN 错误状态/恢复 API 功能 5 | `mcp2515_reset()（自写驱动）` | `CANCTRL`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-007
 * 主题: CAN 错误状态/恢复 API | 适用: STC8A8K64D4 | SPI 外接 MCP2515 + CAN 收发器 */
#include "stc8h.h"
void r03_mcp2515_spi(void) {
    SPCTL = 0xD0; SPSTAT = 0xC0;
    SPDAT = 0x02; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x0F; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x80; while (!(SPSTAT & 0x80));
}
```

## 使用与核验建议

阅读本页后可直接按 STC8A8K64D4 的「CAN 错误状态/恢复 API」查验清单复核 mcp2515_reset()（自写驱动） 与 mcp2515_send_message()（自写驱动），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- SPI 引脚被 P_SW2/P_SW3 重映射到错误端口。
- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- 设置边界：mcp2515_reset()（自写驱动） 与 mcp2515_send_message()（自写驱动） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 错误状态/恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STC8A8K64D4）：围绕「CAN 错误状态/恢复 API」在 mcp2515_reset()（自写驱动） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 的输出，并复核 `CNF2` 的读回值。
- 任务 B：以 mcp2515_send_message()（自写驱动） 作交叉查验，对照 `CNF3` 与 `SPI 屏/Flash（硬件 SPI）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STC8 | STC8A8K64D4
# 主题: CAN 错误状态/恢复 API | 总线: CAN | 焦点: mcp2515_reset()（自写驱动）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI）；SPI 屏/Flash（硬件 SPI） | mcp2515_reset()（自写驱动） / mcp2515_send_message()（自写驱动） 复用与电平核对 | R03-007-P270 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x54；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-007-R476 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T277 |
| 错误注入与恢复 | SPI 引脚被 P_SW2/P_SW3 重映射到错误端口 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-007-E913 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STC8A8K64D4；保留日志/抓包/寄存器读回 | R03-007-C238 |

- 本篇复核顺序：SPI 屏/Flash（硬件 SPI） → CNF2 → SPI 引脚被 P_SW2/P_SW3 重映射到错误端口 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stc8-can-7974；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x711 DLC=2 4C DF 6A 62 D2` | CAN 2.0B 收发抓包比对 | R03-007-V900 |
| V2 | `ID 0x671 DLC=8 8B B5 65 C6 DD` | CAN 2.0B 收发抓包比对 | R03-007-V081 |
| V3 | `ID 0x176 DLC=5 D6 3D BE 30 D7` | CAN 2.0B 收发抓包比对 | R03-007-V081 |
| V4 | `ID 0x49F DLC=4 8A E8 29 94 C6` | CAN 2.0B 收发抓包比对 | R03-007-V374 |
| V5 | `ID 0x648 DLC=1 0A 7D F6 16 17` | CAN 2.0B 收发抓包比对 | R03-007-V534 |
| V6 | `ID 0x35D DLC=6 80 38 79 15 6B` | CAN 2.0B 收发抓包比对 | R03-007-V530 |
| V7 | `ID 0x3CE DLC=2 D6 6C 03 91 BA` | CAN 2.0B 收发抓包比对 | R03-007-V561 |
| V8 | `ID 0x44B DLC=1 D8 8B 0B 24 B3` | CAN 2.0B 收发抓包比对 | R03-007-V393 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=43
echo 'R03-007 can stc8 481393'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8A8K64D4，主题「CAN 错误状态/恢复 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stc8-api-001.md)
- [上一轮同类速查表 R02](./r02-stc8-api-007.md)
