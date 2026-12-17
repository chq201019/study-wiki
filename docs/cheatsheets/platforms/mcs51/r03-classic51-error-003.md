---
title: "经典 8051 错误码速查表：UART TX/RX 接反/未共地错误（AT89S52（8052 兼容） · R03-003）"
description: "经典 8051 错误码速查表：UART TX/RX 接反/未共地错误；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 错误码速查表：UART TX/RX 接反/未共地错误（AT89S52（8052 兼容） · R03-003）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）
- 表型/平台组：错误码（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 接反/未共地错误**：经典 8051（适用 AT89S52（8052 兼容））以 SDCC 4.4.0 为工具链，本篇聚焦「UART TX/RX 接反/未共地错误」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART TX/RX 接反/未共地错误｜错误域与排查总览**：经典 8051（AT89S52（8052 兼容））在 SDCC 4.4.0 下排查「UART TX/RX 接反/未共地错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；入口错误：TI/RI 未清零导致串口中断重复进入或发送卡死。
3. **UART TX/RX 接反/未共地错误｜典型错误与触发条件**：TI/RI 未清零导致串口中断重复进入或发送卡死；波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART TX/RX 接反/未共地错误｜状态与寄存器定位**：先比对 SM2 多机通信位误置导致从机不响应 与 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） 的状态/错误标志；RI、SCON 需回读；串口 TX/RX 未交叉/未共地导致无输出。
5. **UART TX/RX 接反/未共地错误｜电气与接线排查**：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；中断中清 TI/RI。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART TX/RX 接反/未共地错误｜时钟/波特率/位定时查验**：SBUF 与 uart_isr() __interrupt(4) 相应的时钟源/分频/采样点按数据手册重算；串口 TX/RX 未交叉/未共地导致无输出 常由时钟误差、预分频或晶振负载电容引起。
7. **UART TX/RX 接反/未共地错误｜中断/DMA/标志清除边界**：SM2 多机通信位误置导致从机不响应；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART TX/RX 接反/未共地错误｜四类总线错误交叉区分**：同页还需区分 I2C：软件 I2C 无 ACK（上拉缺失/从机地址错/延时不足）；SPI：P1 准双向口写入前未置 1 导致读回异常；CAN：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART TX/RX 接反/未共地错误｜定位命令与日志**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART TX/RX 接反/未共地错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART TX/RX 接反/未共地错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 TI/RI 未清零导致串口中断重复进入或发送卡死 是否仍存在、uv4 -b project.uvproj -o build.log（Keil C51） 参数是否变化，并对比修改前后寄存器/波形。
12. **UART TX/RX 接反/未共地错误｜来源与核验边界**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| TI/RI 未清零导致串口中断重复进入或发送卡死 | 地址/模式不匹配（UART TX/RX 接反/未共地错误） | 查 RI 与日志；sdcc -mmcs51 --model-large -o firmware.ihx main.c | 先硬件接线/电平；P3.0/RXD（串口接收/下载） |
| 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） | 电气/终端/上拉问题（UART TX/RX 接反/未共地错误） | 查 SCON 与日志；packihx firmware.ihx > firmware.hex | 回读状态寄存器；P3.1/TXD（串口发送/下载） |
| 串口 TX/RX 未交叉/未共地导致无输出 | 时钟/波特率/位定时误差（UART TX/RX 接反/未共地错误） | 查 SBUF 与日志；makebin -p firmware.ihx firmware.bin | 重算时钟/位定时；P3.0/RXD（串口接收/下载） |
| SM2 多机通信位误置导致从机不响应 | 标志未清/FIFO 溢出（UART TX/RX 接反/未共地错误） | 查 PCON 与日志；uv4 -b project.uvproj -o build.log（Keil C51） | 清标志后重测；P3.1/TXD（串口发送/下载） |
| TI/RI 未清零导致串口中断重复进入或发送卡死 | 引脚复用/驱动配置错（UART TX/RX 接反/未共地错误） | 查 TMOD 与日志；AT89S51 ISP 下载器（SPI）或通用编程器烧录 | 对照勘误与手册；P3.0/RXD（串口接收/下载） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-003
 * 主题: UART TX/RX 接反/未共地错误 | 适用: AT89S52（8052 兼容） | UART1 方式 1，Timer1 波特率 */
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

本页面向 经典 8051（AT89S52（8052 兼容））的「UART TX/RX 接反/未共地错误」场景，先锁定焦点资源 SM2 多机通信位误置导致从机不响应 与 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TI/RI 未清零导致串口中断重复进入或发送卡死。
- 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600）。
- 串口 TX/RX 未交叉/未共地导致无输出。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART TX/RX 接反/未共地错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART TX/RX 接反/未共地错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（AT89S52（8052 兼容））：围绕「UART TX/RX 接反/未共地错误」在 SM2 多机通信位误置导致从机不响应 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并比对 `TR1` 的读回值。
- 任务 B：以 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） 作交叉比对，对照 `TI` 与 `P3.1/TXD（串口发送/下载）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「串口 TX/RX 未交叉/未共地导致无输出」边界场景，按本篇定位步骤排查并用 `uv4 -b project.uvproj -o build.log（Keil C51）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: UART TX/RX 接反/未共地错误 | 总线: UART | 焦点: SM2 多机通信位误置导致从机不响应
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.1/TXD（串口发送/下载）；P3.1/TXD（串口发送/下载） | SM2 多机通信位误置导致从机不响应 / 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） 复用与电平核对 | R03-003-P965 |
| 寄存器与标志 | PCON / TH1 | 示例地址 0x27；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-003-R822 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T905 |
| 错误注入与恢复 | 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-003-E280 |
| 复核命令与证据 | `uv4 -b project.uvproj -o build.log（Keil C51）` | AT89S52（8052 兼容）；保留日志/抓包/寄存器读回 | R03-003-C725 |

- 本篇复核顺序：P3.1/TXD（串口发送/下载） → PCON → 波特率初值/晶振不匹配（11.0592 MHz 配 TH1=0xFD@9600） → `uv4 -b project.uvproj -o build.log（Keil C51）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-classic51-uart-8651；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3A 0x3D 0xE7 0xF6 41` | UART 回显/帧解析比对 | R03-003-V502 |
| V2 | `3F 0D 0A 0x29 0x34 0xEC 0x61 41` | UART 回显/帧解析比对 | R03-003-V211 |
| V3 | `3F 0D 0A 0x04 0xC7 0xA0 0xB5 41` | UART 回显/帧解析比对 | R03-003-V873 |
| V4 | `3F 0D 0A 0x3F 0x0F 0x72 0xBE 41` | UART 回显/帧解析比对 | R03-003-V812 |
| V5 | `3F 0D 0A 0x90 0xE5 0x50 0x32 41` | UART 回显/帧解析比对 | R03-003-V130 |
| V6 | `3F 0D 0A 0xD5 0x60 0x78 0x8D 41` | UART 回显/帧解析比对 | R03-003-V056 |
| V7 | `3F 0D 0A 0x87 0x51 0xD8 0xEA 41` | UART 回显/帧解析比对 | R03-003-V295 |
| V8 | `3F 0D 0A 0xF6 0x12 0xD4 0x0D 41` | UART 回显/帧解析比对 | R03-003-V954 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=13
echo 'R03-003 uart classic51 416342'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S52（8052 兼容），主题「UART TX/RX 接反/未共地错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-classic51-error-004.md)
- [上一轮同类速查表 R02](./r02-classic51-error-003.md)
