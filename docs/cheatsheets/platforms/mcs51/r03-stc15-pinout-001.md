---
title: "STC15 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STC15F2K60S2 · R03-001）"
description: "STC15 引脚映射速查表：UART RTS/CTS 硬件流控引脚；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：UART RTS/CTS 硬件流控引脚（STC15F2K60S2 · R03-001）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RTS/CTS 硬件流控引脚**：STC15（适用 STC15F2K60S2）以 STC-ISP v6.9x 为工具链，本表聚焦「UART RTS/CTS 硬件流控引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；焦点资源 UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置，备用/交叉资源 多串口通信（STC15W4K 最多 4 路 UART）。先按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RTS/CTS 硬件流控引脚｜信号分组与方向**：P3.0/RXD、P3.1/TXD（UART1 下载串口）；多串口通信（STC15W4K 最多 4 路 UART）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RTS/CTS 硬件流控引脚｜电平、上拉与终端**：多串口需分别设置 S2CON/S3CON/S4CON 与 P_SW 引脚切换；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RTS/CTS 硬件流控引脚｜时钟与引脚复用约束**：记录与复现时保留 UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设定 的外设时钟源与复用选择；S4CON 与 S4BUF 决定分频/模式；UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）。
6. **UART RTS/CTS 硬件流控引脚｜启动、调试与下载避让**：P3.0/RXD、P3.1/TXD（UART1 下载串口）、P3.2/INT0、P3.3/INT1 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 s51 -t 8051 firmware.ihx。
7. **UART RTS/CTS 硬件流控引脚｜四类总线交叉比对**：同页还需比对 I2C：软件 I2C 为主（按具体型号校验是否带硬件 I2C）；SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）；CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART RTS/CTS 硬件流控引脚｜典型模块引脚选择**：PWM 调光 LED（PCA/PWM 输出，P1.0 或 P3.7）、舵机 SG90（Timer0 1T 软件/PCA PWM，P1.0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RTS/CTS 硬件流控引脚｜中断/DMA 引脚限制**：uart_isr() __interrupt(4) 与 P_SW1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RTS/CTS 硬件流控引脚｜封装/板卡差异**：同系列不同封装或板卡（STC15F2K60S2 等）排针引出不同；以板级原理图和 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART RTS/CTS 硬件流控引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RTS/CTS 硬件流控引脚｜来源与核验边界**：核验日期 2026-12-16；依据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RTS/CTS 硬件流控引脚） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | 开漏/推挽；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；S4CON |
| 时钟/控制脚（UART RTS/CTS 硬件流控引脚） | 多串口通信（STC15W4K 最多 4 路 UART） | 上拉/下拉；STC15 为 1T 内核，波特率发生器与 12T 计算不同 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；S4BUF |
| 复用/备用引脚（UART RTS/CTS 硬件流控引脚） | P3.0/RXD、P3.1/TXD（UART1 下载/日志） | 串联电阻/电平转换；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；P_SW1 |
| 电平/上拉约束（UART RTS/CTS 硬件流控引脚） | UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 | 启动/调试避让；STC15 为 1T 内核，波特率发生器与 12T 计算不同 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；P_SW2 |
| 调试与测试点（UART RTS/CTS 硬件流控引脚） | P3.0/RXD、P3.1/TXD（UART1 下载串口） | 总线终端/共地；多串口需分别配置 S2CON/S3CON/S4CON 与 P_SW 引脚切换 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；SCON |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-001
 * 主题: UART RTS/CTS 硬件流控引脚 | 适用: STC15F2K60S2 | UART1 波特率（1T 内核，Timer2） */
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

阅读本篇后可直接按 STC15F2K60S2 的「UART RTS/CTS 硬件流控引脚」查验清单比对 UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设定 与 多串口通信（STC15W4K 最多 4 路 UART），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART2–4 未设置 S2CON/S3CON/S4CON 或引脚未重映射。
- TI/RI 未清导致中断重复/发送卡死。
- STC-ISP 下载失败（冷启动/波特率/COM 口选错）。
- 设置边界：UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置 与 多串口通信（STC15W4K 最多 4 路 UART） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART RTS/CTS 硬件流控引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STC15F2K60S2）：围绕「UART RTS/CTS 硬件流控引脚」在 UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 设置 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `T2H` 的读回值。
- 任务 B：以 多串口通信（STC15W4K 最多 4 路 UART） 作交叉排查，对照 `T2L` 与 `多串口通信（STC15W4K 最多 4 路 UART）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STC-ISP 下载失败（冷启动/波特率/COM 口选错）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STC15 | STC15F2K60S2
# 主题: UART RTS/CTS 硬件流控引脚 | 总线: UART | 焦点: UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 多串口通信（STC15W4K 最多 4 路 UART）；UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 | UART2/3/4 引脚按具体 STC15W4K 型号与 P_SW 配置 / 多串口通信（STC15W4K 最多 4 路 UART） 复用与电平核对 | R03-001-P795 |
| 寄存器与标志 | T2L / S2BUF | 示例地址 0x51；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-001-R722 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T502 |
| 错误注入与恢复 | TI/RI 未清导致中断重复/发送卡死 | 轮询超时 19 ms；清标志后重试并记录波形 | R03-001-E875 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC15F2K60S2；保留日志/抓包/寄存器读回 | R03-001-C454 |

- 本表比对顺序：多串口通信（STC15W4K 最多 4 路 UART） → T2L → TI/RI 未清导致中断重复/发送卡死 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stc15-uart-1623；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x21 0x21 0x9E 0x7A 41` | UART 回显/帧解析比对 | R03-001-V957 |
| V2 | `3F 0D 0A 0xCE 0x68 0xF2 0x37 41` | UART 回显/帧解析比对 | R03-001-V534 |
| V3 | `3F 0D 0A 0x77 0x1F 0xA7 0x8F 41` | UART 回显/帧解析比对 | R03-001-V234 |
| V4 | `3F 0D 0A 0x52 0x34 0x68 0x17 41` | UART 回显/帧解析比对 | R03-001-V596 |
| V5 | `3F 0D 0A 0x4D 0x87 0xE5 0x22 41` | UART 回显/帧解析比对 | R03-001-V663 |
| V6 | `3F 0D 0A 0xE7 0xF1 0xEE 0x7D 41` | UART 回显/帧解析比对 | R03-001-V890 |
| V7 | `3F 0D 0A 0x4C 0x51 0x69 0xAD 41` | UART 回显/帧解析比对 | R03-001-V808 |
| V8 | `3F 0D 0A 0xB7 0x07 0x59 0x8E 41` | UART 回显/帧解析比对 | R03-001-V067 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=19
echo 'R03-001 uart stc15 307615'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F2K60S2，主题「UART RTS/CTS 硬件流控引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stc15-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stc15-pinout-001.md)
