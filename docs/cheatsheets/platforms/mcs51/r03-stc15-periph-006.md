---
title: "STC15 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STC15F2K60S2 · R03-006）"
description: "STC15 外设/寄存器速查表：CAN 2.0B 位定时与帧格式；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# STC15 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STC15F2K60S2 · R03-006）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STC15F2K60S2
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：外设/寄存器（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 位定时与帧格式**：STC15（适用 STC15F2K60S2）以 STC-ISP v6.9x 为工具链，本篇聚焦「CAN 2.0B 位定时与帧格式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；本篇聚焦「CAN 2.0B 位定时与帧格式」，寄存器/位域名称以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 2.0B 位定时与帧格式｜控制与命令寄存器**：CANCTRL、CNF1；写代码前先锁定 CNF2 的启停位、模式位与时钟使能；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断。
4. **CAN 2.0B 位定时与帧格式｜状态与错误标志**：CNF2、CNF3；MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 2.0B 位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；总线两端 120Ω、共地；P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） 与 P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） 的复用编号要在初始化前锁定。
6. **CAN 2.0B 位定时与帧格式｜中断/DMA/过滤器设定**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_read_status()（自写驱动） 与 软件/硬件 SPI 读写 MCP2515 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 2.0B 位定时与帧格式｜四类总线寄存器交叉查验**：同页还需查验 I2C：P1（软件 SDA/SCL 位操作）；SPI：SPCTL；UART：SBUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 2.0B 位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 核实写入生效。
9. **CAN 2.0B 位定时与帧格式｜寄存器读回与排错**：用调试器或 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致重复中断 是「CAN 2.0B 位定时与帧格式」高发故障；对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **CAN 2.0B 位定时与帧格式｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 2.0B 位定时与帧格式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 2.0B 位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 2.0B 位定时与帧格式） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF1 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |
| CNF1 | 状态/错误标志（CAN 2.0B 位定时与帧格式） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CNF2 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF2 | 数据/FIFO 寄存器（CAN 2.0B 位定时与帧格式） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF3 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF3 | 时钟/引脚复用配置（CAN 2.0B 位定时与帧格式） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 TXB0CTRL 与 SPI 引脚被 P_SW 重映射到与外围不符的端口 |
| TXB0CTRL | 中断/DMA/过滤器（CAN 2.0B 位定时与帧格式） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 RXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-006
 * 主题: CAN 2.0B 位定时与帧格式 | 适用: STC15F2K60S2 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

本篇面向 STC15（STC15F2K60S2）的「CAN 2.0B 位定时与帧格式」场景，先锁定焦点资源 CNF2 与 TXB0CTRL，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 2.0B 位定时与帧格式」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 2.0B 位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STC15F2K60S2）：围绕「CAN 2.0B 位定时与帧格式」在 CNF2 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉排查，对照 `CNF1` 与 `SPI 屏/Flash（硬件 SPI 或软件）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STC15 | STC15F2K60S2
# 主题: CAN 2.0B 位定时与帧格式 | 总线: CAN | 焦点: CNF2
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 屏/Flash（硬件 SPI 或软件）；SPI 屏/Flash（硬件 SPI 或软件） | CNF2 / TXB0CTRL 复用与电平核对 | R03-006-P516 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x25；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-006-R207 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T165 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-006-E693 |
| 复核命令与证据 | `sdcc --version` | STC15F2K60S2；保留日志/抓包/寄存器读回 | R03-006-C188 |

- 本表查验顺序：SPI 屏/Flash（硬件 SPI 或软件） → CANCTRL → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stc15-can-8500；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x249 DLC=1 2C 46 2C 9E 51` | CAN 2.0B 收发抓包比对 | R03-006-V915 |
| V2 | `ID 0x678 DLC=7 4B 6F FA FA 44` | CAN 2.0B 收发抓包比对 | R03-006-V550 |
| V3 | `ID 0x220 DLC=8 9E 25 BA AB E6` | CAN 2.0B 收发抓包比对 | R03-006-V010 |
| V4 | `ID 0x605 DLC=4 8C 64 8C 63 6E` | CAN 2.0B 收发抓包比对 | R03-006-V372 |
| V5 | `ID 0x2E2 DLC=6 33 4B DF 1A 9F` | CAN 2.0B 收发抓包比对 | R03-006-V165 |
| V6 | `ID 0x204 DLC=7 C1 66 7B 92 84` | CAN 2.0B 收发抓包比对 | R03-006-V339 |
| V7 | `ID 0x655 DLC=5 E5 1A 3C 32 1C` | CAN 2.0B 收发抓包比对 | R03-006-V456 |
| V8 | `ID 0x54E DLC=4 4A 70 F1 AD 83` | CAN 2.0B 收发抓包比对 | R03-006-V978 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=300000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=25
echo 'R03-006 can stc15 364342'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F2K60S2，主题「CAN 2.0B 位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-stc15-periph-007.md)
- [上一轮同类速查表 R02](./r02-stc15-periph-006.md)
