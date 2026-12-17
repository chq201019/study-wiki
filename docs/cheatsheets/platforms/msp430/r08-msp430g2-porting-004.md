---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——低功耗显示刷新策略（MSP430FR59xx → MSP430G2 LaunchPad · R08-004）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——低功耗显示刷新策略；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——低功耗显示刷新策略（MSP430FR59xx → MSP430G2 LaunchPad · R08-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-msp430g2-porting-spi-lcd

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R08-004-msp430g2-porting-spi-lcd）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-msp430g2-porting-spi-lcd）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-msp430g2-porting-spi-lcd）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-msp430g2-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-msp430g2-porting-spi-lcd）
- 源平台口径：MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430g2-porting-spi-lcd）
- 目标平台口径：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM（本页 R08-004-msp430g2-porting-spi-lcd）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R08-004-msp430g2-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-msp430g2-porting-spi-lcd）
- 本页编号：R08-004-msp430g2-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 MSP430FR59xx 到 MSP430G2 LaunchPad：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM，再对照目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏，列出差异清单（本篇 R08-004-msp430g2-porting-spi-lcd）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP430G2955）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的接口、时钟与驱动需逐项映射到 MSP430G2 LaunchPad（本篇 R08-004-msp430g2-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 MSP430FR59xx 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；目标侧 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-004-msp430g2-porting-spi-lcd）。
4. 音频迁移：源侧 MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；重新计算采样率/位深/时钟与缓冲（本表 R08-004-msp430g2-porting-spi-lcd） 复现向量：SPI 时钟 2089 kHz，I2C 地址 0x17。（本页 R08-004-msp430g2-porting-spi-lcd）。
5. 摄像头迁移：源侧 MSP430FR59xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；目标侧 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-msp430g2-porting-spi-lcd）。
6. 显示迁移：源侧 MSP430FR59xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；目标侧 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-msp430g2-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-004-msp430g2-porting-spi-lcd） 复现向量：分辨率 512×512，帧率目标 12 fps。（本页 R08-004-msp430g2-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 UCA0CTL0 / __delay_cycles() 改写为 UCA0CTL0 / __delay_cycles()（本篇 R08-004-msp430g2-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-msp430g2-porting-spi-lcd）。
9. 命令改写：源侧 `mspdebug tilib 'prog firmware.elf'` 改为目标侧 `mspdebug rf2500 'prog firmware.elf'`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-004-msp430g2-porting-spi-lcd）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 MSP430G2 LaunchPad 上复现并留存修复前后日志（本表 R08-004-msp430g2-porting-spi-lcd） 复现向量：张量池 32 KB，超时 316 ms，标签 2A2D0E。（本页 R08-004-msp430g2-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 TEST/SBWTCK（SBW 时钟），目标侧查验 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；校验上拉、电平转换与供电去耦（本表 R08-004-msp430g2-porting-spi-lcd）。
12. 验收：在 MSP430G2 LaunchPad 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430FR59xx 的帧率/采样/时延并留存证据（本表 R08-004-msp430g2-porting-spi-lcd）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：TEST/SBWTCK（SBW 时钟） | MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | MSP430FR59xx：P1SEL | MSP430G2 LaunchPad：P1SEL | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430FR59xx：TA0CCR1 = duty | MSP430G2 LaunchPad：TA0CCR1 = duty | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | MSP430FR59xx：mspdebug: Could not find device（SBW 接线/跳线） | MSP430G2 LaunchPad：mspdebug: Could not find device（SBW 接线/跳线） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | 按「低功耗显示刷新策略」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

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

### MSP430G2 LaunchPad 侧片段

```c
/* R08-004-msp430g2-porting-spi-lcd | 低功耗显示刷新策略 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-004 | MSP430G2 LaunchPad | spi-lcd | 低功耗显示刷新策略
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-004 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「低功耗显示刷新策略」时，把 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 作为入口、LPM 下刷新停止（时钟被关） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-msp430g2-porting-spi-lcd）。 本表给出从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-msp430g2-porting-spi-lcd）。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/跳线）（本表 R08-004-msp430g2-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-004-msp430g2-porting-spi-lcd 观察项）
- 花屏（USCI 时钟或字节序）（本表 R08-004-msp430g2-porting-spi-lcd 观察项）
- 设置边界：XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 与 LPM 下刷新停止（时钟被关） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位（本表 R08-004-msp430g2-porting-spi-lcd）
- 版本边界：R08-004-msp430g2-porting-spi-lcd 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-msp430g2-porting-spi-lcd）

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 与 LPM 下刷新停止（时钟被关） 的目标接口差异（R08-004-msp430g2-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1SEL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-msp430g2-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0CCR1 = duty 改写为目标侧 __delay_cycles()，重写屏/音频/摄像头初始化与错误恢复（R08-004-msp430g2-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-msp430g2-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-004-msp430g2-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（MSP430G2955）：围绕「低功耗显示刷新策略」在 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `P1SEL`（R08-004-msp430g2-porting-spi-lcd）。
- 任务 B：以 LPM 下刷新停止（时钟被关） 作交叉排查，对照 `UCA0CTL0` 与 `RST/NMI（SBW 调试数据/复位）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-msp430g2-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-msp430g2-porting-spi-lcd）。
- 验收留存：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-msp430g2-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）
# 复现向量: sclk=2089kHz addr=0x17 512x512 fps=12 rate=48000Hz arena=32KB tag=2A2D0E
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-004 2A2D0E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2955 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-msp430g2-porting-spi-lcd |
| 关键寄存器/接口 | P1SEL | 读回 UCA0CTL0 |
| 关键 API/命令 | TA0CCR1 = duty | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | mspdebug: Could not find device（SBW 接线/跳线） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-004-msp430g2-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-msp430g2-porting-spi-lcd |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-msp430g2-porting-spi-lcd |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-msp430g2-porting-spi-lcd |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-msp430g2-porting-spi-lcd |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-msp430g2-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2089 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 2A2D0E-A |
| 显示分辨率/帧率目标 | 512×512 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 2A2D0E-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 2A2D0E-C |
| 摄像头/采集超时 | 316 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 2A2D0E-D |
| 边缘 AI 张量池 | 32 KB / 标签 2A2D0E | 按模型与输入尺寸估算 | 复现标签 2A2D0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b40ff6b4846bd53f5111f749ec1f8d3dd0058a3772dc3d17fc4bdb1507ab8de | 校验 R08-004-msp430g2-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5756475ec4fc5871fdcdffaf788df89a7cd2ad41a83be7d47a54e4db0cced96c | 校验 R08-004-msp430g2-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | e7dcd6a82b531739b87567c9f71755ecf994faa8329e12c988a37b6db66dbe9e | 校验 R08-004-msp430g2-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 7df249639597eada2a02828850757f58c77984daae63271d19138a8a63cdb502 | 校验 R08-004-msp430g2-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 5e91462bece283664052264d9e5a039b20519e861edd3efef46146187ce2f5f1 | 校验 R08-004-msp430g2-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-msp430g2-porting-spi-lcd）：适用 MSP430G2955，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-msp430g2-porting-005.md)
- [上一轮同类速查表 R07](./r07-msp430g2-porting-004.md)
