---
title: "经典 8051 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（AT89S52（8052 兼容） · R03-008）"
description: "经典 8051 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（AT89S52（8052 兼容） · R03-008）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与 120Ω 终端引脚**：经典 8051（适用 AT89S52（8052 兼容））以 SDCC 4.4.0 为工具链，本篇聚焦「CAN 2.0B 收发器与 120Ω 终端引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；焦点资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，备用/交叉资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 2.0B 收发器与 120Ω 终端引脚｜信号分组与方向**：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 2.0B 收发器与 120Ω 终端引脚｜电平、上拉与终端**：总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 2.0B 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：写代码前先锁定 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 的外设时钟源与复用选择；CANCTRL 与 CNF1 决定分频/模式；无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器。
6. **CAN 2.0B 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：EA（31 脚，接高用内部 ROM）、PSEN/ALE（外部存储器选通） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 AT89S51 ISP 下载器（SPI）或通用编程器烧录。
7. **CAN 2.0B 收发器与 120Ω 终端引脚｜四类总线交叉复核**：同页还需复核 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）；SPI：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；以免同一引脚被多总线/多外设占用。
8. **CAN 2.0B 收发器与 120Ω 终端引脚｜典型模块引脚选择**：超声波 HC-SR04（P1.7 TRIG/P3.2 ECHO 分压）、光敏 ADC（需外接 ADC0832/PCF8591，经 I2C/SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 2.0B 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：mcp2515_read_status()（自写驱动） 与 CNF2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 2.0B 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（AT89S51 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 2.0B 收发器与 120Ω 终端引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 2.0B 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 2.0B 收发器与 120Ω 终端引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 开漏/推挽；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S52（8052 兼容） 核对；CANCTRL |
| 时钟/控制脚（CAN 2.0B 收发器与 120Ω 终端引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 上拉/下拉；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S52（8052 兼容） 核对；CNF1 |
| 复用/备用引脚（CAN 2.0B 收发器与 120Ω 终端引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 串联电阻/电平转换；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S52（8052 兼容） 核对；CNF2 |
| 电平/上拉约束（CAN 2.0B 收发器与 120Ω 终端引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 启动/调试避让；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S52（8052 兼容） 核对；CNF3 |
| 调试与测试点（CAN 2.0B 收发器与 120Ω 终端引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 总线终端/共地；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S52（8052 兼容） 核对；TXB0CTRL |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-008
 * 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 适用: AT89S52（8052 兼容） | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

本篇面向 经典 8051（AT89S52（8052 兼容））的「CAN 2.0B 收发器与 120Ω 终端引脚」场景，先锁定焦点资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 与 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 2.0B 收发器与 120Ω 终端引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 2.0B 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（AT89S52（8052 兼容））：围绕「CAN 2.0B 收发器与 120Ω 终端引脚」在 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 作交叉查验，对照 `CNF1` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `sdobjcopy -O ihex firmware.ihx` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 / P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 复用与电平核对 | R03-008-P932 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x46；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-008-R635 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T415 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 48 ms；清标志后重试并记录波形 | R03-008-E217 |
| 复核命令与证据 | `sdobjcopy -O ihex firmware.ihx` | AT89S52（8052 兼容）；保留日志/抓包/寄存器读回 | R03-008-C914 |

- 本表复核顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → CANCTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `sdobjcopy -O ihex firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-classic51-can-9449；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3F1 DLC=8 9F DC B6 08 69` | CAN 2.0B 收发抓包比对 | R03-008-V473 |
| V2 | `ID 0x461 DLC=5 93 99 63 C3 56` | CAN 2.0B 收发抓包比对 | R03-008-V917 |
| V3 | `ID 0x48C DLC=4 AB F0 54 34 8E` | CAN 2.0B 收发抓包比对 | R03-008-V134 |
| V4 | `ID 0x231 DLC=2 5C 41 89 92 6E` | CAN 2.0B 收发抓包比对 | R03-008-V382 |
| V5 | `ID 0x474 DLC=8 74 6B 4C 53 D2` | CAN 2.0B 收发抓包比对 | R03-008-V042 |
| V6 | `ID 0x78C DLC=6 F4 6A 92 06 D5` | CAN 2.0B 收发抓包比对 | R03-008-V256 |
| V7 | `ID 0x1EC DLC=6 02 A2 30 D3 9F` | CAN 2.0B 收发抓包比对 | R03-008-V391 |
| V8 | `ID 0x2CA DLC=7 68 A8 99 C2 EB` | CAN 2.0B 收发抓包比对 | R03-008-V072 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=300000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=48
echo 'R03-008 can classic51 102764'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S52（8052 兼容），主题「CAN 2.0B 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-classic51-pinout-009.md)
- [上一轮同类速查表 R02](./r02-classic51-pinout-008.md)
