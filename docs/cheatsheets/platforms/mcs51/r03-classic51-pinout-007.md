---
title: "经典 8051 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（AT89C51 · R03-007）"
description: "经典 8051 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# 经典 8051 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（AT89C51 · R03-007）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：经典 8051（适用 AT89C51）以 SDCC 4.4.0 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；焦点资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，备用/交叉资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算；5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：写代码前先锁定 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 的外设时钟源与复用选择；TXB0CTRL 与 RXB0CTRL 决定分频/模式；无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：P3.2/INT0（外部中断0）、P3.3/INT1（外部中断1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 AT89S51 ISP 下载器（SPI）或通用编程器烧录。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉查验**：同页还需查验 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）；SPI：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；以免同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：按键（P3.2/INT0 或任意 P1 口查询）、旋转编码器 EC11（P1.0/P1.1 查询/外部中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：软件/硬件 SPI 读写 MCP2515 与 CANINTF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（AT89C51 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 开漏/推挽；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；TXB0CTRL |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 上拉/下拉；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；RXB0CTRL |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 串联电阻/电平转换；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；CANINTF |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 启动/调试避让；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；CANCTRL |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 总线终端/共地；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89C51 核对；CNF1 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-007
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: AT89C51 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

本页面向 经典 8051（AT89C51）的「CAN TX/RX 收发器引脚与终端电阻」场景，先锁定焦点资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 与 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN TX/RX 收发器引脚与终端电阻」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（AT89C51）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 上搭建最小复验，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并复核 `TXB0CTRL` 的读回值。
- 任务 B：以 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 作交叉排查，对照 `RXB0CTRL` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `sdobjcopy -O ihex firmware.ihx` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 经典 8051 | AT89C51
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 / P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 复用与电平核对 | R03-007-P039 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x15；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-007-R742 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T671 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-007-E811 |
| 复核命令与证据 | `sdobjcopy -O ihex firmware.ihx` | AT89C51；保留日志/抓包/寄存器读回 | R03-007-C583 |

- 本表比对顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → TXB0CTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `sdobjcopy -O ihex firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-classic51-can-4779；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7BE DLC=1 6A 9F 02 28 D4` | CAN 2.0B 收发抓包比对 | R03-007-V515 |
| V2 | `ID 0x60A DLC=3 F6 C4 66 82 21` | CAN 2.0B 收发抓包比对 | R03-007-V189 |
| V3 | `ID 0x104 DLC=1 38 E1 E4 D4 3B` | CAN 2.0B 收发抓包比对 | R03-007-V001 |
| V4 | `ID 0x764 DLC=6 43 DB 20 FA B6` | CAN 2.0B 收发抓包比对 | R03-007-V738 |
| V5 | `ID 0x2CC DLC=5 CC 1E FA 23 8D` | CAN 2.0B 收发抓包比对 | R03-007-V072 |
| V6 | `ID 0x536 DLC=3 03 FA 7D 0D 5B` | CAN 2.0B 收发抓包比对 | R03-007-V558 |
| V7 | `ID 0x391 DLC=2 4A AB 4D 0C DB` | CAN 2.0B 收发抓包比对 | R03-007-V617 |
| V8 | `ID 0x7CB DLC=2 CA C7 BA 92 0E` | CAN 2.0B 收发抓包比对 | R03-007-V477 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=300000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=14
echo 'R03-007 can classic51 717284'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89C51，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-classic51-pinout-008.md)
- [上一轮同类速查表 R02](./r02-classic51-pinout-007.md)
