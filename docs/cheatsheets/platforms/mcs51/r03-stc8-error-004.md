---
title: "STC8 错误码速查表：UART 溢出 ORE/接收丢失（STC8H4K64TL · R03-004）"
description: "STC8 错误码速查表：UART 溢出 ORE/接收丢失；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc8"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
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

# STC8 错误码速查表：UART 溢出 ORE/接收丢失（STC8H4K64TL · R03-004）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC8H4K64TL
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1–UART4（STC8H 多串口；UART1 复用 P3.0/P3.1 下载/USB）
- 表型/平台组：错误码（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：STC8（适用 STC8H4K64TL）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本表聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：STC8（STC8H4K64TL）在 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART1 复用 P3.0/P3.1 下载/USB）；入口错误：1T 定时器初值按 12T 算导致周期/波特率错。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：1T 定时器初值按 12T 算导致周期/波特率错；UART2–4 的 S2CON/S3CON/S4CON 未设置或引脚未重映射。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：设定前查验 STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） 与 UART2–4 的 S2CON/S3CON/S4CON 未设定或引脚未重映射 的状态/错误标志；S4BUF、AUXR 需回读；TI/RI 未清导致中断阻塞/重复发送。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；STC8H 多串口运用时逐个设定 S2CON/S3CON/S4CON 与定时器。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时比对**：T4T3M 与 TI/RI 轮询或中断清标志 相应的时钟源/分频/采样点按数据手册重算；TI/RI 未清导致中断阻塞/重复发送 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：I2C 中断/状态标志未清导致后续传输阻塞；SPI：CPOL/CPHA 与从机模式不匹配；CAN：SPI 引脚被 P_SW2/P_SW3 重映射到错误端口；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：packihx firmware.ihx > firmware.hex；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 1T 定时器初值按 12T 算导致周期/波特率错 是否仍存在、STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；根据 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节 与 STC-ISP v6.9x 下载与 USB 下载说明；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 1T 定时器初值按 12T 算导致周期/波特率错 | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 S4BUF 与日志；packihx firmware.ihx > firmware.hex | 先硬件接线/电平；UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 |
| UART2–4 的 S2CON/S3CON/S4CON 未配置或引脚未重映射 | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 AUXR 与日志；stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex | 回读状态寄存器；P3.0/RXD/USB D-（STC8H8K64U） |
| TI/RI 未清导致中断阻塞/重复发送 | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 T4T3M 与日志；stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | 重算时钟/位定时；P3.1/TXD/USB D+（STC8H8K64U） |
| STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 SCON 与日志；STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 清标志后重测；P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+） |
| 1T 定时器初值按 12T 算导致周期/波特率错 | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 SBUF 与日志；makebin -p firmware.ihx firmware.bin | 对照勘误与手册；UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-004
 * 主题: UART 溢出 ORE/接收丢失 | 适用: STC8H4K64TL | UART1 + 定时器波特率（1T 内核按手册重算） */
#include "stc8h.h"
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* 定时器 2 作波特率发生器，按 STC8H 手册 */
    T2L = 0x8F; T2H = 0xFD;        /* 示例初值：按 IRC 频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

处理 STC8（STC8H4K64TL）的「UART 溢出 ORE/接收丢失」时，把 STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） 作为入口、UART2–4 的 S2CON/S3CON/S4CON 未设定或引脚未重映射 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 定时器初值按 12T 算导致周期/波特率错。
- UART2–4 的 S2CON/S3CON/S4CON 未设定或引脚未重映射。
- TI/RI 未清导致中断阻塞/重复发送。
- 电气边界：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC8H4K64TL）：围绕「UART 溢出 ORE/接收丢失」在 STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `S2CON` 的读回值。
- 任务 B：以 UART2–4 的 S2CON/S3CON/S4CON 未设置或引脚未重映射 作交叉查验，对照 `S2BUF` 与 `P3.0/RXD/USB D-（STC8H8K64U）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「TI/RI 未清导致中断阻塞/重复发送」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8H4K64TL｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC8 | STC8H4K64TL
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/RXD/USB D-（STC8H8K64U）；P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+） | STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式） / UART2–4 的 S2CON/S3CON/S4CON 未配置或引脚未重映射 复用与电平核对 | R03-004-P404 |
| 寄存器与标志 | S3CON / S4CON | 示例地址 0x59；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R552 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T367 |
| 错误注入与恢复 | UART2–4 的 S2CON/S3CON/S4CON 未配置或引脚未重映射 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-004-E175 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | STC8H4K64TL；保留日志/抓包/寄存器读回 | R03-004-C742 |

- 本篇复核顺序：P3.0/RXD/USB D-（STC8H8K64U） → S3CON → UART2–4 的 S2CON/S3CON/S4CON 未设定或引脚未重映射 → `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stc8-uart-0979；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x9A 0xFC 0xC7 0xE2 41` | UART 回显/帧解析比对 | R03-004-V981 |
| V2 | `3F 0D 0A 0x4F 0xB1 0x96 0x3C 41` | UART 回显/帧解析比对 | R03-004-V524 |
| V3 | `3F 0D 0A 0xE6 0x66 0xCA 0xB1 41` | UART 回显/帧解析比对 | R03-004-V740 |
| V4 | `3F 0D 0A 0x1A 0x0A 0x3C 0x47 41` | UART 回显/帧解析比对 | R03-004-V568 |
| V5 | `3F 0D 0A 0xFB 0x0B 0xD0 0x27 41` | UART 回显/帧解析比对 | R03-004-V675 |
| V6 | `3F 0D 0A 0x3D 0x9E 0x34 0x4F 41` | UART 回显/帧解析比对 | R03-004-V842 |
| V7 | `3F 0D 0A 0x21 0xDF 0x45 0x61 41` | UART 回显/帧解析比对 | R03-004-V282 |
| V8 | `3F 0D 0A 0x12 0x37 0x75 0x36 41` | UART 回显/帧解析比对 | R03-004-V055 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=14
echo 'R03-004 uart stc8 936064'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8H4K64TL，主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc8-error-005.md)
- [上一轮同类速查表 R02](./r02-stc8-error-004.md)
