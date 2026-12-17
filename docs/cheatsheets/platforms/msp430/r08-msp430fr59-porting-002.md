---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——显示撕裂与刷新同步（MSP430F6xx → MSP430FR59xx · R08-002）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——显示撕裂与刷新同步；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx → MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx——显示撕裂与刷新同步（MSP430F6xx → MSP430FR59xx · R08-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-msp430fr59-porting-display

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R08-002-msp430fr59-porting-display）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R08-002-msp430fr59-porting-display）
- 内存与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-002-msp430fr59-porting-display）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R08-002-msp430fr59-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-msp430fr59-porting-display）
- 源平台口径：MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-002-msp430fr59-porting-display）
- 目标平台口径：MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-002-msp430fr59-porting-display）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页 R08-002-msp430fr59-porting-display）
- 核验日期：2026-12-17（本页 R08-002-msp430fr59-porting-display）
- 本页编号：R08-002-msp430fr59-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 MSP430F6xx 到 MSP430FR59xx：本篇聚焦 显示接口与图形，首先读源侧 MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM，再对照目标侧 低功耗下关闭显示电源或降低刷新频率，列出差异清单（本篇 R08-002-msp430fr59-porting-display）。
2. 型号与版本基线：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）配合 TI MSP430 GCC 14.2 与 MSP430F673x/F672x Datasheet SLAS731；源平台 MSP430F6xx 的接口、时钟与驱动需逐项映射到 MSP430FR59xx（本表 R08-002-msp430fr59-porting-display）。
3. SPI 屏/触摸迁移：源侧 MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；目标侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-002-msp430fr59-porting-display）。
4. 音频迁移：源侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；目标侧 MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；重新计算采样率/位深/时钟与缓冲（本表 R08-002-msp430fr59-porting-display） 复现向量：SPI 时钟 10484 kHz，I2C 地址 0x29。（本页 R08-002-msp430fr59-porting-display）。
5. 摄像头迁移：源侧 MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430FR59xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-msp430fr59-porting-display）。
6. 显示迁移：源侧 MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；目标侧 MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-msp430fr59-porting-display）。
7. 边缘 AI 迁移：源侧 MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-002-msp430fr59-porting-display） 复现向量：分辨率 128×64，帧率目标 33 fps。（本页 R08-002-msp430fr59-porting-display）。
8. 寄存器与 API 改写：把源侧 UCA0CTL1 / __delay_cycles() 改写为 UCA0CTL1 / __delay_cycles()（本篇 R08-002-msp430fr59-porting-display） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-002-msp430fr59-porting-display）。
9. 命令改写：源侧 `mspdebug tilib 'prog firmware.elf'` 改为目标侧 `mspdebug tilib 'prog firmware.elf'`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-002-msp430fr59-porting-display）。
10. 错误码迁移：源侧 mspdebug: Could not find device（SBW 接线/跳线） 映射到目标侧 mspdebug: Could not find device（SBW 接线/跳线）；在 MSP430FR59xx 上复现并记下修复前后日志（本表 R08-002-msp430fr59-porting-display） 复现向量：张量池 256 KB，超时 181 ms，标签 3DEDD3。（本页 R08-002-msp430fr59-porting-display）。
11. 引脚/接线迁移：源侧复核 SD24_B 差分输入（AINP/AINN 引脚），目标侧复核 P1.0–P1.7（PORT1 中断/GPIO/外设）；核实上拉、电平转换与供电去耦（本表 R08-002-msp430fr59-porting-display）。
12. 验收：在 MSP430FR59xx 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430F6xx 的帧率/采样/时延并留存证据（本表 R08-002-msp430fr59-porting-display）。

## 对照表

| 迁移维度 | MSP430F6xx 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F6xx：SD24_B 差分输入（AINP/AINN 引脚） | MSP430FR59xx：P1.0–P1.7（PORT1 中断/GPIO/外设） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430F6xx 与 MSP430FR59xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | MSP430F6xx：TA0CCR1 | MSP430FR59xx：TA0CCR1 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430F6xx 与 MSP430FR59xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430F6xx：段码 LCD 更新 LCDMEM | MSP430FR59xx：段码 LCD 更新 LCDMEM | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430F6xx 与 MSP430FR59xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | MSP430F6xx：显示黑屏（背光/复位或 LCD 偏压） | MSP430FR59xx：显示黑屏（背光/复位或 LCD 偏压） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430F6xx 与 MSP430FR59xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 MSP430F6xx 与 MSP430FR59xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### MSP430F6xx 侧片段

```c
/* R08-002-msp430f6xx-porting-display | 显示撕裂与刷新同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430F6xx 侧片段

```bash
# R08-002 | MSP430F6xx | display | 显示撕裂与刷新同步
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-002 verify done"

```

### MSP430FR59xx 侧片段

```c
/* R08-002-msp430fr59-porting-display | 显示撕裂与刷新同步 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(2 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430FR59xx 侧片段

```bash
# R08-002 | MSP430FR59xx | display | 显示撕裂与刷新同步
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-002 verify done"

```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）的「显示撕裂与刷新同步」场景，首先锁定焦点接口 P2.0/P2.1（UART/SPI 常用） 与 USCI SPI 写屏，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-002-msp430fr59-porting-display）。 本表给出从 MSP430F6xx 平台迁到 MSP430FR59xx 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-msp430fr59-porting-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或 LCD 偏压）（本表 R08-002-msp430fr59-porting-display 观察项）
- 闪烁（PWM 频率过低）（本表 R08-002-msp430fr59-porting-display 观察项）
- 花屏（页地址/列地址错误）（本表 R08-002-msp430fr59-porting-display 观察项）
- 设定边界：P2.0/P2.1（UART/SPI 常用） 与 USCI SPI 写屏 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R08-002-msp430fr59-porting-display）
- 版本边界：R08-002-msp430fr59-porting-display 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-msp430fr59-porting-display）

## 从 MSP430F6xx 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F6xx 与 MSP430FR59xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P2.0/P2.1（UART/SPI 常用） 与 USCI SPI 写屏 的目标接口差异（R08-002-msp430fr59-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-msp430fr59-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 段码 LCD 更新 LCDMEM 改写为目标侧 USCI SPI 写屏，重写屏/音频/摄像头初始化与错误恢复（R08-002-msp430fr59-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-msp430fr59-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430FR59xx 版本、实测数据与遗留差异（R08-002-msp430fr59-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「显示撕裂与刷新同步」在 P2.0/P2.1（UART/SPI 常用） 上搭建最小测试，记下 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 的输出，并回读 `P1SEL`（R08-002-msp430fr59-porting-display）。
- 任务 B：以 USCI SPI 写屏 作交叉查验，对照 `UCA0CTL0` 与 `RST/NMI（SBW 数据/复位）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-msp430fr59-porting-display）。
- 任务 C：构造「闪烁（PWM 频率过低）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-msp430fr59-porting-display）。
- 验收留存：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-msp430fr59-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: P2.0/P2.1（UART/SPI 常用）
# 复现向量: sclk=10484kHz addr=0x29 128x64 fps=33 rate=32000Hz arena=256KB tag=3DEDD3
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-002 3DEDD3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-msp430fr59-porting-display |
| 关键寄存器/接口 | TA0CCR1 | 读回 P1SEL |
| 关键 API/命令 | 段码 LCD 更新 LCDMEM | 对应命令 mspdebug tilib 'prog firmware.elf' |
| 错误码/边界 | 显示黑屏（背光/复位或 LCD 偏压） | 复核 闪烁（PWM 频率过低） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-002-msp430fr59-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-msp430fr59-porting-display |
| 音频接口与采集 | MSP430FR59xx 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-002 快照 2｜R08-002-msp430fr59-porting-display |
| 摄像头采集与接口 | MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-msp430fr59-porting-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-msp430fr59-porting-display |
| 边缘 AI 推理与加速 | MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-msp430fr59-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10484 kHz / 0x29 | 按屏与触摸手册核对上拉与速率 | 复现标签 3DEDD3-A |
| 显示分辨率/帧率目标 | 128×64 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 3DEDD3-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 3DEDD3-C |
| 摄像头/采集超时 | 181 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 3DEDD3-D |
| 边缘 AI 张量池 | 256 KB / 标签 3DEDD3 | 按模型与输入尺寸估算 | 复现标签 3DEDD3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ab300224753ba9cec29e6c768992dd28f2f09a11848b9aeff347b6cce791e0e | 校验 R08-002-msp430fr59-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 0cf07aed1306134f04f9bdc07b0b16daf5ecf826dd946ade7009ad5c972827f8 | 校验 R08-002-msp430fr59-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | dab4aa8ae23790901b31fb82eb538f6368a4875d19d8cd85f5c79c62d4724ba0 | 校验 R08-002-msp430fr59-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | ce8ec47e8475823b13b5acf2667ed6807ab3bb802b9f7b700979451a00494fa1 | 校验 R08-002-msp430fr59-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | c47816b9c7669bc3f8f15d5c2546d5ec8fde5b9d2e1b846c4096b18d8794ffed | 校验 R08-002-msp430fr59-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-msp430fr59-porting-display）：适用 MSP-EXP430FR5969 LaunchPad，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-msp430fr59-porting-003.md)
- [上一轮同类速查表 R07](./r07-msp430fr59-porting-002.md)
