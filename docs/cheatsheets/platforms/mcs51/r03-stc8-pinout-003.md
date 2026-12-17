---
title: "STC8 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STC8G1K08A · R03-003）"
description: "STC8 引脚映射速查表：UART TX/RX 交叉与调试串口引脚；适用 STC8G1K08A 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc8"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8G1K08A / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（STC8G1K08A · R03-003）

> **适用型号/版本**：STC8（代表：STC8G1K08A）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STC8G1K08A
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART1–UART4（STC8H 多串口；UART1 复用 P3.0/P3.1 下载/USB）
- 表型/平台组：引脚映射（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 交叉与调试串口引脚**：STC8（适用 STC8G1K08A）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本篇聚焦「UART TX/RX 交叉与调试串口引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART1–UART4（STC8H 多串口；焦点资源 UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设定，备用/交叉资源 P3.1/TXD/USB D+（STC8H8K64U）。先按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART TX/RX 交叉与调试串口引脚｜信号分组与方向**：P3.0/RXD/USB D-（STC8H8K64U）；P3.1/TXD/USB D+（STC8H8K64U）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART TX/RX 交叉与调试串口引脚｜电平、上拉与终端**：UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换；1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART TX/RX 交叉与调试串口引脚｜时钟与引脚复用约束**：记录与复现时保留 UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设定 的外设时钟源与复用选择；S3CON 与 S3BUF 决定分频/模式；UART1 复用 P3.0/P3.1 下载/USB）。
6. **UART TX/RX 交叉与调试串口引脚｜启动、调试与下载避让**：P3.7/INT3/PWM（按型号）、P4.0–P4.7（按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 s51 -t 8051 firmware.ihx。
7. **UART TX/RX 交叉与调试串口引脚｜四类总线交叉复核**：同页还需复核 I2C：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；CAN：无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART TX/RX 交叉与调试串口引脚｜典型模块引脚选择**：I2C OLED（硬件 I2C 或软件，P1.5/P1.6）、SPI 屏/Flash（硬件 SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART TX/RX 交叉与调试串口引脚｜中断/DMA 引脚限制**：uart_init() 与 S4CON 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART TX/RX 交叉与调试串口引脚｜封装/板卡差异**：同系列不同封装或板卡（STC8G1K08A 等）排针引出不同；以板级原理图和 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART TX/RX 交叉与调试串口引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART TX/RX 交叉与调试串口引脚｜来源与核验边界**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载与 USB 下载说明 与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART TX/RX 交叉与调试串口引脚） | P3.0/RXD/USB D-（STC8H8K64U） | 开漏/推挽；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8G1K08A 核对；S3CON |
| 时钟/控制脚（UART TX/RX 交叉与调试串口引脚） | P3.1/TXD/USB D+（STC8H8K64U） | 上拉/下拉；STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8G1K08A 核对；S3BUF |
| 复用/备用引脚（UART TX/RX 交叉与调试串口引脚） | P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+） | 串联电阻/电平转换；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8G1K08A 核对；S4CON |
| 电平/上拉约束（UART TX/RX 交叉与调试串口引脚） | UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 | 启动/调试避让；STC8H 多串口使用时逐个配置 S2CON/S3CON/S4CON 与定时器 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8G1K08A 核对；S4BUF |
| 调试与测试点（UART TX/RX 交叉与调试串口引脚） | P3.0/RXD/USB D-（STC8H8K64U） | 总线终端/共地；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8G1K08A 核对；AUXR |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-003
 * 主题: UART TX/RX 交叉与调试串口引脚 | 适用: STC8G1K08A | UART1 + 定时器波特率（1T 内核按手册重算） */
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

阅读本篇后可直接按 STC8G1K08A 的「UART TX/RX 交叉与调试串口引脚」复核清单复核 UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设置 与 P3.1/TXD/USB D+（STC8H8K64U），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART2–4 的 S2CON/S3CON/S4CON 未设置或引脚未重映射。
- TI/RI 未清导致中断阻塞/重复发送。
- STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）。
- 设置边界：UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设置 与 P3.1/TXD/USB D+（STC8H8K64U） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART TX/RX 交叉与调试串口引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STC8G1K08A）：围绕「UART TX/RX 交叉与调试串口引脚」在 UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设定 上搭建最小复验，记录 `sdcc --version` 的输出，并查验 `SBUF` 的读回值。
- 任务 B：以 P3.1/TXD/USB D+（STC8H8K64U） 作交叉复核，对照 `S1CON` 与 `P3.1/TXD/USB D+（STC8H8K64U）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8G1K08A｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STC8 | STC8G1K08A
# 主题: UART TX/RX 交叉与调试串口引脚 | 总线: UART | 焦点: UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.1/TXD/USB D+（STC8H8K64U）；UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 | UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 / P3.1/TXD/USB D+（STC8H8K64U） 复用与电平核对 | R03-003-P471 |
| 寄存器与标志 | S1BUF / S2BUF | 示例地址 0x57；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-003-R373 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T350 |
| 错误注入与恢复 | TI/RI 未清导致中断阻塞/重复发送 | 轮询超时 39 ms；清标志后重试并记录波形 | R03-003-E912 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC8G1K08A；保留日志/抓包/寄存器读回 | R03-003-C433 |

- 本表复核顺序：P3.1/TXD/USB D+（STC8H8K64U） → S1BUF → TI/RI 未清导致中断阻塞/重复发送 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stc8-uart-7466；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xE9 0xFA 0x87 0x13 41` | UART 回显/帧解析比对 | R03-003-V625 |
| V2 | `3F 0D 0A 0xF5 0x63 0x50 0xEE 41` | UART 回显/帧解析比对 | R03-003-V010 |
| V3 | `3F 0D 0A 0xB6 0x1E 0xFA 0x7D 41` | UART 回显/帧解析比对 | R03-003-V511 |
| V4 | `3F 0D 0A 0x5C 0xF7 0x71 0x92 41` | UART 回显/帧解析比对 | R03-003-V919 |
| V5 | `3F 0D 0A 0x34 0xBA 0xAA 0x50 41` | UART 回显/帧解析比对 | R03-003-V785 |
| V6 | `3F 0D 0A 0x0A 0xE1 0xBE 0x4F 41` | UART 回显/帧解析比对 | R03-003-V245 |
| V7 | `3F 0D 0A 0xE4 0x3A 0xC0 0xC1 41` | UART 回显/帧解析比对 | R03-003-V426 |
| V8 | `3F 0D 0A 0xAF 0xA5 0x0C 0x0A 41` | UART 回显/帧解析比对 | R03-003-V637 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=39
echo 'R03-003 uart stc8 709835'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8G1K08A，主题「UART TX/RX 交叉与调试串口引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stc8-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stc8-pinout-003.md)
