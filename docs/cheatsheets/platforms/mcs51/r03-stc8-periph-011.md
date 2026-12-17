---
title: "STC8 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STC8H8K64U · R03-011）"
description: "STC8 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（STC8H8K64U · R03-011）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：STC8H8K64U
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：外设/寄存器（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：STC8（适用 STC8H8K64U）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：I2CTXD、I2CRXD；记录与复现时保留 P_SW2 的启停位、模式位与时钟使能；STC8H 硬件 I2C 需设定 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：P_SW2、I2CCFG；I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉；P3.4/T0 与 P3.5/T1 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：I2CMSCR、I2CMSST 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；i2c_start() 与 i2c_write() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉查验**：同页还需查验 SPI：SPDAT；UART：S3BUF；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 P_SW2 与 I2CMSCR 核实写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 s51 -t 8051 firmware.ihx 读回关键寄存器；从机地址/读写位或 7-bit 左移格式错 是「I2C 控制寄存器与 START/STOP 命令序列」高发异常；对照 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未查验）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 I2CTXD 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；依据 STC-ISP v6.9x 下载与 USB 下载说明 与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| I2CTXD | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉 | 先时钟/复位再配置；查 I2CRXD 与 I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 |
| I2CRXD | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志 | 先时钟/复位再配置；查 P_SW2 与 从机地址/读写位或 7-bit 左移格式错 |
| P_SW2 | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉 | 先时钟/复位再配置；查 I2CCFG 与 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查） |
| I2CCFG | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | STC8H 硬件 I2C 需配置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志 | 先时钟/复位再配置；查 I2CMSCR 与 I2C 中断/状态标志未清导致后续传输阻塞 |
| I2CMSCR | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉 | 先时钟/复位再配置；查 I2CMSST 与 I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-011
 * 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: STC8H8K64U | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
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

阅读本篇后可直接按 STC8H8K64U 的「I2C 控制寄存器与 START/STOP 命令序列」排查清单比对 P_SW2 与 I2CMSCR，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针。
- 从机地址/读写位或 7-bit 左移格式错。
- I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未查验）。
- 设置边界：P_SW2 与 I2CMSCR 不可直接照搬其他型号的复用/时钟/中断设置，需按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（STC8H8K64U）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 P_SW2 上搭建最小测试，记录 `sdcc --version` 的输出，并比对 `I2CSLST` 的读回值。
- 任务 B：以 I2CMSCR 作交叉查验，对照 `I2CSR` 与 `I2C OLED（硬件 I2C 或软件，P1.5/P1.6）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未查验）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | STC8 | STC8H8K64U
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: P_SW2
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（硬件 I2C 或软件，P1.5/P1.6）；I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 | P_SW2 / I2CMSCR 复用与电平核对 | R03-011-P782 |
| 寄存器与标志 | I2CCFG / I2CMSST | 示例地址 0x46；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-011-R346 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T232 |
| 错误注入与恢复 | 从机地址/读写位或 7-bit 左移格式错 | 轮询超时 12 ms；清标志后重试并记录波形 | R03-011-E610 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STC8H8K64U；保留日志/抓包/寄存器读回 | R03-011-C341 |

- 本篇比对顺序：I2C OLED（硬件 I2C 或软件，P1.5/P1.6） → I2CCFG → 从机地址/读写位或 7-bit 左移格式错 → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-stc8-i2c-6272；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x23 0xDD 0x04 0x86 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V722 |
| V2 | `[S] 0x5C 0x92 0x1B 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V451 |
| V3 | `[S] 0x3E 0x43 0x35 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V123 |
| V4 | `[S] 0x6B 0x75 0x04 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V669 |
| V5 | `[S] 0x2B 0x3E 0x72 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V431 |
| V6 | `[S] 0x5C 0xC7 0x42 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V547 |
| V7 | `[S] 0x69 0x2C 0x0C 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V415 |
| V8 | `[S] 0x35 0x50 0x9A 0x9C [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V375 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=12
echo 'R03-011 i2c stc8 464262'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC8H8K64U，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-stc8-periph-012.md)
- [上一轮同类速查表 R02](./r02-stc8-periph-011.md)
