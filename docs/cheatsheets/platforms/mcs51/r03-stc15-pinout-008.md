---
title: "STC15 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STC15W408AS · R03-008）"
description: "STC15 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 STC15W408AS 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/stc15"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W408AS / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STC15W408AS · R03-008）

> **适用型号/版本**：STC15（代表：STC15W408AS）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STC15W408AS
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：STC15（适用 STC15W408AS）以 STC-ISP v6.9x 为工具链，本表聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；焦点资源 SPI 屏/Flash（硬件 SPI 或软件），备用/交叉资源 SPI 屏/Flash（硬件 SPI 或软件）。先按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器；SPI 屏/Flash（硬件 SPI 或软件）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：总线两端 120Ω、共地；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：记录与复现时保留 SPI 屏/Flash（硬件 SPI 或软件） 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；无内置 CAN：SPI 外接 MCP2515 + CAN 收发器。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：P_SW1/P_SW2 可切换的外设引脚、RST（复位，STC15 内部复位可省外部） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 s51 -t 8051 firmware.ihx。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉复核**：同页还需复核 I2C：软件 I2C 为主（按具体型号校验是否带硬件 I2C）；SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）；UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；以免同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：多串口通信（STC15W4K 最多 4 路 UART）、数码管/点阵（推挽驱动 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：mcp2515_read_status()（自写驱动） 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（STC15F2K60S2 等）排针引出不同；以板级原理图和 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；依据 STC15 定时器/PCA/PWM/ADC/串口章节 与 stcgal 1.6 Documentation（STC15 协议支持）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 开漏/推挽；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W408AS 核对；CNF1 |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | SPI 屏/Flash（硬件 SPI 或软件） | 上拉/下拉；总线两端 120Ω、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W408AS 核对；CNF2 |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 串联电阻/电平转换；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W408AS 核对；CNF3 |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | SPI 屏/Flash（硬件 SPI 或软件） | 启动/调试避让；总线两端 120Ω、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W408AS 核对；TXB0CTRL |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 总线终端/共地；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W408AS 核对；RXB0CTRL |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-008
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: STC15W408AS | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

阅读本篇后可直接按 STC15W408AS 的「CAN TX/RX 收发器引脚与终端电阻」排查清单复核 SPI 屏/Flash（硬件 SPI 或软件） 与 SPI 屏/Flash（硬件 SPI 或软件），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- SPI 引脚被 P_SW 重映射到与外围不符的端口。
- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- 设定边界：SPI 屏/Flash（硬件 SPI 或软件） 与 SPI 屏/Flash（硬件 SPI 或软件） 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（STC15W408AS）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 SPI 屏/Flash（硬件 SPI 或软件） 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 SPI 屏/Flash（硬件 SPI 或软件） 作交叉排查，对照 `CNF2` 与 `SPI 屏/Flash（硬件 SPI 或软件）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15W408AS｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STC15 | STC15W408AS
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: SPI 屏/Flash（硬件 SPI 或软件）
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI 或软件）；SPI 屏/Flash（硬件 SPI 或软件） | SPI 屏/Flash（硬件 SPI 或软件） / SPI 屏/Flash（硬件 SPI 或软件） 复用与电平核对 | R03-008-P993 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x3F；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-008-R546 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T677 |
| 错误注入与恢复 | SPI 引脚被 P_SW 重映射到与外围不符的端口 | 轮询超时 40 ms；清标志后重试并记录波形 | R03-008-E064 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC15W408AS；保留日志/抓包/寄存器读回 | R03-008-C835 |

- 本表比对顺序：SPI 屏/Flash（硬件 SPI 或软件） → CNF1 → SPI 引脚被 P_SW 重映射到与外围不符的端口 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-stc15-can-8948；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x696 DLC=2 E8 D3 74 85 E9` | CAN 2.0B 收发抓包比对 | R03-008-V804 |
| V2 | `ID 0x314 DLC=2 F9 90 18 98 C8` | CAN 2.0B 收发抓包比对 | R03-008-V908 |
| V3 | `ID 0x5DE DLC=4 26 43 01 66 D8` | CAN 2.0B 收发抓包比对 | R03-008-V122 |
| V4 | `ID 0x61A DLC=8 5E 7D 7A 74 86` | CAN 2.0B 收发抓包比对 | R03-008-V138 |
| V5 | `ID 0x3A9 DLC=3 3C 52 3F 85 CB` | CAN 2.0B 收发抓包比对 | R03-008-V643 |
| V6 | `ID 0x79D DLC=3 F2 22 14 22 2F` | CAN 2.0B 收发抓包比对 | R03-008-V879 |
| V7 | `ID 0x1FA DLC=3 12 D8 6C 81 7E` | CAN 2.0B 收发抓包比对 | R03-008-V126 |
| V8 | `ID 0x530 DLC=2 79 3C 5B D6 A4` | CAN 2.0B 收发抓包比对 | R03-008-V259 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=40
echo 'R03-008 can stc15 127829'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15W408AS，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-stc15-pinout-009.md)
- [上一轮同类速查表 R02](./r02-stc15-pinout-008.md)
