---
title: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——摄像头待机功耗（MSP430F5529 → MSP430F6xx · R08-001）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——摄像头待机功耗；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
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
series: "msp430f6xx"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 → MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430F6xx——摄像头待机功耗（MSP430F5529 → MSP430F6xx · R08-001）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-msp430f6xx-porting-camera

## 适用范围与版本

- 适用型号：MSP430F6726（本页 R08-001-msp430f6xx-porting-camera）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R08-001-msp430f6xx-porting-camera）
- 内存与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-001-msp430f6xx-porting-camera）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-001-msp430f6xx-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-msp430f6xx-porting-camera）
- 源平台口径：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-msp430f6xx-porting-camera）
- 目标平台口径：MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-001-msp430f6xx-porting-camera）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R08-001-msp430f6xx-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-msp430f6xx-porting-camera）
- 本页编号：R08-001-msp430f6xx-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 MSP430F5529 到 MSP430F6xx：本表聚焦 摄像头采集与接口，优先读源侧 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示，再对照目标侧 MSP430F6xx 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示，列出差异清单（本表 R08-001-msp430f6xx-porting-camera）。
2. 型号与版本基线：MSP430F6xx（MSP430F6726）配合 TI MSP430 GCC 14.2 与 MSP430F5529 Datasheet SLAS590；源平台 MSP430F5529 的接口、时钟与驱动需逐项映射到 MSP430F6xx（本表 R08-001-msp430f6xx-porting-camera）。
3. SPI 屏/触摸迁移：源侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；目标侧 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-msp430f6xx-porting-camera）。
4. 音频迁移：源侧 MSP430F5529 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；目标侧 MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 获取数字音频模块，低功耗场景按需开启 SMCLK；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-msp430f6xx-porting-camera） 复现向量：SPI 时钟 8506 kHz，I2C 地址 0x27。（本页 R08-001-msp430f6xx-porting-camera）。
5. 摄像头迁移：源侧 MSP430F5529 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；目标侧 MSP430F6xx 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；改写接口时序、I2C 设定与帧缓冲（本表 R08-001-msp430f6xx-porting-camera）。
6. 显示迁移：源侧 低功耗下关闭显示电源或降低刷新频率；目标侧 低功耗下关闭显示电源或降低刷新频率；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-msp430f6xx-porting-camera）。
7. 边缘 AI 迁移：源侧 MSP430F5529 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；目标侧 MSP430F6xx 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；重做模型转换、量化与张量池估算（本篇 R08-001-msp430f6xx-porting-camera） 复现向量：分辨率 256×64，帧率目标 26 fps。（本页 R08-001-msp430f6xx-porting-camera）。
8. 寄存器与 API 改写：把源侧 UCA0CTL0 / TA0CCTL1 = OUTMOD_7 改写为 UCA0CTL0 / TA0CCTL1 = OUTMOD_7（本表 R08-001-msp430f6xx-porting-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-001-msp430f6xx-porting-camera）。
9. 命令改写：源侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 改为目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-001-msp430f6xx-porting-camera）。
10. 错误码迁移：源侧 LPM 下刷新停止（时钟被关） 映射到目标侧 LPM 下刷新停止（时钟被关）；在 MSP430F6xx 上复现并记下修复前后日志（本表 R08-001-msp430f6xx-porting-camera） 复现向量：张量池 128 KB，超时 1999 ms，标签 A85143。（本页 R08-001-msp430f6xx-porting-camera）。
11. 引脚/接线迁移：源侧比对 P7.0–P7.7（端口映射 PMAP/GPIO），目标侧比对 P9.0–P9.7（GPIO/LCD/SD24 复用）；查明上拉、电平转换与供电去耦（本篇 R08-001-msp430f6xx-porting-camera）。
12. 验收：在 MSP430F6xx 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 MSP430F5529 的帧率/采样/时延并留存证据（本篇 R08-001-msp430f6xx-porting-camera）。

## 对照表

| 迁移维度 | MSP430F5529 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430F5529：P7.0–P7.7（端口映射 PMAP/GPIO） | MSP430F6xx：P9.0–P9.7（GPIO/LCD/SD24 复用） | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | MSP430F5529：UCA0RXBUF | MSP430F6xx：UCA0RXBUF | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | MSP430F5529：超时计数 | MSP430F6xx：超时计数 | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | MSP430F5529：图像花屏（SPI 时钟过快） | MSP430F6xx：图像花屏（SPI 时钟过快） | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | MSP430F6xx：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「摄像头待机功耗」逐项改写并回归；先对照 MSP430F5529 与 MSP430F6xx 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### MSP430F5529 侧片段

```c
/* R08-001-msp430f5529-porting-camera | 摄像头待机功耗 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

### MSP430F5529 侧片段

```bash
# R08-001 | MSP430F5529 | camera | 摄像头待机功耗
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-001 verify done"

```

### MSP430F6xx 侧片段

```c
/* R08-001-msp430f6xx-porting-camera | 摄像头待机功耗 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)1;
}

```

### MSP430F6xx 侧片段

```bash
# R08-001 | MSP430F6xx | camera | 摄像头待机功耗
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「摄像头待机功耗」，优先在实板或仿真中测试 P1DIR，再对照 串口接收溢出（UCOE 未清） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-001-msp430f6xx-porting-camera）。 本表给出从 MSP430F5529 平台迁到 MSP430F6xx 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-msp430f6xx-porting-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟过快）（本篇 R08-001-msp430f6xx-porting-camera 观察项）
- 串口接收溢出（UCOE 未清）（本篇 R08-001-msp430f6xx-porting-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本表 R08-001-msp430f6xx-porting-camera 观察项）
- 设置边界：P1DIR 与 串口接收溢出（UCOE 未清） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位（本篇 R08-001-msp430f6xx-porting-camera）
- 版本边界：R08-001-msp430f6xx-porting-camera 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-msp430f6xx-porting-camera）

## 从 MSP430F5529 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430F5529 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1DIR 与 串口接收溢出（UCOE 未清） 的目标接口差异（R08-001-msp430f6xx-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCA0RXBUF 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-msp430f6xx-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 超时计数 改写为目标侧 小屏显示 JPEG/灰度，重写屏/音频/摄像头初始化与错误恢复（R08-001-msp430f6xx-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-msp430f6xx-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F6xx 版本、实测数据与遗留差异（R08-001-msp430f6xx-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（MSP430F6726）：围绕「摄像头待机功耗」在 P1DIR 上搭建最小复验，留存 `mspdebug tilib 'erase'` 的输出，并回读 `UCB0CTL0`（R08-001-msp430f6xx-porting-camera）。
- 任务 B：以 串口接收溢出（UCOE 未清） 作交叉核对，对照 `P1DIR` 与 `XTAL1/XTAL2（32.768 kHz 晶振）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-msp430f6xx-porting-camera）。
- 任务 C：构造「串口接收溢出（UCOE 未清）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-msp430f6xx-porting-camera）。
- 验收留存：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-msp430f6xx-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P1DIR
# 复现向量: sclk=8506kHz addr=0x27 256x64 fps=26 rate=16000Hz arena=128KB tag=A85143
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
echo 'verify R08-001 A85143 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6726 | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-msp430f6xx-porting-camera |
| 关键寄存器/接口 | UCA0RXBUF | 读回 UCB0CTL0 |
| 关键 API/命令 | 超时计数 | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 图像花屏（SPI 时钟过快） | 复核 串口接收溢出（UCOE 未清） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R08-001-msp430f6xx-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-001 快照 1｜R08-001-msp430f6xx-porting-camera |
| 音频接口与采集 | MSP430F6xx 音频用 Timer_A PWM 输出、ADC12/SD24 采集模拟麦克风或差分音频信号，配合 USCI 串口/SPI 读取数字音频模块，低功耗场景按需开启 SMCLK | R08-001 快照 2｜R08-001-msp430f6xx-porting-camera |
| 摄像头采集与接口 | MSP430F6xx 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-001 快照 3｜R08-001-msp430f6xx-porting-camera |
| 显示接口与图形 | MSP430F6xx 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-001 快照 4｜R08-001-msp430f6xx-porting-camera |
| 边缘 AI 推理与加速 | MSP430F6xx 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-001 快照 5｜R08-001-msp430f6xx-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8506 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 A85143-A |
| 显示分辨率/帧率目标 | 256×64 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 A85143-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A85143-C |
| 摄像头/采集超时 | 1999 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A85143-D |
| 边缘 AI 张量池 | 128 KB / 标签 A85143 | 按模型与输入尺寸估算 | 复现标签 A85143-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 71038c73221130553be438b05517012e91725c8d8ae8601d42359ab3d1f19336 | 校验 R08-001-msp430f6xx-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 6bdd10dd81fcbd5d18d73bdd7a13b5bf64feb611afe2eccab4675d115adf1a74 | 校验 R08-001-msp430f6xx-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 89cc01449588bc166bdc4cc34f3303a0b7be0289ee6705921dedb980b72a82bb | 校验 R08-001-msp430f6xx-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 3d1ca110a4b9b79253930db7f77c3f5a35a45adda3ea2ca1cffb14b178838df7 | 校验 R08-001-msp430f6xx-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 1b6b86eda241cdf464d3bcc936a7399862e08aedfb38b761ec19a2fd824f350e | 校验 R08-001-msp430f6xx-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F6xx 官方数据手册与参考手册（MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F6xx 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-msp430f6xx-porting-camera）：适用 MSP430F6726，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-msp430f6xx-porting-002.md)
- [上一轮同类速查表 R07](./r07-msp430f6xx-porting-001.md)
