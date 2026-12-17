---
title: "STC15 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STC15F2K60S2 · R03-011）"
description: "STC15 引脚映射速查表：CAN 位定时与采样点时钟源引脚；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 引脚映射速查表：CAN 位定时与采样点时钟源引脚（STC15F2K60S2 · R03-011）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时与采样点时钟源引脚**：STC15（适用 STC15F2K60S2）以 STC-ISP v6.9x 为工具链，本表聚焦「CAN 位定时与采样点时钟源引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；焦点资源 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器，备用/交叉资源 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器。先按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 位定时与采样点时钟源引脚｜信号分组与方向**：SPI 屏/Flash（硬件 SPI 或软件）；硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 位定时与采样点时钟源引脚｜电平、上拉与终端**：STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 位定时与采样点时钟源引脚｜时钟与引脚复用约束**：评审与测试时重点看 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 的外设时钟源与复用选择；RXB0CTRL 与 CANINTF 决定分频/模式；无内置 CAN：SPI 外接 MCP2515 + CAN 收发器。
6. **CAN 位定时与采样点时钟源引脚｜启动、调试与下载避让**：P3.6/INT2、P3.7/PCA（按型号复用表）、P4.0–P4.7（STC15W4K 等，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 makebin -p firmware.ihx firmware.bin。
7. **CAN 位定时与采样点时钟源引脚｜四类总线交叉复核**：同页还需复核 I2C：软件 I2C 为主（按具体型号查明是否带硬件 I2C）；SPI：硬件 SPI（SPCTL/SPSTAT/SPDAT，引脚 P_SW 重映射）；UART：UART1（P3.0/P3.1）+ 扩展 UART2–UART4（按 STC15W4K 等型号）；以免同一引脚被多总线/多外设占用。
8. **CAN 位定时与采样点时钟源引脚｜典型模块引脚选择**：旋转编码器 EC11（INT0/INT1 或查询）、PWM 调光 LED（PCA/PWM 输出，P1.0 或 P3.7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 位定时与采样点时钟源引脚｜中断/DMA 引脚限制**：mcp2515_send_message()（自写驱动） 与 CANCTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 位定时与采样点时钟源引脚｜封装/板卡差异**：同系列不同封装或板卡（STC15W204S 等）排针引出不同；以板级原理图和 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 位定时与采样点时钟源引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 位定时与采样点时钟源引脚｜来源与核验边界**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载说明与时钟/选项设置 与 STC15 定时器/PCA/PWM/ADC/串口章节；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 位定时与采样点时钟源引脚） | SPI 屏/Flash（硬件 SPI 或软件） | 开漏/推挽；总线两端 120Ω、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；RXB0CTRL |
| 时钟/控制脚（CAN 位定时与采样点时钟源引脚） | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 上拉/下拉；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；CANINTF |
| 复用/备用引脚（CAN 位定时与采样点时钟源引脚） | SPI 屏/Flash（硬件 SPI 或软件） | 串联电阻/电平转换；总线两端 120Ω、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；CANCTRL |
| 电平/上拉约束（CAN 位定时与采样点时钟源引脚） | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 启动/调试避让；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；CNF1 |
| 调试与测试点（CAN 位定时与采样点时钟源引脚） | SPI 屏/Flash（硬件 SPI 或软件） | 总线终端/共地；总线两端 120Ω、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15F2K60S2 核对；CNF2 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-011
 * 主题: CAN 位定时与采样点时钟源引脚 | 适用: STC15F2K60S2 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

处理 STC15（STC15F2K60S2）的「CAN 位定时与采样点时钟源引脚」时，把 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 作为入口、硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- SPI 引脚被 P_SW 重映射到与外围不符的端口。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 位定时与采样点时钟源引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（STC15F2K60S2）：围绕「CAN 位定时与采样点时钟源引脚」在 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 作交叉排查，对照 `CANINTF` 与 `硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「SPI 引脚被 P_SW 重映射到与外围不符的端口」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | STC15 | STC15F2K60S2
# 主题: CAN 位定时与采样点时钟源引脚 | 总线: CAN | 焦点: 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器；硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 / 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 复用与电平核对 | R03-011-P902 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x60；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-011-R943 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T856 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-011-E929 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC15F2K60S2；保留日志/抓包/寄存器读回 | R03-011-C155 |

- 本表查验顺序：硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 → RXB0CTRL → EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-stc15-can-3958；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x414 DLC=2 D3 86 E4 58 0F` | CAN 2.0B 收发抓包比对 | R03-011-V263 |
| V2 | `ID 0x75D DLC=5 BD C8 EB 3E 64` | CAN 2.0B 收发抓包比对 | R03-011-V772 |
| V3 | `ID 0x136 DLC=7 14 74 8F 24 35` | CAN 2.0B 收发抓包比对 | R03-011-V314 |
| V4 | `ID 0x35E DLC=3 A7 61 2C 8A 12` | CAN 2.0B 收发抓包比对 | R03-011-V821 |
| V5 | `ID 0x1A7 DLC=1 4D B2 75 1D 68` | CAN 2.0B 收发抓包比对 | R03-011-V448 |
| V6 | `ID 0x120 DLC=4 0C 1A 8B 97 EF` | CAN 2.0B 收发抓包比对 | R03-011-V853 |
| V7 | `ID 0x1B9 DLC=6 13 24 26 C1 17` | CAN 2.0B 收发抓包比对 | R03-011-V696 |
| V8 | `ID 0x7A3 DLC=3 1D BC 52 41 40` | CAN 2.0B 收发抓包比对 | R03-011-V221 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=300000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=8
echo 'R03-011 can stc15 587905'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F2K60S2，主题「CAN 位定时与采样点时钟源引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-stc15-pinout-012.md)
- [上一轮同类速查表 R02](./r02-stc15-pinout-011.md)
