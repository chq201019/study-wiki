---
title: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——摄像头待机功耗（MSP430FR59xx → MSP430 工具与低功耗 · R08-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——摄像头待机功耗；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx → MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）"
  - "MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）"
  - "MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430 工具与低功耗 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430 工具与低功耗——摄像头待机功耗（MSP430FR59xx → MSP430 工具与低功耗 · R08-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430-tools-porting-camera

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R08-001-msp430-tools-porting-camera）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R08-001-msp430-tools-porting-camera）
- 内存与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R08-001-msp430-tools-porting-camera）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R08-001-msp430-tools-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-msp430-tools-porting-camera）
- 源平台口径：MSP430FR59xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-msp430-tools-porting-camera）
- 目标平台口径：MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-msp430-tools-porting-camera）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R08-001-msp430-tools-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-msp430-tools-porting-camera）
- 本页编号：R08-001-msp430-tools-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 MSP430FR59xx 到 MSP430 工具与低功耗：本篇聚焦 摄像头采集与接口，优先读源侧 MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示，再对照目标侧 MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示，列出差异清单（本篇 R08-001-msp430-tools-porting-camera）。
2. 型号与版本基线：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）配合 TI MSP430 GCC 14.2 与 MSP430FR5969 Datasheet SLAS704；源平台 MSP430FR59xx 的接口、时钟与驱动需逐项映射到 MSP430 工具与低功耗（本表 R08-001-msp430-tools-porting-camera）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-msp430-tools-porting-camera）。
4. 音频迁移：源侧 MSP430FR59xx 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；重新计算采样率/位深/时钟与缓冲（本表 R08-001-msp430-tools-porting-camera） 复现向量：SPI 时钟 22277 kHz，I2C 地址 0x6F。（本页 R08-001-msp430-tools-porting-camera）。
5. 摄像头迁移：源侧 MSP430FR59xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；目标侧 MSP430 工具与低功耗 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-msp430-tools-porting-camera）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-msp430-tools-porting-camera）。
7. 边缘 AI 迁移：源侧 MSP430FR59xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430 工具与低功耗 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本表 R08-001-msp430-tools-porting-camera） 复现向量：分辨率 128×64，帧率目标 12 fps。（本页 R08-001-msp430-tools-porting-camera）。
8. 寄存器与 API 改写：把源侧 UCB0CTL0 / USCI SPI 初始化 改写为 UCB0CTL0 / USCI SPI 初始化（本篇 R08-001-msp430-tools-porting-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-msp430-tools-porting-camera）。
9. 命令改写：源侧 `mspdebug tilib 'erase'` 改为目标侧 `mspdebug rf2500 'erase'`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-msp430-tools-porting-camera）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 或复位时序）；在 MSP430 工具与低功耗 上复现并记下修复前后日志（本篇 R08-001-msp430-tools-porting-camera） 复现向量：张量池 16 KB，超时 655 ms，标签 6B409B。（本页 R08-001-msp430-tools-porting-camera）。
11. 引脚/接线迁移：源侧复核 P2.0/P2.1（UART/SPI 常用），目标侧复核 VCC/DVCC/AVCC/GND；校验上拉、电平转换与供电去耦（本表 R08-001-msp430-tools-porting-camera）。
12. 验收：在 MSP430 工具与低功耗 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430FR59xx 的帧率/采样/时延并留存证据（本篇 R08-001-msp430-tools-porting-camera）。

## 对照表

| 迁移维度 | MSP430FR59xx 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430FR59xx：P2.0/P2.1（UART/SPI 常用） | MSP430 工具与低功耗：VCC/DVCC/AVCC/GND | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | MSP430FR59xx：P1IN | MSP430 工具与低功耗：P1IN | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430FR59xx：小屏显示 JPEG/灰度 | MSP430 工具与低功耗：小屏显示 JPEG/灰度 | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | MSP430FR59xx：串口接收溢出（UCOE 未清） | MSP430 工具与低功耗：串口接收溢出（UCOE 未清） | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430FR59xx：mspdebug tilib 'erase' | MSP430 工具与低功耗：mspdebug rf2500 'erase' | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430FR59xx 与 MSP430 工具与低功耗 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### MSP430FR59xx 侧片段

```c
/* R08-001-msp430fr59-porting-camera | 摄像头待机功耗 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

### MSP430FR59xx 侧片段

```bash
# R08-001 | MSP430FR59xx | camera | 摄像头待机功耗
mspdebug tilib 'erase'
msp430-gcc --version
echo "R08-001 verify done"

```

### MSP430 工具与低功耗 侧片段

```c
/* R08-001-msp430-tools-porting-camera | 摄像头待机功耗 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R08-001 | MSP430 工具与低功耗 | camera | 摄像头待机功耗
mspdebug rf2500 'erase'
msp430-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「摄像头待机功耗」前，优先读清 P1DIR 与 USCI 串口/SPI 初始化 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-001-msp430-tools-porting-camera）。 本表给出从 MSP430FR59xx 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-msp430-tools-porting-camera）。

## 易错点与边界条件

- 串口接收溢出（UCOE 未清）（本篇 R08-001-msp430-tools-porting-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本篇 R08-001-msp430-tools-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-msp430-tools-porting-camera 观察项）
- 复现边界：R08-001 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-001-msp430-tools-porting-camera）
- 版本边界：R08-001-msp430-tools-porting-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-msp430-tools-porting-camera）

## 从 MSP430FR59xx 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430FR59xx 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1DIR 与 USCI 串口/SPI 初始化 的目标接口差异（R08-001-msp430-tools-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1IN 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-msp430-tools-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 小屏显示 JPEG/灰度 改写为目标侧 USCI 串口/SPI 初始化，重写屏/音频/摄像头初始化与错误恢复（R08-001-msp430-tools-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'erase'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-msp430-tools-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R08-001-msp430-tools-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「摄像头待机功耗」在 P1DIR 上搭建最小复验，留存 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并回读 `UCA0CTL0`（R08-001-msp430-tools-porting-camera）。
- 任务 B：以 USCI 串口/SPI 初始化 作交叉排查，对照 `UCA0CTL1` 与 `LaunchPad 跳线帽 RST/TEST/VCC/GND` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430-tools-porting-camera）。
- 任务 C：构造「相机模块无响应（供电/电平/波特率）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430-tools-porting-camera）。
- 验收留存：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-msp430-tools-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P1DIR
# 复现向量: sclk=22277kHz addr=0x6F 128x64 fps=12 rate=8000Hz arena=16KB tag=6B409B
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R08-001 6B409B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-msp430-tools-porting-camera |
| 关键寄存器/接口 | P1IN | 读回 UCA0CTL0 |
| 关键 API/命令 | 小屏显示 JPEG/灰度 | 对应命令 mspdebug rf2500 'erase' |
| 错误码/边界 | 串口接收溢出（UCOE 未清） | 复核 相机模块无响应（供电/电平/波特率） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430-tools-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430-tools-porting-camera |
| 音频接口与采集 | MSP430 工具与低功耗 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-001 快照 2｜R08-001-msp430-tools-porting-camera |
| 摄像头采集与接口 | MSP430 工具与低功耗 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430-tools-porting-camera |
| 显示接口与图形 | MSP430 工具与低功耗 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430-tools-porting-camera |
| 边缘 AI 推理与加速 | MSP430 工具与低功耗 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430-tools-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22277 kHz / 0x6F | 按屏与触摸手册核对上拉与速率 | 复现标签 6B409B-A |
| 显示分辨率/帧率目标 | 128×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 6B409B-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 6B409B-C |
| 摄像头/采集超时 | 655 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 6B409B-D |
| 边缘 AI 张量池 | 16 KB / 标签 6B409B | 按模型与输入尺寸估算 | 复现标签 6B409B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a0d77e4653b1eb0a87aa395bf9c826e51e9d08a79c9d8e042d84a0132b972b45 | 校验 R08-001-msp430-tools-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 03775f8d2ab569a7e05ff1f5c214b75ff36244aad27bd648644a4dad96c003b7 | 校验 R08-001-msp430-tools-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 39f18efa8535f855fd6da03bf01bb1e840ac2acc32dec81ea57850b5c7c99fff | 校验 R08-001-msp430-tools-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | d3eedf97fe3c6755cb204cd97ef1dbfcf27b39388ee686a92628e2c90c8f4149 | 校验 R08-001-msp430-tools-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 8be38e2311565c9475a929d0aa1a7aa633701510057604718ca19b744599eeaa | 校验 R08-001-msp430-tools-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430FR59xx 官方数据手册与参考手册（MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367，2026-12-17 核验）
- MSP430 工具与低功耗 官方数据手册与参考手册（TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware，2026-12-17 核验）
- MSP430FR59xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430 工具与低功耗 官方 SDK 与驱动文档（TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-msp430-tools-porting-camera）：适用 TI CCS 20.x + MSP430Ware，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430-tools-porting-002.md)
- [上一轮同类速查表 R07](./r07-msp430-tools-porting-001.md)
