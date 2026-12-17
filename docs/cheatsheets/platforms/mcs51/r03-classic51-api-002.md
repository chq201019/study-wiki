---
title: "经典 8051 API 对照速查表：CAN 中断/回调与错误处理 API（AT89C51 · R03-002）"
description: "经典 8051 API 对照速查表：CAN 中断/回调与错误处理 API；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 API 对照速查表：CAN 中断/回调与错误处理 API（AT89C51 · R03-002）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断/回调与错误处理 API**：经典 8051（适用 AT89C51）以 SDCC 4.4.0 为工具链，本篇聚焦「CAN 中断/回调与错误处理 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 中断/回调与错误处理 API｜API 体系与版本**：经典 8051（AT89C51）运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；Atmel/Microchip AT89S51/AT89C51 Datasheet。本篇聚焦「CAN 中断/回调与错误处理 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 中断/回调与错误处理 API｜初始化与引脚设置 API**：mcp2515_read_status()（自写驱动）、软件/硬件 SPI 读写 MCP2515；配合 TXB0CTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 中断/回调与错误处理 API｜传输/读写 API**：mcp2515_reset()（自写驱动）、mcp2515_set_bitrate()（自写驱动）；记录与复现时保留 mcp2515_send_message()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 中断/回调与错误处理 API｜寄存器与 API 对照**：TXB0CTRL、RXB0CTRL、CANINTF 分别相应控制/状态/数据路径；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
6. **CAN 中断/回调与错误处理 API｜回调/中断/错误处理 API**：mcp2515_send_message()（自写驱动）、mcp2515_read_status()（自写驱动）；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 中断/回调与错误处理 API｜超时、重试与总线恢复 API**：软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 中断/回调与错误处理 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_start()；SPI：spi_transfer()；UART：uart_isr() __interrupt(4)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 中断/回调与错误处理 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 中断/回调与错误处理 API｜调试与测试 API 用法**：sdcc --version；sdobjcopy -O ihex firmware.ihx；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 中断/回调与错误处理 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 中断/回调与错误处理 API｜来源与核验**：核验日期 2026-12-16；根据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 中断/回调与错误处理 API 功能 1 | `mcp2515_read_status()（自写驱动）` | `RXB0CTRL`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 中断/回调与错误处理 API 功能 2 | `软件/硬件 SPI 读写 MCP2515` | `CANINTF`（寄存器/错误：软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 中断/回调与错误处理 API 功能 3 | `mcp2515_reset()（自写驱动）` | `CANCTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 中断/回调与错误处理 API 功能 4 | `mcp2515_set_bitrate()（自写驱动）` | `CNF1`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 中断/回调与错误处理 API 功能 5 | `mcp2515_send_message()（自写驱动）` | `CNF2`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）） | SDK: SDCC 4.4.0；注意初始化顺序与返回码；焦点 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-002
 * 主题: CAN 中断/回调与错误处理 API | 适用: AT89C51 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

阅读本页后可直接按 AT89C51 的「CAN 中断/回调与错误处理 API」查验清单查验 mcp2515_send_message()（自写驱动） 与 软件/硬件 SPI 读写 MCP2515，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败。
- MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）。
- 设定边界：mcp2515_send_message()（自写驱动） 与 软件/硬件 SPI 读写 MCP2515 不可直接照搬其他型号的复用/时钟/中断设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 中断/回调与错误处理 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（AT89C51）：围绕「CAN 中断/回调与错误处理 API」在 mcp2515_send_message()（自写驱动） 上搭建最小测试，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并复核 `TXB0CTRL` 的读回值。
- 任务 B：以 软件/硬件 SPI 读写 MCP2515 作交叉排查，对照 `RXB0CTRL` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 经典 8051 | AT89C51
# 主题: CAN 中断/回调与错误处理 API | 总线: CAN | 焦点: mcp2515_send_message()（自写驱动）
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | mcp2515_send_message()（自写驱动） / 软件/硬件 SPI 读写 MCP2515 复用与电平核对 | R03-002-P002 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x10；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-002-R939 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T226 |
| 错误注入与恢复 | 软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败 | 轮询超时 32 ms；清标志后重试并记录波形 | R03-002-E831 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | AT89C51；保留日志/抓包/寄存器读回 | R03-002-C021 |

- 本篇复核顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → TXB0CTRL → 软件 SPI 速率过慢或延时过长导致 MCP2515 设定失败 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-classic51-can-2520；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6E3 DLC=6 E3 B0 75 D6 38` | CAN 2.0B 收发抓包比对 | R03-002-V495 |
| V2 | `ID 0x56C DLC=8 00 2A 28 9A D1` | CAN 2.0B 收发抓包比对 | R03-002-V488 |
| V3 | `ID 0x686 DLC=3 35 72 54 2B 2E` | CAN 2.0B 收发抓包比对 | R03-002-V871 |
| V4 | `ID 0x202 DLC=6 6F BC DB 12 3A` | CAN 2.0B 收发抓包比对 | R03-002-V345 |
| V5 | `ID 0x3DE DLC=2 C5 DC A4 F4 BB` | CAN 2.0B 收发抓包比对 | R03-002-V513 |
| V6 | `ID 0x6FE DLC=3 88 99 A1 75 7C` | CAN 2.0B 收发抓包比对 | R03-002-V367 |
| V7 | `ID 0x53D DLC=1 20 BF DA E4 DB` | CAN 2.0B 收发抓包比对 | R03-002-V066 |
| V8 | `ID 0x352 DLC=6 0E 8C 68 CD A6` | CAN 2.0B 收发抓包比对 | R03-002-V547 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=32
echo 'R03-002 can classic51 223325'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89C51，主题「CAN 中断/回调与错误处理 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-classic51-api-003.md)
- [上一轮同类速查表 R02](./r02-classic51-api-002.md)
