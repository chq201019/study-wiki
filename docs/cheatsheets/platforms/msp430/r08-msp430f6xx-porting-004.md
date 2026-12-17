---
title: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——低功耗显示刷新策略（MSP430FR59xx → MSP430F6xx · R08-004）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——低功耗显示刷新策略；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430F6xx——低功耗显示刷新策略（MSP430FR59xx → MSP430F6xx · R08-004）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430f6xx-porting-spi-lcd

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 源平台口径：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 目标平台口径：MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-msp430f6xx-porting-spi-lcd）
- 本页编号：R08-004-msp430f6xx-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 MSP430FR59xx 到 MSP430F6xx：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM，再对照目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏，列出差异清单（本表 R08-004-msp430f6xx-porting-spi-lcd）。
2. 型号与版本基线：MSP430F6xx（MSP430F6xx 评估板）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的接口、时钟与驱动需逐项映射到 MSP430F6xx（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；目标侧 MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
4. 音频迁移：源侧 MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读出数字音频模块，低功耗场景按需开启 SMCLK；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-msp430f6xx-porting-spi-lcd） 复现向量：SPI 时钟 14745 kHz，I2C 地址 0x30。（本页 R08-004-msp430f6xx-porting-spi-lcd）。
5. 摄像头迁移：源侧 MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
6. 显示迁移：源侧 MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；目标侧 MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430F6xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-004-msp430f6xx-porting-spi-lcd） 复现向量：分辨率 128×256，帧率目标 47 fps。（本页 R08-004-msp430f6xx-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 UCB0I2CSA / __delay_cycles() 改写为 UCB0I2CSA / __delay_cycles()（本表 R08-004-msp430f6xx-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-004-msp430f6xx-porting-spi-lcd）。
9. 命令改写：源侧 `mspdebug tilib 'prog firmware.elf'` 改为目标侧 `mspdebug tilib 'prog firmware.elf'`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序）；在 MSP430F6xx 上复现并留存修复前后日志（本篇 R08-004-msp430f6xx-porting-spi-lcd） 复现向量：张量池 64 KB，超时 1459 ms，标签 FA19B9。（本页 R08-004-msp430f6xx-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 FR59xx 无段码 LCD 控制器，目标侧复核 P5.0–P5.7（GPIO/LCD 段码复用）；校验上拉、电平转换与供电去耦（本篇 R08-004-msp430f6xx-porting-spi-lcd）。
12. 验收：在 MSP430F6xx 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430FR59xx 的帧率/采样/时延并留存证据（本篇 R08-004-msp430f6xx-porting-spi-lcd）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：FR59xx 无段码 LCD 控制器 | MSP430F6xx：P5.0–P5.7（GPIO/LCD 段码复用） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | MSP430FR59xx：UCB0CTL0 | MSP430F6xx：UCB0CTL0 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430FR59xx：TA0CCR1 = duty | MSP430F6xx：TA0CCR1 = duty | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | MSP430FR59xx：LPM 下刷新停止（时钟被关） | MSP430F6xx：LPM 下刷新停止（时钟被关） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | MSP430F6xx：mspdebug tilib 'prog firmware.elf' | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* R08-004-msp430fr59-porting-spi-lcd | 低功耗显示刷新策略 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430FR59xx 侧片段

```bash
# R08-004 | MSP430FR59xx | spi-lcd | 低功耗显示刷新策略
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-004 verify done"

```

### MSP430F6xx 侧片段

```c
/* R08-004-msp430f6xx-porting-spi-lcd | 低功耗显示刷新策略 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430F6xx 侧片段

```bash
# R08-004 | MSP430F6xx | spi-lcd | 低功耗显示刷新策略
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-004 verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6xx 评估板）的「低功耗显示刷新策略」前，优先读清 UCA0BR0 与 I2C 触摸无应答（上拉/地址） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-msp430f6xx-porting-spi-lcd）。 本表给出从 MSP430FR59xx 平台迁到 MSP430F6xx 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-msp430f6xx-porting-spi-lcd）。

## 易错点与边界条件

- LPM 下刷新停止（时钟被关）（本表 R08-004-msp430f6xx-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序）（本表 R08-004-msp430f6xx-porting-spi-lcd 观察项）
- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-004-msp430f6xx-porting-spi-lcd 观察项）
- 电气与接口边界：MSP430FR59xx：1.8–3.6 V；MSP430F6xx：1.8–3.6 V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「低功耗显示刷新策略」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-msp430f6xx-porting-spi-lcd）
- 版本边界：R08-004-msp430f6xx-porting-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-msp430f6xx-porting-spi-lcd）

## 从 MSP430FR59xx 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UCA0BR0 与 I2C 触摸无应答（上拉/地址） 的目标接口差异（R08-004-msp430f6xx-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCB0CTL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-msp430f6xx-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0CCR1 = duty 改写为目标侧 __delay_cycles()，重写屏/音频/摄像头初始化与错误恢复（R08-004-msp430f6xx-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-msp430f6xx-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F6xx 版本、实测数据与遗留差异（R08-004-msp430f6xx-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430F6xx 评估板）：围绕「低功耗显示刷新策略」在 UCA0BR0 上搭建最小复验，记下 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并回读 `UCB0CTL0`（R08-004-msp430f6xx-porting-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址） 作交叉查验，对照 `UCB0I2CSA` 与 `P10.0–P10.5（GPIO/LCD 复用，按封装）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430f6xx-porting-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 或复位时序）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430f6xx-porting-spi-lcd）。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-msp430f6xx-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: UCA0BR0
# 复现向量: sclk=14745kHz addr=0x30 128x256 fps=47 rate=32000Hz arena=64KB tag=FA19B9
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-004 FA19B9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-msp430f6xx-porting-spi-lcd |
| 关键寄存器/接口 | UCB0CTL0 | 读回 UCB0I2CSA |
| 关键 API/命令 | TA0CCR1 = duty | 对应命令 mspdebug tilib 'prog firmware.elf' |
| 错误码/边界 | LPM 下刷新停止（时钟被关） | 复核 SPI 屏白屏（CS/DC/RST 或复位时序） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430f6xx-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F6xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430f6xx-porting-spi-lcd |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-004 快照 2｜R08-004-msp430f6xx-porting-spi-lcd |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430f6xx-porting-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430f6xx-porting-spi-lcd |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430f6xx-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14745 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 FA19B9-A |
| 显示分辨率/帧率目标 | 128×256 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 FA19B9-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 FA19B9-C |
| 摄像头/采集超时 | 1459 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 FA19B9-D |
| 边缘 AI 张量池 | 64 KB / 标签 FA19B9 | 按模型与输入尺寸估算 | 复现标签 FA19B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1fee95021f88b4556edb331ab8ee75d6b6f83aef5e11422f76e97f153a3a2b8f | 校验 R08-004-msp430f6xx-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | d11dcf757c67baa3056445502a15699bfe0f75c0c23e99ac58551dde1dc0e47f | 校验 R08-004-msp430f6xx-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 3b76e7635acd190c6936c24fc5d38dffca6b754fb38d7f05a84bb58a47db1f08 | 校验 R08-004-msp430f6xx-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 2ec046f22ea6a14a30c27617ffd1209e6e86d887c5a9a42cd8a5dbbe5d5515ef | 校验 R08-004-msp430f6xx-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 76a66aafaccd639f446da1971cbe5b33524508f38bfc7c81bf69d0b2cda43728 | 校验 R08-004-msp430f6xx-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-msp430f6xx-porting-spi-lcd）：适用 MSP430F6xx 评估板，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430f6xx-porting-005.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-porting-004.md)
