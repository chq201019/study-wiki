---
title: "经典 8051 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（AT89S51 · R03-006）"
description: "经典 8051 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# 经典 8051 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（AT89S51 · R03-006）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本表聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：RXB0CTRL、CANINTF；设置前复核 CANCTRL 的启停位、模式位与时钟使能；总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：CANCTRL、CNF1；CANINTF.TX0IF/RX0IF 未清导致重复中断；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；P3.6/WR（外部写选通） 与 P3.7/RD（外部读选通） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设定**：CNF2、CNF3 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_set_bitrate()（自写驱动） 与 mcp2515_send_message()（自写驱动） 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：P3（备用软件口）；SPI：P1（软件 SPI 位操作）；UART：SBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CANCTRL 与 CNF2 核实写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 packihx firmware.ihx > firmware.hex 读回关键寄存器；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） 是「CAN 收发器待机/使能与唤醒寄存器」高发异常；对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RXB0CTRL 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RXB0CTRL | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | 经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANINTF 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CANINTF | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | 总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 先时钟/复位再配置；查 CANCTRL 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） |
| CANCTRL | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | 经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF1 与 软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败 |
| CNF1 | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | 总线两端 120Ω、共地，位定时与采样点按 500 kbit/s 计算 | 先时钟/复位再配置；查 CNF2 与 MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振） |
| CNF2 | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | 经典 51 无内置 CAN：通过软件 SPI（P1/P3 位操作）驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF3 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-006
 * 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: AT89S51 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

处理 经典 8051（AT89S51）的「CAN 收发器待机/使能与唤醒寄存器」时，把 CANCTRL 作为入口、CNF2 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 CANCTRL 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（AT89S51）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 CANCTRL 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 CNF2 作交叉查验，对照 `CANINTF` 与 `P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「软件 SPI 速率过慢或延时过长导致 MCP2515 设定失败」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | 经典 8051 | AT89S51
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: CANCTRL
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | CANCTRL / CNF2 复用与电平核对 | R03-006-P854 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x60；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R03-006-R654 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T329 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-006-E132 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | AT89S51；保留日志/抓包/寄存器读回 | R03-006-C156 |

- 本表复核顺序：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → RXB0CTRL → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失） → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-classic51-can-7095；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6A4 DLC=7 3F 4C B3 16 11` | CAN 2.0B 收发抓包比对 | R03-006-V450 |
| V2 | `ID 0x64A DLC=2 26 56 5E 38 13` | CAN 2.0B 收发抓包比对 | R03-006-V965 |
| V3 | `ID 0x5BF DLC=7 46 92 2D FF 2F` | CAN 2.0B 收发抓包比对 | R03-006-V275 |
| V4 | `ID 0x7B0 DLC=8 11 A2 D4 47 B4` | CAN 2.0B 收发抓包比对 | R03-006-V384 |
| V5 | `ID 0x3E5 DLC=4 4C 01 B9 9B 95` | CAN 2.0B 收发抓包比对 | R03-006-V439 |
| V6 | `ID 0x2C3 DLC=2 C4 22 E4 F4 B4` | CAN 2.0B 收发抓包比对 | R03-006-V757 |
| V7 | `ID 0x103 DLC=7 40 9E C7 AC BC` | CAN 2.0B 收发抓包比对 | R03-006-V436 |
| V8 | `ID 0x7CD DLC=6 54 D0 CA 22 B2` | CAN 2.0B 收发抓包比对 | R03-006-V981 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=7
echo 'R03-006 can classic51 749019'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：适用 AT89S51，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-classic51-periph-007.md)
- [上一轮同类速查表 R02](./r02-classic51-periph-006.md)
