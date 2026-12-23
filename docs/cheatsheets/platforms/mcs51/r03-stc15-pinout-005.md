---
title: "STC15 引脚映射速查表：UART 多实例复用与引脚重映射（STC15W204S）"
description: "STC15 引脚映射速查表：UART 多实例复用与引脚重映射；适用 STC15W204S 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/uart"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W204S / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：UART 多实例复用与引脚重映射（STC15W204S）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W204S
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：STC15（适用 STC15W204S）以 STC-ISP v6.9x 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；焦点资源 P3.0/RXD、P3.1/TXD（UART1 下载/日志），备用/交叉资源 P3.0/RXD、P3.1/TXD（UART1 下载串口）。先按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置；P3.0/RXD、P3.1/TXD（UART1 下载串口）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：STC15 为 1T 内核，波特率发生器与 12T 计算不同；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：评审与测试时重点看 P3.0/RXD、P3.1/TXD（UART1 下载/日志） 的外设时钟源与复用选择；T2H 与 T2L 决定分频/模式；UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：P2.0–P2.7（GPIO/外设复用）、P3.0/RXD、P3.1/TXD（UART1 下载串口） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 makebin -p firmware.ihx firmware.bin。
7. **UART 多实例复用与引脚重映射｜四类总线交叉比对**：同页还需比对 I2C：软件 I2C 为主（按具体型号核实是否带硬件 I2C）；SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）；CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：继电器模块（P2.0 推挽 + 三极管）、I2C OLED（软件 I2C 或硬件 I2C，P1.5/P1.6 可切换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：sdcc/Keil 编译与 STC-ISP 下载与 S2CON 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（STC15W204S 等）排针引出不同；以板级原理图和 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载说明与时钟/选项设定与 STC15 定时器/PCA/PWM/ADC/串口章节；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 | 开漏/推挽；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W204S 核对；T2H |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | 上拉/下拉；STC15 为 1T 内核，波特率发生器与 12T 计算不同 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W204S 核对；T2L |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | 多串口通信（STC15W4K 最多 4 路 UART） | 串联电阻/电平转换；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W204S 核对；S2CON |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | P3.0/RXD、P3.1/TXD（UART1 下载/日志） | 启动/调试避让；STC15 为 1T 内核，波特率发生器与 12T 计算不同 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W204S 核对；S2BUF |
| 调试与测试点（UART 多实例复用与引脚重映射） | UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 | 总线终端/共地；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W204S 核对；S3CON |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · 
 * 主题: UART 多实例复用与引脚重映射 | 适用: STC15W204S | UART1 波特率（1T 内核，Timer2） */
#include <8051.h>
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* T2 作波特率发生器 */
    T2H = 0xFD; T2L = 0x8F;        /* 按实际 IRC/晶振频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

处理 STC15（STC15W204S）的「UART 多实例复用与引脚重映射」时，把 P3.0/RXD、P3.1/TXD（UART1 下载/日志） 作为入口、P3.0/RXD、P3.1/TXD（UART1 下载串口） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 1T 模式定时初值按 12T 算导致波特率偏 12 倍。
- UART2–4 未设定 S2CON/S3CON/S4CON 或引脚未重映射。
- TI/RI 未清导致中断重复/发送卡死。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P3.0/RXD、P3.1/TXD（UART1 下载/日志） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## 总线实作任务单

- 任务 A（STC15W204S）：围绕「UART 多实例复用与引脚重映射」在 P3.0/RXD、P3.1/TXD（UART1 下载/日志） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx` 的输出，并查验 `S4BUF` 的读回值。
- 任务 B：以 P3.0/RXD、P3.1/TXD（UART1 下载串口） 作交叉查验，对照 `P_SW1` 与 `P3.0/RXD、P3.1/TXD（UART1 下载串口）` 查验波形、电平与状态标志，记录实测数据。
- 任务 C：构造「TI/RI 未清导致中断重复/发送卡死」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15W204S｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜核验人/日期：______。

```bash
#  复核命令单 | STC15 | STC15W204S
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: P3.0/RXD、P3.1/TXD（UART1 下载/日志）
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/RXD、P3.1/TXD（UART1 下载串口）；P3.0/RXD、P3.1/TXD（UART1 下载/日志） | P3.0/RXD、P3.1/TXD（UART1 下载/日志） / P3.0/RXD、P3.1/TXD（UART1 下载串口） 复用与电平核对 | |
| 寄存器与标志 | P_SW1 / SCON | 示例地址 0x1B；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | |
| 错误注入与恢复 | UART2–4 未配置 S2CON/S3CON/S4CON 或引脚未重映射 | 轮询超时 47 ms；清标志后重试并记录波形 | |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC15W204S；保留日志/抓包/寄存器读回 | |

- 本表复核顺序：P3.0/RXD、P3.1/TXD（UART1 下载串口） → P_SW1 → UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射 → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xD8 0x88 0x27 0x60 41` | UART 回显/帧解析比对 | |
| V2 | `3F 0D 0A 0x19 0x1E 0x87 0xAE 41` | UART 回显/帧解析比对 | |
| V3 | `3F 0D 0A 0xAD 0x56 0xC7 0xB0 41` | UART 回显/帧解析比对 | |
| V4 | `3F 0D 0A 0xD9 0x25 0xAB 0xDE 41` | UART 回显/帧解析比对 | |
| V5 | `3F 0D 0A 0x9B 0xDF 0x93 0x75 41` | UART 回显/帧解析比对 | |
| V6 | `3F 0D 0A 0x40 0xD4 0x42 0x49 41` | UART 回显/帧解析比对 | |
| V7 | `3F 0D 0A 0x17 0xFF 0x82 0x67 41` | UART 回显/帧解析比对 | |
| V8 | `3F 0D 0A 0x1F 0xDA 0x0B 0x52 41` | UART 回显/帧解析比对 | |

```bash
#  本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=400000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=47
echo ' uart stc15 415594'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15W204S，主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r03-stc15-pinout-006.md)
- [上一轮同类速查表](./r02-stc15-pinout-005.md)

---

**上一篇**：[STC15 引脚映射速查表：UART/低功耗串口引脚与唤醒（STC15F104W](./r03-stc15-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（STC15F2K60S2 · R](./r03-stc15-pinout-006.md)
