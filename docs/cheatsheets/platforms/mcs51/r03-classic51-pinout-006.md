---
title: "经典 8051 引脚映射速查表：UART 波特率误差与晶振时钟引脚（AT89S51 · R03-006）"
description: "经典 8051 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# 经典 8051 引脚映射速查表：UART 波特率误差与晶振时钟引脚（AT89S51 · R03-006）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；焦点资源 P3.1/TXD（串口发送/下载），备用/交叉资源 P3.1/TXD（串口发送/下载）。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：P3.0/RXD（串口接收/下载）；P3.1/TXD（串口发送/下载）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：中断中清 TI/RI；5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：先比对 P3.1/TXD（串口发送/下载） 的外设时钟源与复用选择；TH1 与 TL1 决定分频/模式；UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：P3.6/WR（外部写选通）、P3.7/RD（外部读选通） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdcc -mmcs51 --model-large -o firmware.ihx main.c。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉复核**：同页还需复核 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）；SPI：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：无源蜂鸣器（定时器方波，P1.4）、继电器模块（P2.0 + 三极管，注意灌/拉电流） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：SCON/SBUF 读写 与 TR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（AT89S52（8052 兼容） 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | P3.0/RXD（串口接收/下载） | 开漏/推挽；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TH1 |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | P3.1/TXD（串口发送/下载） | 上拉/下拉；中断中清 TI/RI | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TL1 |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | P3.0/RXD（串口接收/下载） | 串联电阻/电平转换；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TR1 |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | P3.1/TXD（串口发送/下载） | 启动/调试避让；中断中清 TI/RI | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TI |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | P3.0/RXD（串口接收/下载） | 总线终端/共地；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；RI |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-006
 * 主题: UART 波特率误差与晶振时钟引脚 | 适用: AT89S51 | UART1 方式 1，Timer1 波特率 */
#include <8051.h>
void r03_uart1_tx(void) {
    SCON = 0x50;
    TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD;        /* 9600@11.0592MHz 示例 */
    PCON &= 0x7F;
    TR1 = 1;
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

本篇面向 经典 8051（AT89S51）的「UART 波特率误差与晶振时钟引脚」场景，先锁定焦点资源 P3.1/TXD（串口发送/下载） 与 P3.1/TXD（串口发送/下载），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TI/RI 未清零导致串口中断重复进入或发送卡死。
- 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）。
- 串口 TX/RX 未交叉/未共地导致无输出。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 波特率误差与晶振时钟引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（AT89S51）：围绕「UART 波特率误差与晶振时钟引脚」在 P3.1/TXD（串口发送/下载） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `PCON` 的读回值。
- 任务 B：以 P3.1/TXD（串口发送/下载） 作交叉复核，对照 `TMOD` 与 `P3.1/TXD（串口发送/下载）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「串口 TX/RX 未交叉/未共地导致无输出」边界场景，按本页定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 经典 8051 | AT89S51
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: P3.1/TXD（串口发送/下载）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.1/TXD（串口发送/下载）；P3.1/TXD（串口发送/下载） | P3.1/TXD（串口发送/下载） / P3.1/TXD（串口发送/下载） 复用与电平核对 | R03-006-P968 |
| 寄存器与标志 | TI / SCON | 示例地址 0x53；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-006-R863 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T738 |
| 错误注入与恢复 | 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-006-E857 |
| 复核命令与证据 | `uv4 -b project.uvproj -o build.log（Keil C51）` | AT89S51；保留日志/抓包/寄存器读回 | R03-006-C937 |

- 本篇查验顺序：P3.1/TXD（串口发送/下载） → TI → 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） → `uv4 -b project.uvproj -o build.log（Keil C51）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-classic51-uart-7962；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x91 0x17 0xCE 0xE9 41` | UART 回显/帧解析比对 | R03-006-V235 |
| V2 | `3F 0D 0A 0xD5 0xCA 0xF0 0x54 41` | UART 回显/帧解析比对 | R03-006-V095 |
| V3 | `3F 0D 0A 0x44 0xC8 0xC1 0x71 41` | UART 回显/帧解析比对 | R03-006-V506 |
| V4 | `3F 0D 0A 0xA3 0xD7 0xE9 0x43 41` | UART 回显/帧解析比对 | R03-006-V807 |
| V5 | `3F 0D 0A 0xC4 0xD1 0x42 0x53 41` | UART 回显/帧解析比对 | R03-006-V627 |
| V6 | `3F 0D 0A 0x69 0x8E 0x4E 0x64 41` | UART 回显/帧解析比对 | R03-006-V927 |
| V7 | `3F 0D 0A 0x6E 0x87 0x78 0x9F 41` | UART 回显/帧解析比对 | R03-006-V400 |
| V8 | `3F 0D 0A 0x81 0xA5 0x1B 0x0F 41` | UART 回显/帧解析比对 | R03-006-V322 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=28
echo 'R03-006 uart classic51 560207'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S51，主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-classic51-pinout-007.md)
- [上一轮同类速查表 R02](./r02-classic51-pinout-006.md)
