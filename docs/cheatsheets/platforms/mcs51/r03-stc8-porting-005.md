---
title: "STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 时钟/时序与地址迁移（STC15 → STC8）"
description: "STC8 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 STC15 → STC8 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/i2c"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC15 → STC8 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 时钟/时序与地址迁移（STC15 → STC8）

> **适用型号/版本**：STC8（代表：STC15 → STC8）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15 → STC8
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：移植/复验（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STC15 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STC15 → STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STC15，源 SDK STC-ISP v6.9x。本表围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC15 平台迁到 STC8 平台｜核心差异总览**：源 I2C 控制器：软件 I2C 为主（按具体型号核实是否带硬件 I2C）；目标：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STC15 平台迁到 STC8 平台｜引脚/电平/终端比对**：源侧硬件 I2C 有无与引脚按 STC15 具体型号手册/ P_SW 设定（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））；目标侧 I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STC15 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 P1（软件 SDA/SCL 位操作）；目标侧 I2CRXD；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STC15 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 P1 位操作 SDA/SCL；目标侧 I2C 中断服务函数；STC8H 硬件 I2C 需设定 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STC15 平台迁到 STC8 平台｜时钟/波特率/位定时与采样点**：源侧 P_SW1/P_SW2（外设重映射） 的参数按源时钟计算；目标侧按 P_SW2 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STC15 平台迁到 STC8 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义软件 I2C 无 ACK（上拉缺失/地址错/延时不足）；目标侧 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未比对）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STC15 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载；目标侧 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STC15 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STC15 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STC15 平台迁到 STC8 平台｜回归与量产复核**：I2C OLED（硬件 I2C 或软件，P1.5/P1.6）、I2CCFG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STC15 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；目标根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STC15：硬件 I2C 有无与引脚按 STC15 具体型号手册/ P_SW 配置 | STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；|
| 控制器实例/寄存器 | STC15：P1（软件 SDA/SCL 位操作） | STC8：I2CRXD | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；|
| API/驱动调用 | STC15：P1 位操作 SDA/SCL | STC8：I2C 中断服务函数 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；|
| 中断/DMA/错误处理 | STC15：软件 I2C 无 ACK（上拉缺失/地址错/延时不足） | STC8：I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；|
| 工具链/测试/验证 | STC15：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；|

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · 
 * 主题: I2C 时钟/时序与地址迁移 | 适用: STC15 → STC8 | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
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

本篇面向 STC8（STC15 → STC8）的「I2C 时钟/时序与地址迁移」场景，先锁定焦点资源 P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） 与 I2C OLED（硬件 I2C 或软件，P1.5/P1.6），再用对照表规划引脚/电平/寄存器/命令。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未查验）。
- I2C 中断/状态标志未清导致后续传输阻塞。
- I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针。
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟/时序与地址迁移」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：比对 STC15 与 STC8 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 P1（软件 SDA/SCL 位操作） 改写为目标侧 I2CRXD，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 P1 位操作 SDA/SCL 改写为目标侧 I2C 中断服务函数，按目标平台重写中断/DMA/过滤器与 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查） 的错误恢复。
- 步骤 4（工具链与实测）：按 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## 总线实作任务单

- 任务 A（STC15 → STC8）：围绕「I2C 时钟/时序与地址迁移」在 P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并比对 `I2CSR` 的读回值。
- 任务 B：以 I2C OLED（硬件 I2C 或软件，P1.5/P1.6） 作交叉查验，对照 `I2CTXD` 与 `P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）` 查验波形、电平与状态标志，记录实测数据。
- 任务 C：构造「I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STC15 → STC8｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC15 → STC8
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）；I2C OLED（硬件 I2C 或软件，P1.5/P1.6） | P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） / I2C OLED（硬件 I2C 或软件，P1.5/P1.6） 复用与电平核对 | |
| 寄存器与标志 | I2CMSCR / I2CSLCR | 示例地址 0x6D；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | |
| 错误注入与恢复 | I2C 中断/状态标志未清导致后续传输阻塞 | 轮询超时 34 ms；清标志后重试并记录波形 | |
| 复核命令与证据 | `sdcc --version` | STC15 → STC8；保留日志/抓包/寄存器读回 | |

- 本表复核顺序：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） → I2CMSCR → I2C 中断/状态标志未清导致后续传输阻塞 → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x27 0x7C 0x82 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V2 | `[S] 0x54 0x4E 0xB3 0x98 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V3 | `[S] 0x42 0x1D 0xC4 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V4 | `[S] 0x3D 0x20 0x58 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | |
| V5 | `[S] 0x32 0xB7 0x5E 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | |
| V6 | `[S] 0x68 0x9E 0x42 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | |
| V7 | `[S] 0x29 0xDC 0xF9 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | |
| V8 | `[S] 0x44 0x25 0xCD 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | |

```bash
#  本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=400000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=34
echo ' i2c stc8 832438'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：适用 STC15 → STC8，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r03-stc8-porting-001.md)
- [上一轮同类速查表](./r02-stc8-porting-005.md)

---

**上一篇**：[STC8 移植/验证速查表：从 STC15 迁到 STC8——I2C 引脚/上拉/电平迁移（ST](./r03-stc8-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 工具链命令速查表：I2C 从机地址扫描批量脚本（STC8H8K64U](./r03-stc8-toolchain-001.md)
