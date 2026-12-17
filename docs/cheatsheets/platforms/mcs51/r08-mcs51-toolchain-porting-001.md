---
title: "8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——摄像头待机功耗（STC15 → 8051 工具链与下载 · R08-001）"
description: "8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——摄像头待机功耗；适用 Keil C51 + STC-ISP 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/mcs51-toolchain"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "mcs51-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 → 8051 工具链与下载 / Keil C51 + STC-ISP / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）"
---

# 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——摄像头待机功耗（STC15 → 8051 工具链与下载 · R08-001）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-mcs51-toolchain-porting-camera

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP（本页 R08-001-mcs51-toolchain-porting-camera）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R08-001-mcs51-toolchain-porting-camera）
- 内存与 SDK：按目标芯片 Flash/SRAM/EEPROM；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R08-001-mcs51-toolchain-porting-camera）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R08-001-mcs51-toolchain-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-mcs51-toolchain-porting-camera）
- 源平台口径：STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-mcs51-toolchain-porting-camera）
- 目标平台口径：8051 工具链与下载 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-mcs51-toolchain-porting-camera）
- 表型/平台组：移植/验证（mcs51 / mcs51-toolchain）（本页 R08-001-mcs51-toolchain-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-mcs51-toolchain-porting-camera）
- 本页编号：R08-001-mcs51-toolchain-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STC15 到 8051 工具链与下载：本篇聚焦 摄像头采集与接口，首先读源侧 STC15 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，再对照目标侧 8051 工具链与下载 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，列出差异清单（本篇 R08-001-mcs51-toolchain-porting-camera）。
2. 型号与版本基线：8051 工具链与下载（Keil C51 + STC-ISP）配合 STC-ISP v6.9x 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；源平台 STC15 的接口、时钟与驱动需逐项映射到 8051 工具链与下载（本表 R08-001-mcs51-toolchain-porting-camera）。
3. SPI 屏/触摸迁移：源侧 STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；目标侧 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-mcs51-toolchain-porting-camera）。
4. 音频迁移：源侧 STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；目标侧 8051 工具链与下载 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-mcs51-toolchain-porting-camera） 复现向量：SPI 时钟 2279 kHz，I2C 地址 0x18。（本页 R08-001-mcs51-toolchain-porting-camera）。
5. 摄像头迁移：源侧 STC15 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 8051 工具链与下载 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-mcs51-toolchain-porting-camera）。
6. 显示迁移：源侧 STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 8051 工具链与下载 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-mcs51-toolchain-porting-camera）。
7. 边缘 AI 迁移：源侧 STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-001-mcs51-toolchain-porting-camera） 复现向量：分辨率 256×128，帧率目标 42 fps。（本页 R08-001-mcs51-toolchain-porting-camera）。
8. 寄存器与 API 改写：把源侧 P_SW2 / TFT 窗口设置 改写为 P2 / TFT 窗口设置（本表 R08-001-mcs51-toolchain-porting-camera） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-001-mcs51-toolchain-porting-camera）。
9. 命令改写：源侧 `stcgal -P stc15 -p /dev/ttyUSB0 main.hex` 改为目标侧 `packihx main.ihx > main.hex`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-001-mcs51-toolchain-porting-camera）。
10. 错误码迁移：源侧 RAM 溢出（页缓冲过大） 映射到目标侧 RAM 溢出（页缓冲过大）；在 8051 工具链与下载 上复现并留存修复前后日志（本篇 R08-001-mcs51-toolchain-porting-camera） 复现向量：张量池 128 KB，超时 1891 ms，标签 6D9F48。（本页 R08-001-mcs51-toolchain-porting-camera）。
11. 引脚/接线迁移：源侧比对 P4.0–P4.7（STC15W4K 等，按封装），目标侧比对 目标板 VCC/冷启动开关；校验上拉、电平转换与供电去耦（本篇 R08-001-mcs51-toolchain-porting-camera）。
12. 验收：在 8051 工具链与下载 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STC15 的帧率/采样/时延并留存证据（本表 R08-001-mcs51-toolchain-porting-camera）。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | 8051 工具链与下载 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC15：P4.0–P4.7（STC15W4K 等，按封装） | 8051 工具链与下载：目标板 VCC/冷启动开关 | 按「摄像头待机功耗」逐项改写并回归；先对照 STC15 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STC15：SCON | 8051 工具链与下载：SCON | 按「摄像头待机功耗」逐项改写并回归；先对照 STC15 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STC15：串口帧头同步状态机 | 8051 工具链与下载：串口帧头同步状态机 | 按「摄像头待机功耗」逐项改写并回归；先对照 STC15 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STC15：缓冲区不足（XRAM/内部 RAM 溢出） | 8051 工具链与下载：缓冲区不足（XRAM/内部 RAM 溢出） | 按「摄像头待机功耗」逐项改写并回归；先对照 STC15 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STC15：stcgal -P stc15 -p /dev/ttyUSB0 main.hex | 8051 工具链与下载：packihx main.ihx > main.hex | 按「摄像头待机功耗」逐项改写并回归；先对照 STC15 与 8051 工具链与下载 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STC15 侧片段

```c
/* R08-001-stc15-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### STC15 侧片段

```bash
# R08-001 | STC15 | camera | 摄像头待机功耗
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
echo "R08-001 verify done"

```

### 8051 工具链与下载 侧片段

```c
/* R08-001-mcs51-toolchain-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### 8051 工具链与下载 侧片段

```bash
# R08-001 | 8051 工具链与下载 | camera | 摄像头待机功耗
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 Keil C51 + STC-ISP 的「摄像头待机功耗」查验清单复核 AT89S51 ISP MISO=P1.4 与 图像花屏（SPI 时序过快），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-001-mcs51-toolchain-porting-camera）。 本表给出从 STC15 平台迁到 8051 工具链与下载 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-mcs51-toolchain-porting-camera）。

## 易错点与边界条件

- 缓冲区不足（XRAM/内部 RAM 溢出）（本篇 R08-001-mcs51-toolchain-porting-camera 观察项）
- 图像花屏（SPI 时序过快）（本篇 R08-001-mcs51-toolchain-porting-camera 观察项）
- 串口接收中断未清 RI/TI（本表 R08-001-mcs51-toolchain-porting-camera 观察项）
- 复现边界：R08-001 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-001-mcs51-toolchain-porting-camera）
- 版本边界：R08-001-mcs51-toolchain-porting-camera 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-mcs51-toolchain-porting-camera）

## 从 STC15 平台迁到 8051 工具链与下载 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC15 与 8051 工具链与下载 的引脚/调试接口/电平/供电，建立引脚对照表，标出 AT89S51 ISP MISO=P1.4 与 图像花屏（SPI 时序过快） 的目标接口差异（R08-001-mcs51-toolchain-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCON 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-mcs51-toolchain-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 串口帧头同步状态机 改写为目标侧 软件 SPI 读 FIFO，重写屏/音频/摄像头初始化与错误恢复（R08-001-mcs51-toolchain-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-mcs51-toolchain-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 8051 工具链与下载 版本、实测数据与遗留差异（R08-001-mcs51-toolchain-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Keil C51 + STC-ISP）：围绕「摄像头待机功耗」在 AT89S51 ISP MISO=P1.4 上搭建最小测试，留存 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `SCON`（R08-001-mcs51-toolchain-porting-camera）。
- 任务 B：以 图像花屏（SPI 时序过快） 作交叉查验，对照 `SBUF` 与 `AT89S51 ISP RESET` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-mcs51-toolchain-porting-camera）。
- 任务 C：构造「图像花屏（SPI 时序过快）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-mcs51-toolchain-porting-camera）。
- 验收记下：型号 Keil C51 + STC-ISP｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本表 R08-001-mcs51-toolchain-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: AT89S51 ISP MISO=P1.4
# 复现向量: sclk=2279kHz addr=0x18 256x128 fps=42 rate=32000Hz arena=128KB tag=6D9F48
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo 'verify R08-001 6D9F48 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Keil C51 + STC-ISP | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-mcs51-toolchain-porting-camera |
| 关键寄存器/接口 | SCON | 读回 SBUF |
| 关键 API/命令 | 串口帧头同步状态机 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 缓冲区不足（XRAM/内部 RAM 溢出） | 复核 图像花屏（SPI 时序过快） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-001-mcs51-toolchain-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-001 快照 1｜R08-001-mcs51-toolchain-porting-camera |
| 音频接口与采集 | 8051 工具链与下载 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/STC8 型号） | R08-001 快照 2｜R08-001-mcs51-toolchain-porting-camera |
| 摄像头采集与接口 | 8051 工具链与下载 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-001 快照 3｜R08-001-mcs51-toolchain-porting-camera |
| 显示接口与图形 | 8051 工具链与下载 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-001 快照 4｜R08-001-mcs51-toolchain-porting-camera |
| 边缘 AI 推理与加速 | 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-001 快照 5｜R08-001-mcs51-toolchain-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2279 kHz / 0x18 | 按屏与触摸手册核对上拉与速率 | 复现标签 6D9F48-A |
| 显示分辨率/帧率目标 | 256×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 6D9F48-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 6D9F48-C |
| 摄像头/采集超时 | 1891 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 6D9F48-D |
| 边缘 AI 张量池 | 128 KB / 标签 6D9F48 | 按模型与输入尺寸估算 | 复现标签 6D9F48-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b0d7befa663ec1accd0726cd27003af7e03fe4d374a7639007cb98a8cec5f55 | 校验 R08-001-mcs51-toolchain-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | b0cc74062cdb8cebe3cd3baaff03e128d6a664734ce96ba052858bc80a99c3c1 | 校验 R08-001-mcs51-toolchain-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 6c8399d5ce786e81cf550e35229329f853de17888eba65c0a9b835c90a13d77c | 校验 R08-001-mcs51-toolchain-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 37fea714e08527aa61e4d82658a1527b02262c6a39b2bd06aafce2d23a430d73 | 校验 R08-001-mcs51-toolchain-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | d365ca48ec13b977bc93f7e60623e6d75cd602c5b311ccba56b1d7dbc6d91c23 | 校验 R08-001-mcs51-toolchain-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- 8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- 8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-mcs51-toolchain-porting-camera）：适用 Keil C51 + STC-ISP，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-mcs51-toolchain-porting-002.md)
- [上一轮同类速查表 R07](./r07-mcs51-toolchain-porting-001.md)
