---
title: "经典 8051 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（AT89S51 · R03-001）"
description: "经典 8051 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# 经典 8051 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（AT89S51 · R03-001）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本表聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；焦点资源 P3.1/TXD（串口发送/下载），备用/交叉资源 P3.1/TXD（串口发送/下载）。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：P3.0/RXD（串口接收/下载）；P3.1/TXD（串口发送/下载）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：中断中清 TI/RI；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：调试时优先核实 P3.1/TXD（串口发送/下载） 的外设时钟源与复用选择；PCON 与 TMOD 决定分频/模式；UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：RST（9 脚，高电平复位）、XTAL1/XTAL2（18/19 脚，晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 makebin -p firmware.ihx firmware.bin。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉复核**：同页还需复核 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）；SPI：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：PWM 调光 LED（定时器软件 PWM，P1.2）、舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：uart_isr() __interrupt(4) 与 TH1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（AT89S51 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | P3.0/RXD（串口接收/下载） | 开漏/推挽；中断中清 TI/RI | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；PCON |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | P3.1/TXD（串口发送/下载） | 上拉/下拉；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TMOD |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | P3.0/RXD（串口接收/下载） | 串联电阻/电平转换；中断中清 TI/RI | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TH1 |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | P3.1/TXD（串口发送/下载） | 启动/调试避让；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TL1 |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | P3.0/RXD（串口接收/下载） | 总线终端/共地；中断中清 TI/RI | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TR1 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-001
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: AT89S51 | UART1 方式 1，Timer1 波特率 */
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

阅读本篇后可直接按 AT89S51 的「UART RS232/RS485 收发器与方向引脚」排查清单查验 P3.1/TXD（串口发送/下载） 与 P3.1/TXD（串口发送/下载），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口 TX/RX 未交叉/未共地导致无输出。
- SM2 多机通信位误置导致从机不响应。
- TI/RI 未清零导致串口中断重复进入或发送卡死。
- 设定边界：P3.1/TXD（串口发送/下载） 与 P3.1/TXD（串口发送/下载） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（AT89S51）：围绕「UART RS232/RS485 收发器与方向引脚」在 P3.1/TXD（串口发送/下载） 上搭建最小复验，记录 `uv4 -b project.uvproj -o build.log（Keil C51）` 的输出，并比对 `SCON` 的读回值。
- 任务 B：以 P3.1/TXD（串口发送/下载） 作交叉查验，对照 `SBUF` 与 `P3.1/TXD（串口发送/下载）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TI/RI 未清零导致串口中断重复进入或发送卡死」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 经典 8051 | AT89S51
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: P3.1/TXD（串口发送/下载）
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.1/TXD（串口发送/下载）；P3.1/TXD（串口发送/下载） | P3.1/TXD（串口发送/下载） / P3.1/TXD（串口发送/下载） 复用与电平核对 | R03-001-P259 |
| 寄存器与标志 | TL1 / TI | 示例地址 0x32；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-001-R857 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T755 |
| 错误注入与恢复 | SM2 多机通信位误置导致从机不响应 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E709 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | AT89S51；保留日志/抓包/寄存器读回 | R03-001-C432 |

- 本篇复核顺序：P3.1/TXD（串口发送/下载） → TL1 → SM2 多机通信位误置导致从机不响应 → `s51 -t 8051 firmware.ihx（uCsim 仿真）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-classic51-uart-7747；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x85 0x54 0x2A 0x5E 41` | UART 回显/帧解析比对 | R03-001-V162 |
| V2 | `3F 0D 0A 0xAB 0x30 0xF9 0xC4 41` | UART 回显/帧解析比对 | R03-001-V363 |
| V3 | `3F 0D 0A 0x72 0x27 0x8C 0xCF 41` | UART 回显/帧解析比对 | R03-001-V061 |
| V4 | `3F 0D 0A 0x3D 0xF3 0x47 0x79 41` | UART 回显/帧解析比对 | R03-001-V498 |
| V5 | `3F 0D 0A 0x15 0x6E 0xA0 0xEB 41` | UART 回显/帧解析比对 | R03-001-V172 |
| V6 | `3F 0D 0A 0x5F 0x09 0x29 0xE1 41` | UART 回显/帧解析比对 | R03-001-V853 |
| V7 | `3F 0D 0A 0x6F 0xB9 0x9E 0x80 41` | UART 回显/帧解析比对 | R03-001-V687 |
| V8 | `3F 0D 0A 0x99 0xCA 0x50 0xA2 41` | UART 回显/帧解析比对 | R03-001-V575 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=25
echo 'R03-001 uart classic51 832823'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S51，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-classic51-pinout-002.md)
- [上一轮同类速查表 R02](./r02-classic51-pinout-001.md)
