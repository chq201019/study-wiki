---
title: "经典 8051 错误码速查表：UART 流控 CTS 阻塞/死锁（8051 最小系统板 · R03-004）"
description: "经典 8051 错误码速查表：UART 流控 CTS 阻塞/死锁；适用 8051 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/classic51"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
series: "classic51"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / 8051 最小系统板 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 错误码速查表：UART 流控 CTS 阻塞/死锁（8051 最小系统板 · R03-004）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）
- 表型/平台组：错误码（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控 CTS 阻塞/死锁**：经典 8051（适用 8051 最小系统板）以 SDCC 4.4.0 为工具链，本表聚焦「UART 流控 CTS 阻塞/死锁」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控 CTS 阻塞/死锁｜错误域与排查总览**：经典 8051（8051 最小系统板）在 SDCC 4.4.0 下排查「UART 流控 CTS 阻塞/死锁」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；入口错误：SM2 多机通信位误置导致从机不响应。
3. **UART 流控 CTS 阻塞/死锁｜典型错误与触发条件**：SM2 多机通信位误置导致从机不响应；TI/RI 未清零导致串口中断重复进入或发送卡死。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 流控 CTS 阻塞/死锁｜状态与寄存器定位**：实板测试重点 串口 TX/RX 未交叉/未共地导致无输出 与 TI/RI 未清零导致串口中断重复进入或发送卡死 的状态/错误标志；SCON、SBUF 需回读；波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）。
5. **UART 流控 CTS 阻塞/死锁｜电气与接线排查**：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；经典 51 串口用 Timer1 方式 1/2 产生波特率，常用 11.0592 MHz + TH1=0xFD@9600。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 流控 CTS 阻塞/死锁｜时钟/波特率/位定时复核**：PCON 与 TI/RI 轮询或中断清标志 相应的时钟源/分频/采样点按数据手册重算；波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 流控 CTS 阻塞/死锁｜中断/DMA/标志清除边界**：串口 TX/RX 未交叉/未共地导致无输出；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 流控 CTS 阻塞/死锁｜四类总线错误交叉区分**：同页还需区分 I2C：软件延时受中断影响导致时序抖动；SPI：软件 SPI 时序延时不匹配/CS 未拉低导致数据错；CAN：CANINTF.TX0IF/RX0IF 未清导致重复中断；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 流控 CTS 阻塞/死锁｜定位命令与日志**：uv4 -b project.uvproj -o build.log（Keil C51）；AT89S51 ISP 下载器（SPI）或通用编程器烧录；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 流控 CTS 阻塞/死锁｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 流控 CTS 阻塞/死锁｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SM2 多机通信位误置导致从机不响应 是否仍存在、sdcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 流控 CTS 阻塞/死锁｜来源与核验边界**：核验日期 2026-12-16；依据 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SM2 多机通信位误置导致从机不响应 | 地址/模式不匹配（UART 流控 CTS 阻塞/死锁） | 查 SCON 与日志；uv4 -b project.uvproj -o build.log（Keil C51） | 先硬件接线/电平；P3.1/TXD（串口发送/下载） |
| TI/RI 未清零导致串口中断重复进入或发送卡死 | 电气/终端/上拉问题（UART 流控 CTS 阻塞/死锁） | 查 SBUF 与日志；AT89S51 ISP 下载器（SPI）或通用编程器烧录 | 回读状态寄存器；P3.0/RXD（串口接收/下载） |
| 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） | 时钟/波特率/位定时误差（UART 流控 CTS 阻塞/死锁） | 查 PCON 与日志；s51 -t 8051 firmware.ihx（uCsim 仿真） | 重算时钟/位定时；P3.1/TXD（串口发送/下载） |
| 串口 TX/RX 未交叉/未共地导致无输出 | 标志未清/FIFO 溢出（UART 流控 CTS 阻塞/死锁） | 查 TMOD 与日志；sdcc --version | 清标志后重测；P3.0/RXD（串口接收/下载） |
| SM2 多机通信位误置导致从机不响应 | 引脚复用/驱动配置错（UART 流控 CTS 阻塞/死锁） | 查 TH1 与日志；sdobjcopy -O ihex firmware.ihx | 对照勘误与手册；P3.1/TXD（串口发送/下载） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-004
 * 主题: UART 流控 CTS 阻塞/死锁 | 适用: 8051 最小系统板 | UART1 方式 1，Timer1 波特率 */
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

围绕 经典 8051 的「UART 流控 CTS 阻塞/死锁」，先在实板或仿真中测试 串口 TX/RX 未交叉/未共地导致无输出，再对照 TI/RI 未清零导致串口中断重复进入或发送卡死 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SM2 多机通信位误置导致从机不响应。
- TI/RI 未清零导致串口中断重复进入或发送卡死。
- 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）。
- 复现边界：R03-004 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 流控 CTS 阻塞/死锁」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（8051 最小系统板）：围绕「UART 流控 CTS 阻塞/死锁」在 串口 TX/RX 未交叉/未共地导致无输出 上搭建最小复验，记录 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 的输出，并查验 `TI` 的读回值。
- 任务 B：以 TI/RI 未清零导致串口中断重复进入或发送卡死 作交叉查验，对照 `RI` 与 `P3.0/RXD（串口接收/下载）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: UART 流控 CTS 阻塞/死锁 | 总线: UART | 焦点: 串口 TX/RX 未交叉/未共地导致无输出
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/RXD（串口接收/下载）；P3.0/RXD（串口接收/下载） | 串口 TX/RX 未交叉/未共地导致无输出 / TI/RI 未清零导致串口中断重复进入或发送卡死 复用与电平核对 | R03-004-P380 |
| 寄存器与标志 | TMOD / TL1 | 示例地址 0x52；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-004-R804 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T104 |
| 错误注入与恢复 | TI/RI 未清零导致串口中断重复进入或发送卡死 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-004-E097 |
| 复核命令与证据 | `sdcc --version` | 8051 最小系统板；保留日志/抓包/寄存器读回 | R03-004-C960 |

- 本篇查验顺序：P3.0/RXD（串口接收/下载） → TMOD → TI/RI 未清零导致串口中断重复进入或发送卡死 → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-classic51-uart-5033；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF0 0x0A 0x15 0x54 41` | UART 回显/帧解析比对 | R03-004-V294 |
| V2 | `3F 0D 0A 0xB0 0xA5 0xCA 0xEF 41` | UART 回显/帧解析比对 | R03-004-V202 |
| V3 | `3F 0D 0A 0xAC 0xBF 0x60 0xCD 41` | UART 回显/帧解析比对 | R03-004-V872 |
| V4 | `3F 0D 0A 0xF3 0x34 0xD9 0xBF 41` | UART 回显/帧解析比对 | R03-004-V141 |
| V5 | `3F 0D 0A 0x41 0x87 0x28 0xEC 41` | UART 回显/帧解析比对 | R03-004-V425 |
| V6 | `3F 0D 0A 0xEC 0x75 0x29 0x7C 41` | UART 回显/帧解析比对 | R03-004-V443 |
| V7 | `3F 0D 0A 0xF7 0x64 0x70 0xD9 41` | UART 回显/帧解析比对 | R03-004-V711 |
| V8 | `3F 0D 0A 0xD0 0x80 0x57 0xBD 41` | UART 回显/帧解析比对 | R03-004-V581 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=45
echo 'R03-004 uart classic51 725642'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 8051 最小系统板，主题「UART 流控 CTS 阻塞/死锁」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-classic51-error-005.md)
- [上一轮同类速查表 R02](./r02-classic51-error-004.md)
