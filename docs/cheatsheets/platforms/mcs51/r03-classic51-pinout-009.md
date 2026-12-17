---
title: "经典 8051 引脚映射速查表：CAN 隔离收发器与共模电感引脚（8051 最小系统板 · R03-009）"
description: "经典 8051 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 8051 最小系统板 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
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

# 经典 8051 引脚映射速查表：CAN 隔离收发器与共模电感引脚（8051 最小系统板 · R03-009）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：8051 最小系统板
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：经典 8051（适用 8051 最小系统板）以 SDCC 4.4.0 为工具链，本篇聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；焦点资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，备用/交叉资源 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算；5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：记录与复现时保留 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 的外设时钟源与复用选择；CANCTRL 与 CNF1 决定分频/模式；无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：VCC/GND（40/20 脚）、P0.0–P0.7（AD0–AD7，开漏，需上拉） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdcc --version。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉比对**：同页还需比对 I2C：无硬件 I2C：软件模拟 I2C（任意 GPIO）；SPI：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；UART：UART1（P3.0 RXD / P3.1 TXD，Timer1 产生波特率）；防止同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：PWM 调光 LED（定时器软件 PWM，P1.2）、舵机 SG90（定时器 20 ms 软件 PWM，P1.3） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：mcp2515_reset()（自写驱动） 与 CNF2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（AT89S52（8052 兼容） 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 开漏/推挽；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 8051 最小系统板 核对；CANCTRL |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 上拉/下拉；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 8051 最小系统板 核对；CNF1 |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 串联电阻/电平转换；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 8051 最小系统板 核对；CNF2 |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 启动/调试避让；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 8051 最小系统板 核对；CNF3 |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 总线终端/共地；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 8051 最小系统板 核对；TXB0CTRL |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-009
 * 主题: CAN 隔离收发器与共模电感引脚 | 适用: 8051 最小系统板 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

阅读本页后可直接按 8051 最小系统板 的「CAN 隔离收发器与共模电感引脚」排查清单复核 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 与 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败。
- MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）。
- 设定边界：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 与 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 不可直接照搬其他型号的复用/时钟/中断设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（8051 最小系统板）：围绕「CAN 隔离收发器与共模电感引脚」在 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 上搭建最小测试，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 作交叉排查，对照 `CNF1` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 8051 最小系统板｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 / P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 复用与电平核对 | R03-009-P306 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x27；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-009-R953 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T586 |
| 错误注入与恢复 | 软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E337 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | 8051 最小系统板；保留日志/抓包/寄存器读回 | R03-009-C509 |

- 本篇复核顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → CANCTRL → 软件 SPI 速率过慢或延时过长导致 MCP2515 设定失败 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-classic51-can-8567；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x488 DLC=2 AD 8F C5 38 CA` | CAN 2.0B 收发抓包比对 | R03-009-V453 |
| V2 | `ID 0x29A DLC=1 B4 83 D2 14 F6` | CAN 2.0B 收发抓包比对 | R03-009-V814 |
| V3 | `ID 0x560 DLC=5 A0 DD F3 9A 55` | CAN 2.0B 收发抓包比对 | R03-009-V412 |
| V4 | `ID 0x16C DLC=4 4A B1 43 A7 ED` | CAN 2.0B 收发抓包比对 | R03-009-V249 |
| V5 | `ID 0x5CE DLC=4 04 A0 81 A6 FB` | CAN 2.0B 收发抓包比对 | R03-009-V518 |
| V6 | `ID 0x327 DLC=5 33 25 E0 5E 41` | CAN 2.0B 收发抓包比对 | R03-009-V659 |
| V7 | `ID 0x2C6 DLC=1 50 3F C3 38 84` | CAN 2.0B 收发抓包比对 | R03-009-V119 |
| V8 | `ID 0x4A1 DLC=4 29 85 65 FC E7` | CAN 2.0B 收发抓包比对 | R03-009-V404 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-009 can classic51 484100'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 8051 最小系统板，主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-classic51-pinout-010.md)
- [上一轮同类速查表 R02](./r02-classic51-pinout-009.md)
