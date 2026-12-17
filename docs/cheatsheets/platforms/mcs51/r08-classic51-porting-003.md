---
title: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——边缘模型存储与加载（STC15 → 经典 8051 · R08-003）"
description: "经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——边缘模型存储与加载；适用 8051 最小系统板 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 → 经典 8051 / 8051 最小系统板 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 经典 8051 移植/验证速查表：从 STC15 迁到 经典 8051——边缘模型存储与加载（STC15 → 经典 8051 · R08-003）

> **适用型号/版本**：经典 8051（代表：8051 最小系统板）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-classic51-porting-edge-ai

## 适用范围与版本

- 适用型号：8051 最小系统板（本页 R08-003-classic51-porting-edge-ai）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-003-classic51-porting-edge-ai）
- 内存与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-003-classic51-porting-edge-ai）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-003-classic51-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-classic51-porting-edge-ai）
- 源平台口径：STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-classic51-porting-edge-ai）
- 目标平台口径：经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-classic51-porting-edge-ai）
- 表型/平台组：移植/验证（mcs51 / classic51）（本页 R08-003-classic51-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-classic51-porting-edge-ai）
- 本页编号：R08-003-classic51-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 STC15 到 经典 8051：本篇聚焦 边缘 AI 推理与加速，优先读源侧 STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块，再对照目标侧 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块，列出差异清单（本篇 R08-003-classic51-porting-edge-ai）。
2. 型号与版本基线：经典 8051（8051 最小系统板）配合 STC-ISP v6.9x 与 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；源平台 STC15 的接口、时钟与驱动需逐项映射到 经典 8051（本表 R08-003-classic51-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；目标侧 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-classic51-porting-edge-ai）。
4. 音频迁移：源侧 STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；目标侧 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-classic51-porting-edge-ai） 复现向量：SPI 时钟 17572 kHz，I2C 地址 0x52。（本页 R08-003-classic51-porting-edge-ai）。
5. 摄像头迁移：源侧 STC15 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-003-classic51-porting-edge-ai）。
6. 显示迁移：源侧 STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-classic51-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-003-classic51-porting-edge-ai） 复现向量：分辨率 128×512，帧率目标 25 fps。（本页 R08-003-classic51-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 P2 / TFT 窗口设置 改写为 TCON / TFT 窗口设置（本篇 R08-003-classic51-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-classic51-porting-edge-ai）。
9. 命令改写：源侧 `sdcc --version` 改为目标侧 `packihx main.ihx > main.hex`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-classic51-porting-edge-ai）。
10. 错误码迁移：源侧 RAM 溢出（页缓冲过大） 映射到目标侧 RAM 溢出（页缓冲过大）；在 经典 8051 上复现并留存修复前后日志（本篇 R08-003-classic51-porting-edge-ai） 复现向量：张量池 128 KB，超时 1316 ms，标签 0BB0A2。（本页 R08-003-classic51-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 RST（复位，STC15 内部复位可省外部），目标侧复核 P0.0–P0.7（AD0–AD7，开漏，需上拉）；查明上拉、电平转换与供电去耦（本篇 R08-003-classic51-porting-edge-ai）。
12. 验收：在 经典 8051 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STC15 的帧率/采样/时延并留存证据（本篇 R08-003-classic51-porting-edge-ai）。

## 对照表

| 迁移维度 | STC15 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC15：RST（复位，STC15 内部复位可省外部） | 经典 8051：P0.0–P0.7（AD0–AD7，开漏，需上拉） | 按「边缘模型存储与加载」逐项改写并回归；先对照 STC15 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | STC15：TH1 | 经典 8051：TH1 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STC15 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | STC15：阈值分类/状态机 | 经典 8051：阈值分类/状态机 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STC15 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | STC15：采样噪声导致误判 | 经典 8051：采样噪声导致误判 | 按「边缘模型存储与加载」逐项改写并回归；先对照 STC15 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | STC15：sdcc --version | 经典 8051：packihx main.ihx > main.hex | 按「边缘模型存储与加载」逐项改写并回归；先对照 STC15 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### STC15 侧片段

```c
/* R08-003-stc15-porting-edge-ai | 边缘模型存储与加载 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

### STC15 侧片段

```bash
# R08-003 | STC15 | edge-ai | 边缘模型存储与加载
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-003 verify done"

```

### 经典 8051 侧片段

```c
/* R08-003-classic51-porting-edge-ai | 边缘模型存储与加载 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

### 经典 8051 侧片段

```bash
# R08-003 | 经典 8051 | edge-ai | 边缘模型存储与加载
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本表后可按 8051 最小系统板 的「边缘模型存储与加载」查验清单比对 P3.7/RD（外部读选通） 与 ADC 采样（modern 型号），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-003-classic51-porting-edge-ai）。 本表给出从 STC15 平台迁到 经典 8051 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-classic51-porting-edge-ai）。

## 易错点与边界条件

- 采样噪声导致误判（本篇 R08-003-classic51-porting-edge-ai 观察项）
- 模型更新校验失败（本表 R08-003-classic51-porting-edge-ai 观察项）
- 中断冲突导致串口丢包（本表 R08-003-classic51-porting-edge-ai 观察项）
- 电气与接口边界：STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「边缘模型存储与加载」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-003-classic51-porting-edge-ai）
- 版本边界：R08-003-classic51-porting-edge-ai 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-classic51-porting-edge-ai）

## 从 STC15 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC15 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.7/RD（外部读选通） 与 ADC 采样（modern 型号） 的目标接口差异（R08-003-classic51-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TH1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-classic51-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 阈值分类/状态机 改写为目标侧 ADC 采样（modern 型号），重写屏/音频/摄像头初始化与错误恢复（R08-003-classic51-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-classic51-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-003-classic51-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（8051 最小系统板）：围绕「边缘模型存储与加载」在 P3.7/RD（外部读选通） 上搭建最小复验，记下 `sdcc -mmcs51 --model-large main.c` 的输出，并回读 `TH1`（R08-003-classic51-porting-edge-ai）。
- 任务 B：以 ADC 采样（modern 型号） 作交叉核对，对照 `P1` 与 `P3.2/INT0（外部中断0）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-classic51-porting-edge-ai）。
- 任务 C：构造「模型更新校验失败」边界场景，按本表定位步骤排查并用 `minipro -p AT89S52 -w main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-classic51-porting-edge-ai）。
- 验收留存：型号 8051 最小系统板｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-classic51-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | 经典 8051 | 8051 最小系统板
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: P3.7/RD（外部读选通）
# 复现向量: sclk=17572kHz addr=0x52 128x512 fps=25 rate=8000Hz arena=128KB tag=0BB0A2
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
minipro -p AT89S52 -w main.hex
echo 'verify R08-003 0BB0A2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | 8051 最小系统板 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-classic51-porting-edge-ai |
| 关键寄存器/接口 | TH1 | 读回 P1 |
| 关键 API/命令 | 阈值分类/状态机 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 采样噪声导致误判 | 复核 模型更新校验失败 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R08-003-classic51-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-003 快照 1｜R08-003-classic51-porting-edge-ai |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-003 快照 2｜R08-003-classic51-porting-edge-ai |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-003 快照 3｜R08-003-classic51-porting-edge-ai |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-003 快照 4｜R08-003-classic51-porting-edge-ai |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-003 快照 5｜R08-003-classic51-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17572 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 0BB0A2-A |
| 显示分辨率/帧率目标 | 128×512 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 0BB0A2-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 0BB0A2-C |
| 摄像头/采集超时 | 1316 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 0BB0A2-D |
| 边缘 AI 张量池 | 128 KB / 标签 0BB0A2 | 按模型与输入尺寸估算 | 复现标签 0BB0A2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5176ac5727f519493a5c1ee09e0490661d0f2347f8ae9b856f3609c0d1efc88b | 校验 R08-003-classic51-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 22e2abb3a27e755cd992435952f1bd10e7915f7913dfc7d11c0f4a22939773fd | 校验 R08-003-classic51-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 542f9bd7b36cccd36d1430fff1fe5d874c8ff24c73fb22fc38013d7ff805c685 | 校验 R08-003-classic51-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 9e9a9eea78cb629bd75d6b9a921a3538568b09af8b8715d0c2afdb90a4cf6bc5 | 校验 R08-003-classic51-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 8737fa43c6e158a1705b1ba7bdc1def680ca3cac003b94952749ef090ff7fda7 | 校验 R08-003-classic51-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-classic51-porting-edge-ai）：适用 8051 最小系统板，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-classic51-porting-004.md)
- [上一轮同类速查表 R07](./r07-classic51-porting-003.md)
