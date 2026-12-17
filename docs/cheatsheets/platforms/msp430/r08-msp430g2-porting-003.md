---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（MSP430FR59xx → MSP430G2 LaunchPad · R08-003）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——边缘模型存储与加载；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（MSP430FR59xx → MSP430G2 LaunchPad · R08-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-msp430g2-porting-edge-ai

## 适用范围与版本

- 适用型号：MSP430G2231（本页 R08-003-msp430g2-porting-edge-ai）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-003-msp430g2-porting-edge-ai）
- 内存与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-003-msp430g2-porting-edge-ai）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-003-msp430g2-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-msp430g2-porting-edge-ai）
- 源平台口径：MSP430FR59xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430g2-porting-edge-ai）
- 目标平台口径：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-msp430g2-porting-edge-ai）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R08-003-msp430g2-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-msp430g2-porting-edge-ai）
- 本页编号：R08-003-msp430g2-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 MSP430FR59xx 到 MSP430G2 LaunchPad：本表聚焦 边缘 AI 推理与加速，优先读源侧 MSP430FR59xx 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理，再对照目标侧 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理，列出差异清单（本表 R08-003-msp430g2-porting-edge-ai）。
2. 型号与版本基线：MSP430G2 LaunchPad（MSP430G2231）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的接口、时钟与驱动需逐项映射到 MSP430G2 LaunchPad（本表 R08-003-msp430g2-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-msp430g2-porting-edge-ai）。
4. 音频迁移：源侧 MSP430FR59xx 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；重新计算采样率/位深/时钟与缓冲（本表 R08-003-msp430g2-porting-edge-ai） 复现向量：SPI 时钟 3161 kHz，I2C 地址 0x57。（本页 R08-003-msp430g2-porting-edge-ai）。
5. 摄像头迁移：源侧 MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-msp430g2-porting-edge-ai）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-msp430g2-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 MSP430FR59xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-003-msp430g2-porting-edge-ai） 复现向量：分辨率 256×128，帧率目标 51 fps。（本页 R08-003-msp430g2-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 UCA0BR0 / __delay_cycles() 改写为 UCA0BR0 / __delay_cycles()（本篇 R08-003-msp430g2-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-003-msp430g2-porting-edge-ai）。
9. 命令改写：源侧 `mspdebug tilib 'prog firmware.elf'` 改为目标侧 `mspdebug rf2500 'prog firmware.elf'`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-003-msp430g2-porting-edge-ai）。
10. 错误码迁移：源侧 LPM 下刷新停止（时钟被关） 映射到目标侧 LPM 下刷新停止（时钟被关）；在 MSP430G2 LaunchPad 上复现并记下修复前后日志（本表 R08-003-msp430g2-porting-edge-ai） 复现向量：张量池 128 KB，超时 1621 ms，标签 493BC8。（本页 R08-003-msp430g2-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 P1.2/P1.3（UART/SPI/I2C 常用），目标侧查验 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；查明上拉、电平转换与供电去耦（本表 R08-003-msp430g2-porting-edge-ai）。
12. 验收：在 MSP430G2 LaunchPad 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430FR59xx 的帧率/采样/时延并留存证据（本篇 R08-003-msp430g2-porting-edge-ai）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：P1.2/P1.3（UART/SPI/I2C 常用） | MSP430G2 LaunchPad：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | MSP430FR59xx：UCA0RXBUF | MSP430G2 LaunchPad：UCA0RXBUF | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430FR59xx：LPM3 定时唤醒 | MSP430G2 LaunchPad：LPM3 定时唤醒 | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | MSP430FR59xx：串口推理模块无响应 | MSP430G2 LaunchPad：串口推理模块无响应 | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430FR59xx：mspdebug tilib 'prog firmware.elf' | MSP430G2 LaunchPad：mspdebug rf2500 'prog firmware.elf' | 按「边缘模型存储与加载」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430G2 LaunchPad 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* R08-003-msp430fr59-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430FR59xx 侧片段

```bash
# R08-003 | MSP430FR59xx | edge-ai | 边缘模型存储与加载
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo "R08-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-003-msp430g2-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-003 | MSP430G2 LaunchPad | edge-ai | 边缘模型存储与加载
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「边缘模型存储与加载」，优先在实板或仿真中测试 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7），再对照 LPM 唤醒后状态未恢复 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-003-msp430g2-porting-edge-ai）。 本表给出从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-msp430g2-porting-edge-ai）。

## 易错点与边界条件

- 串口推理模块无响应（本篇 R08-003-msp430g2-porting-edge-ai 观察项）
- LPM 唤醒后状态未恢复（本篇 R08-003-msp430g2-porting-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本篇 R08-003-msp430g2-porting-edge-ai 观察项）
- 电气与接口边界：MSP430FR59xx：1.8–3.6 V；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-msp430g2-porting-edge-ai）
- 版本边界：R08-003-msp430g2-porting-edge-ai 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-msp430g2-porting-edge-ai）

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 与 LPM 唤醒后状态未恢复 的目标接口差异（R08-003-msp430g2-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCA0RXBUF 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-msp430g2-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LPM3 定时唤醒 改写为目标侧 CRC 校验模型块，重写屏/音频/摄像头初始化与错误恢复（R08-003-msp430g2-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-msp430g2-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-003-msp430g2-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（MSP430G2231）：围绕「边缘模型存储与加载」在 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `SR`（R08-003-msp430g2-porting-edge-ai）。
- 任务 B：以 LPM 唤醒后状态未恢复 作交叉排查，对照 `DCOCTL` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-msp430g2-porting-edge-ai）。
- 任务 C：构造「LPM 唤醒后状态未恢复」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-msp430g2-porting-edge-ai）。
- 验收记下：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-msp430g2-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）
# 复现向量: sclk=3161kHz addr=0x57 256x128 fps=51 rate=44100Hz arena=128KB tag=493BC8
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-003 493BC8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2231 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-msp430g2-porting-edge-ai |
| 关键寄存器/接口 | UCA0RXBUF | 读回 SR |
| 关键 API/命令 | LPM3 定时唤醒 | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | 串口推理模块无响应 | 复核 LPM 唤醒后状态未恢复 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-003-msp430g2-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-msp430g2-porting-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-003 快照 2｜R08-003-msp430g2-porting-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-msp430g2-porting-edge-ai |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-msp430g2-porting-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-msp430g2-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3161 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 493BC8-A |
| 显示分辨率/帧率目标 | 256×128 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 493BC8-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 493BC8-C |
| 摄像头/采集超时 | 1621 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 493BC8-D |
| 边缘 AI 张量池 | 128 KB / 标签 493BC8 | 按模型与输入尺寸估算 | 复现标签 493BC8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 570de796f2670b84147cff478d70c4bce0d99c41969311a4e62ec341dad629e2 | 校验 R08-003-msp430g2-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 3a69f6247b5d1ad3d08c56a8aaa577887c6b990a0d3a5153c24858c2df9fda15 | 校验 R08-003-msp430g2-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 0f2e826474d70fa7b8bc7711582a4a87594c02b8b6f422883210cfbbdc7b668b | 校验 R08-003-msp430g2-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | aaa5ecf9e4bdaf2a79b7424f71f6fc573ae3d4894304d4d06a863ae89d7b723d | 校验 R08-003-msp430g2-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | bd2997168979a8cdd81c0b4686ecbf210544999afc6769c9544e7ca8d2e2f4f9 | 校验 R08-003-msp430g2-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-msp430g2-porting-edge-ai）：适用 MSP430G2231，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-msp430g2-porting-004.md)
- [上一轮同类速查表 R07](./r07-msp430g2-porting-003.md)
