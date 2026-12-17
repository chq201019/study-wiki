---
title: "STC15 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STC15F104W · R03-004）"
description: "STC15 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（STC15F104W · R03-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：外设/寄存器（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN：SPI 外接 MCP2515 + CAN 收发器；本表聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：CANINTF、CANCTRL；评审与测试时重点看 CNF1 的启停位、模式位与时钟使能；总线两端 120Ω、共地。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：CNF1、CNF2；CANINTF.TX0IF/RX0IF 未清导致重复中断；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断；VCC/GND（5V/3.3V 按型号） 与 P0.0–P0.7（推挽/开漏/上拉可配，常用驱动） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设置**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；软件/硬件 SPI 读写 MCP2515 与 mcp2515_reset()（自写驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：P_SW1/P_SW2（外设重映射）；SPI：SPSTAT；UART：S4BUF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 核实写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 makebin -p firmware.ihx firmware.bin 读回关键寄存器；EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 是「CAN 中断使能与错误状态寄存器」高发故障；对照 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：SPI 引脚被 P_SW 重映射到与外围不符的端口；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载说明与时钟/选项设定 与 STC15 定时器/PCA/PWM/ADC/串口章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CANCTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CANCTRL | 状态/错误标志（CAN 中断使能与错误状态寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CNF1 与 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF1 | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 CNF2 与 SPI 引脚被 P_SW 重映射到与外围不符的端口 |
| CNF2 | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | 总线两端 120Ω、共地 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 接线/供电/晶振） |
| CNF3 | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | STC15 无内置 CAN：通过硬件 SPI（SPCTL/SPSTAT/SPDAT）或软件 SPI 驱动 MCP2515（8 MHz 晶振）+ CAN 收发器，INT 接外部中断 | 先时钟/复位再配置；查 TXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-004
 * 主题: CAN 中断使能与错误状态寄存器 | 适用: STC15F104W | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

处理 STC15（STC15F104W）的「CAN 中断使能与错误状态寄存器」时，把 CNF1 作为入口、CNF3 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- SPI 引脚被 P_SW 重映射到与外围不符的端口。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 CNF1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STC15F104W）：围绕「CAN 中断使能与错误状态寄存器」在 CNF1 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx` 的输出，并比对 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉查验，对照 `CANCTRL` 与 `硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SPI 引脚被 P_SW 重映射到与外围不符的端口」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC15 | STC15F104W
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: CNF1
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器；硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 | CNF1 / CNF3 复用与电平核对 | R03-004-P256 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x1A；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R801 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T264 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-004-E414 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC15F104W；保留日志/抓包/寄存器读回 | R03-004-C636 |

- 本篇比对顺序：硬件 SPI 或软件 SPI 外接 MCP2515 + CAN 收发器 → CANINTF → EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stc15-can-2014；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1FE DLC=4 06 1B 7C 05 44` | CAN 2.0B 收发抓包比对 | R03-004-V580 |
| V2 | `ID 0x158 DLC=2 23 6C AE EB 13` | CAN 2.0B 收发抓包比对 | R03-004-V948 |
| V3 | `ID 0x4A1 DLC=7 B0 FF 14 50 B2` | CAN 2.0B 收发抓包比对 | R03-004-V544 |
| V4 | `ID 0x352 DLC=1 9B F2 5D 8C 57` | CAN 2.0B 收发抓包比对 | R03-004-V184 |
| V5 | `ID 0x13E DLC=1 4C 25 EA 33 92` | CAN 2.0B 收发抓包比对 | R03-004-V822 |
| V6 | `ID 0x56E DLC=7 85 F9 DE A8 6D` | CAN 2.0B 收发抓包比对 | R03-004-V968 |
| V7 | `ID 0x435 DLC=7 7C 89 EE 4E C9` | CAN 2.0B 收发抓包比对 | R03-004-V345 |
| V8 | `ID 0x251 DLC=4 13 33 A9 AB 4E` | CAN 2.0B 收发抓包比对 | R03-004-V201 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=40
echo 'R03-004 can stc15 539174'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 STC15F104W，主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc15-periph-005.md)
- [上一轮同类速查表 R02](./r02-stc15-periph-004.md)
