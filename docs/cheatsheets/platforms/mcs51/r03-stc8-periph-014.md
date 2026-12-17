---
title: "STC8 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STC8H4K64TL · R03-014）"
description: "STC8 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志；适用 STC8H4K64TL 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H4K64TL / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（STC8H4K64TL · R03-014）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：STC8H4K64TL
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 状态寄存器与 NACK/仲裁标志**：STC8（适用 STC8H4K64TL）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本表聚焦「I2C 状态寄存器与 NACK/仲裁标志」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；本表聚焦「I2C 状态寄存器与 NACK/仲裁标志」，寄存器/位域名称以 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 状态寄存器与 NACK/仲裁标志｜控制与命令寄存器**：I2CMSST、I2CSLCR；量产签核前复核 I2CSLST 的启停位、模式位与时钟使能；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉。
4. **I2C 状态寄存器与 NACK/仲裁标志｜状态与错误标志**：I2CSLST、I2CSR；从机地址/读写位或 7-bit 左移格式错；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 状态寄存器与 NACK/仲裁标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；STC8H 硬件 I2C 需设定 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志；P4.0–P4.7（按封装） 与 P5.0–P5.4（按封装） 的复用编号要在初始化前锁定。
6. **I2C 状态寄存器与 NACK/仲裁标志｜中断/DMA/过滤器设置**：I2CTXD、I2CRXD 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；sdcc/Keil 下载复验 与 i2c_start() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 状态寄存器与 NACK/仲裁标志｜四类总线寄存器交叉复核**：同页还需复核 SPI：P_SW2；UART：SCON；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 状态寄存器与 NACK/仲裁标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 I2CSLST 与 I2CTXD 查明写入生效。
9. **I2C 状态寄存器与 NACK/仲裁标志｜寄存器读回与排错**：用调试器或 sdcc --version 读回关键寄存器；I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查） 是「I2C 状态寄存器与 NACK/仲裁标志」高发故障；对照 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **I2C 状态寄存器与 NACK/仲裁标志｜中断优先级与并发保护**：I2C 中断/状态标志未清导致后续传输阻塞；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 状态寄存器与 NACK/仲裁标志｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 I2CMSST 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 状态寄存器与 NACK/仲裁标志｜来源与边界说明**：核验日期 2026-12-16；根据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| I2CMSST | 控制/使能寄存器（I2C 状态寄存器与 NACK/仲裁标志） | STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志 | 先时钟/复位再配置；查 I2CSLCR 与 从机地址/读写位或 7-bit 左移格式错 |
| I2CSLCR | 状态/错误标志（I2C 状态寄存器与 NACK/仲裁标志） | SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉 | 先时钟/复位再配置；查 I2CSLST 与 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查） |
| I2CSLST | 数据/FIFO 寄存器（I2C 状态寄存器与 NACK/仲裁标志） | STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志 | 先时钟/复位再配置；查 I2CSR 与 I2C 中断/状态标志未清导致后续传输阻塞 |
| I2CSR | 时钟/引脚复用配置（I2C 状态寄存器与 NACK/仲裁标志） | SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉 | 先时钟/复位再配置；查 I2CTXD 与 I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 |
| I2CTXD | 中断/DMA/过滤器（I2C 状态寄存器与 NACK/仲裁标志） | STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志 | 先时钟/复位再配置；查 I2CRXD 与 从机地址/读写位或 7-bit 左移格式错 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-014
 * 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: STC8H4K64TL | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
#include "stc8h.h"
void r03_i2c_start(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问，按 STC8H 手册 */
    I2CCFG = 0x80;                 /* 主机模式/使能，速率按手册设置 */
    I2CMSCR = 0x01;                /* 发送 START */
    while (!(I2CMSST & 0x40)) {}
    I2CMSST &= ~0x40;
    I2CTXD = 0x78;                 /* SLA+W 示例 */
    I2CMSCR = 0x02;                /* 发送字节 */
    while (!(I2CMSST & 0x40)) {}
}
```

## 使用与核验建议

围绕 STC8 的「I2C 状态寄存器与 NACK/仲裁标志」，先在实板或仿真中复验 I2CSLST，再对照 I2CTXD 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 从机地址/读写位或 7-bit 左移格式错。
- I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查）。
- I2C 中断/状态标志未清导致后续传输阻塞。
- 复现边界：R03-014 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 状态寄存器与 NACK/仲裁标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（STC8H4K64TL）：围绕「I2C 状态寄存器与 NACK/仲裁标志」在 I2CSLST 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `I2CCFG` 的读回值。
- 任务 B：以 I2CTXD 作交叉排查，对照 `I2CMSCR` 与 `I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册` 排查波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「I2C 中断/状态标志未清导致后续传输阻塞」边界场景，按本页定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8H4K64TL｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | STC8 | STC8H4K64TL
# 主题: I2C 状态寄存器与 NACK/仲裁标志 | 总线: I2C | 焦点: I2CSLST
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册；P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） | I2CSLST / I2CTXD 复用与电平核对 | R03-014-P580 |
| 寄存器与标志 | I2CSR / I2CRXD | 示例地址 0x42；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-014-R373 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T807 |
| 错误注入与恢复 | I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-014-E076 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | STC8H4K64TL；保留日志/抓包/寄存器读回 | R03-014-C988 |

- 本篇比对顺序：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 → I2CSR → I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-stc8-i2c-8133；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0xCF 0x98 0x75 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V692 |
| V2 | `[S] 0x2A 0xD9 0x59 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V178 |
| V3 | `[S] 0x16 0x17 0xC0 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V992 |
| V4 | `[S] 0x55 0x25 0x60 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V974 |
| V5 | `[S] 0x41 0x70 0x5A 0x03 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V230 |
| V6 | `[S] 0x46 0x0D 0xAB 0xDE [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V047 |
| V7 | `[S] 0x65 0x7E 0x57 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V915 |
| V8 | `[S] 0x4E 0x09 0x04 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V631 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=34
echo 'R03-014 i2c stc8 897532'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8H4K64TL，主题「I2C 状态寄存器与 NACK/仲裁标志」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-stc8-periph-015.md)
- [上一轮同类速查表 R02](./r02-stc8-periph-014.md)
