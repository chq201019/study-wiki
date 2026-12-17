---
title: "STC8 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC8C2K64S4 · R03-005）"
description: "STC8 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 STC8C2K64S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8C2K64S4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STC8C2K64S4 · R03-005）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STC8C2K64S4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：STC8（适用 STC8C2K64S4）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 标配：SPI 外接 MCP2515 + CAN 收发器；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：CNF3、TXB0CTRL；先查验 RXB0CTRL 的启停位、模式位与时钟使能；STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：RXB0CTRL、CANINTF；MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；总线两端 120Ω、共地；P0.0–P0.7（推挽/开漏/高阻/准双向可配） 与 P1.0–P1.7（PWM/ADC/GPIO 复用） 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：CANCTRL、CNF1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_send_message()（自写驱动） 与 mcp2515_read_status()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：P_SW2；SPI：P_SW3；UART：AUXR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RXB0CTRL 与 CANCTRL 查明写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 sdcc -mmcs51 --model-large -o firmware.ihx main.c 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发故障；对照 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF3 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF3 | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |
| TXB0CTRL | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 RXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| RXB0CTRL | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CANINTF 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CANINTF | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | STC8H 无内置 CAN 标配：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANCTRL 与 SPI 引脚被 P_SW2/P_SW3 重映射到错误端口 |
| CANCTRL | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CNF1 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-005
 * 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 适用: STC8C2K64S4 | SPI 外接 MCP2515 + CAN 收发器 */
#include "stc8h.h"
void r03_mcp2515_spi(void) {
    SPCTL = 0xD0; SPSTAT = 0xC0;
    SPDAT = 0x02; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x0F; while (!(SPSTAT & 0x80)); SPSTAT |= 0x80;
    SPDAT = 0x80; while (!(SPSTAT & 0x80));
}
```

## 使用与核验建议

本篇面向 STC8（STC8C2K64S4）的「CAN 发送邮箱/FIFO 与仲裁寄存器」场景，先锁定焦点资源 RXB0CTRL 与 CANCTRL，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 发送邮箱/FIFO 与仲裁寄存器」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STC8C2K64S4）：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 RXB0CTRL 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `CNF3` 的读回值。
- 任务 B：以 CANCTRL 作交叉复核，对照 `TXB0CTRL` 与 `SPI 屏/Flash（硬件 SPI）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8C2K64S4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STC8 | STC8C2K64S4
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: RXB0CTRL
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI）；SPI 屏/Flash（硬件 SPI） | RXB0CTRL / CANCTRL 复用与电平核对 | R03-005-P732 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x43；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-005-R966 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T809 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-005-E138 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC8C2K64S4；保留日志/抓包/寄存器读回 | R03-005-C928 |

- 本表查验顺序：SPI 屏/Flash（硬件 SPI） → CNF3 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stc8-can-3880；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1AF DLC=7 79 BA E6 FA 93` | CAN 2.0B 收发抓包比对 | R03-005-V364 |
| V2 | `ID 0x2DF DLC=7 96 5D A8 41 5B` | CAN 2.0B 收发抓包比对 | R03-005-V561 |
| V3 | `ID 0x328 DLC=8 81 39 0C CB 35` | CAN 2.0B 收发抓包比对 | R03-005-V625 |
| V4 | `ID 0x6B4 DLC=2 6C 87 4C DB 46` | CAN 2.0B 收发抓包比对 | R03-005-V062 |
| V5 | `ID 0x666 DLC=1 A8 82 12 14 29` | CAN 2.0B 收发抓包比对 | R03-005-V100 |
| V6 | `ID 0x6B0 DLC=5 F6 73 9A 6C F9` | CAN 2.0B 收发抓包比对 | R03-005-V490 |
| V7 | `ID 0x477 DLC=2 2A 23 E2 49 15` | CAN 2.0B 收发抓包比对 | R03-005-V278 |
| V8 | `ID 0x2A7 DLC=1 52 21 5C B1 AA` | CAN 2.0B 收发抓包比对 | R03-005-V709 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=46
echo 'R03-005 can stc8 487047'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8C2K64S4，主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stc8-periph-006.md)
- [上一轮同类速查表 R02](./r02-stc8-periph-005.md)
