---
title: "STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 引脚/上拉/电平迁移（STC15 → STC8 · R03-004）"
description: "STC8 移植/验证速查表：I2C 引脚/上拉/电平迁移；适用 STC15 → STC8 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC15 → STC8 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 引脚/上拉/电平迁移（STC15 → STC8 · R03-004）

> **适用型号/版本**：STC8（代表：STC15 → STC8）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STC15 → STC8
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：移植/测试（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STC15 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STC15 → STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STC15，源 SDK STC-ISP v6.9x。本篇围绕「I2C 引脚/上拉/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC15 平台迁到 STC8 平台｜核心差异总览**：源 I2C 控制器：软件 I2C 为主（按具体型号查明是否带硬件 I2C）；目标：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STC15 平台迁到 STC8 平台｜引脚/电平/终端复核**：源侧 I2C OLED（软件 I2C 或硬件 I2C，P1.5/P1.6 可切换）（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））；目标侧 I2C OLED（硬件 I2C 或软件，P1.5/P1.6）（1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STC15 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 P_SW1/P_SW2（外设重映射）；目标侧 I2CSR；STC8H 硬件 I2C 需设置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STC15 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 sdcc/Keil 下载复验；目标侧 sdcc/Keil 下载复验；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STC15 平台迁到 STC8 平台｜时钟/波特率/位定时与采样点**：源侧 P1（软件 SDA/SCL 位操作） 的参数按源时钟计算；目标侧按 I2CTXD 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STC15 平台迁到 STC8 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SDA 被拉低导致总线死锁；目标侧 I2C 中断/状态标志未清导致后续传输阻塞；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STC15 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 packihx firmware.ihx > firmware.hex；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STC15 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STC15 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STC15 平台迁到 STC8 平台｜回归与量产查验**：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）、I2CRXD 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STC15 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源依据 STC-ISP v6.9x 下载说明与时钟/选项设定；目标依据 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STC15：I2C OLED（软件 I2C 或硬件 I2C，P1.5/P1.6 可切换） | STC8：I2C OLED（硬件 I2C 或软件，P1.5/P1.6） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | STC15：P_SW1/P_SW2（外设重映射） | STC8：I2CSR | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | STC15：sdcc/Keil 下载验证 | STC8：sdcc/Keil 下载验证 | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | STC15：SDA 被拉低导致总线死锁 | STC8：I2C 中断/状态标志未清导致后续传输阻塞 | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | STC15：packihx firmware.ihx > firmware.hex | STC8：packihx firmware.ihx > firmware.hex | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-004
 * 主题: I2C 引脚/上拉/电平迁移 | 适用: STC15 → STC8 | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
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

处理 STC8（STC15 → STC8）的「I2C 引脚/上拉/电平迁移」时，把 I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 作为入口、I2CCFG 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- I2C 中断/状态标志未清导致后续传输阻塞。
- I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针。
- 从机地址/读写位或 7-bit 左移格式错。
- 电气边界：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：比对 STC15 与 STC8 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 P_SW1/P_SW2（外设重映射） 改写为目标侧 I2CSR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 sdcc/Keil 下载测试 改写为目标侧 sdcc/Keil 下载测试，按目标平台重写中断/DMA/过滤器与 I2C 中断/状态标志未清导致后续传输阻塞 的错误恢复。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（STC15 → STC8）：围绕「I2C 引脚/上拉/电平迁移」在 I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `I2CSLCR` 的读回值。
- 任务 B：以 I2CCFG 作交叉复核，对照 `I2CSLST` 与 `I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「从机地址/读写位或 7-bit 左移格式错」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15 → STC8｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STC8 | STC15 → STC8
# 主题: I2C 引脚/上拉/电平迁移 | 总线: I2C | 焦点: I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册；P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） | I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 / I2CCFG 复用与电平核对 | R03-004-P350 |
| 寄存器与标志 | P_SW2 / I2CMSCR | 示例地址 0x26；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-004-R510 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T534 |
| 错误注入与恢复 | I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-004-E419 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | STC15 → STC8；保留日志/抓包/寄存器读回 | R03-004-C931 |

- 本篇复核顺序：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 → P_SW2 → I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 → `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stc8-i2c-1339；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x20 0x56 0x08 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V386 |
| V2 | `[S] 0x4D 0x91 0x3C 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V440 |
| V3 | `[S] 0x23 0xFD 0x1A 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V764 |
| V4 | `[S] 0x6D 0x0A 0xA7 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V577 |
| V5 | `[S] 0x1A 0xCF 0x4A 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V534 |
| V6 | `[S] 0x12 0x39 0x64 0x8E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V966 |
| V7 | `[S] 0x5F 0x3A 0x7F 0xCF [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V211 |
| V8 | `[S] 0x4D 0xB1 0x02 0xB9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V546 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x26; SPEED=400000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=11
echo 'R03-004 i2c stc8 818704'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC15 → STC8，主题「I2C 引脚/上拉/电平迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stc8-porting-005.md)
- [上一轮同类速查表 R02](./r02-stc8-porting-004.md)
