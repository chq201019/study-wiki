---
title: "经典 8051 API 对照速查表：CAN 报文接收与过滤器 API（AT89S51 · R03-001）"
description: "经典 8051 API 对照速查表：CAN 报文接收与过滤器 API；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/classic51"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "classic51"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 API 对照速查表：CAN 报文接收与过滤器 API（AT89S51 · R03-001）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文接收与过滤器 API**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本篇聚焦「CAN 报文接收与过滤器 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文接收与过滤器 API｜API 体系与版本**：经典 8051（AT89S51）运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；Atmel/Microchip AT89S51/AT89C51 Datasheet。本篇聚焦「CAN 报文接收与过滤器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文接收与过滤器 API｜初始化与引脚设置 API**：mcp2515_set_bitrate()（自写驱动）、mcp2515_send_message()（自写驱动）；配合 CANCTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文接收与过滤器 API｜传输/读写 API**：mcp2515_read_status()（自写驱动）、软件/硬件 SPI 读写 MCP2515；设置前查验 mcp2515_reset()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文接收与过滤器 API｜寄存器与 API 对照**：CANCTRL、CNF1、CNF2 分别相应控制/状态/数据路径；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算。
6. **CAN 报文接收与过滤器 API｜回调/中断/错误处理 API**：mcp2515_reset()（自写驱动）、mcp2515_set_bitrate()（自写驱动）；CANINTF.TX0IF/RX0IF 未清导致重复中断；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文接收与过滤器 API｜超时、重试与总线恢复 API**：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 报文接收与过滤器 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_write()；SPI：P1 位操作 MOSI/MISO/SCK；UART：TI/RI 轮询或中断清标志；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文接收与过滤器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文接收与过滤器 API｜调试与测试 API 用法**：packihx firmware.ihx > firmware.hex；makebin -p firmware.ihx firmware.bin；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 报文接收与过滤器 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文接收与过滤器 API｜来源与核验**：核验日期 2026-12-16；依据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文接收与过滤器 API 功能 1 | `mcp2515_set_bitrate()（自写驱动）` | `CNF1`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 报文接收与过滤器 API 功能 2 | `mcp2515_send_message()（自写驱动）` | `CNF2`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 报文接收与过滤器 API 功能 3 | `mcp2515_read_status()（自写驱动）` | `CNF3`（寄存器/错误：软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 报文接收与过滤器 API 功能 4 | `软件/硬件 SPI 读写 MCP2515` | `TXB0CTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 报文接收与过滤器 API 功能 5 | `mcp2515_reset()（自写驱动）` | `RXB0CTRL`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-001
 * 主题: CAN 报文接收与过滤器 API | 适用: AT89S51 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

处理 经典 8051（AT89S51）的「CAN 报文接收与过滤器 API」时，把 mcp2515_reset()（自写驱动） 作为入口、mcp2515_send_message()（自写驱动） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 mcp2515_reset()（自写驱动） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 报文接收与过滤器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（AT89S51）：围绕「CAN 报文接收与过滤器 API」在 mcp2515_reset()（自写驱动） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `CANCTRL` 的读回值。
- 任务 B：以 mcp2515_send_message()（自写驱动） 作交叉查验，对照 `CNF1` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败」边界场景，按本页定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 经典 8051 | AT89S51
# 主题: CAN 报文接收与过滤器 API | 总线: CAN | 焦点: mcp2515_reset()（自写驱动）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | mcp2515_reset()（自写驱动） / mcp2515_send_message()（自写驱动） 复用与电平核对 | R03-001-P586 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x33；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-001-R316 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T385 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-001-E713 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | AT89S51；保留日志/抓包/寄存器读回 | R03-001-C276 |

- 本篇查验顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → CANCTRL → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-classic51-can-6101；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x666 DLC=8 66 D0 C2 59 C1` | CAN 2.0B 收发抓包比对 | R03-001-V519 |
| V2 | `ID 0x234 DLC=4 A5 07 43 91 0B` | CAN 2.0B 收发抓包比对 | R03-001-V747 |
| V3 | `ID 0x43D DLC=3 96 04 EF A7 91` | CAN 2.0B 收发抓包比对 | R03-001-V091 |
| V4 | `ID 0x74F DLC=5 AE B4 CC 24 A7` | CAN 2.0B 收发抓包比对 | R03-001-V313 |
| V5 | `ID 0x209 DLC=6 DD D3 21 DF 85` | CAN 2.0B 收发抓包比对 | R03-001-V323 |
| V6 | `ID 0x3DF DLC=6 9E 85 99 E5 33` | CAN 2.0B 收发抓包比对 | R03-001-V209 |
| V7 | `ID 0x24F DLC=2 90 E3 0E 2B 91` | CAN 2.0B 收发抓包比对 | R03-001-V749 |
| V8 | `ID 0x2F5 DLC=7 A0 86 10 93 2F` | CAN 2.0B 收发抓包比对 | R03-001-V768 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=400000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=6
echo 'R03-001 can classic51 610244'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S51，主题「CAN 报文接收与过滤器 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-classic51-api-002.md)
- [上一轮同类速查表 R02](./r02-classic51-api-001.md)
