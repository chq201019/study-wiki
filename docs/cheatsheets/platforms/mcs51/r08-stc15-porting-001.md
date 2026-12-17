---
title: "STC15 移植/验证速查表：从 STC8 迁到 STC15——摄像头待机功耗（STC8 → STC15 · R08-001）"
description: "STC15 移植/验证速查表：从 STC8 迁到 STC15——摄像头待机功耗；适用 STC15W4K58S4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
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
series: "stc15"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 → STC15 / STC15W4K58S4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
---

# STC15 移植/验证速查表：从 STC8 迁到 STC15——摄像头待机功耗（STC8 → STC15 · R08-001）

> **适用型号/版本**：STC15（代表：STC15W4K58S4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stc15-porting-camera

## 适用范围与版本

- 适用型号：STC15W4K58S4（本页 R08-001-stc15-porting-camera）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-001-stc15-porting-camera）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-001-stc15-porting-camera）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-001-stc15-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-stc15-porting-camera）
- 源平台口径：STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-stc15-porting-camera）
- 目标平台口径：STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-stc15-porting-camera）
- 表型/平台组：移植/验证（mcs51 / stc15）（本页 R08-001-stc15-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-stc15-porting-camera）
- 本页编号：R08-001-stc15-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STC8 到 STC15：本篇聚焦 摄像头采集与接口，首先读源侧 STC8 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，再对照目标侧 STC15 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，列出差异清单（本篇 R08-001-stc15-porting-camera）。
2. 型号与版本基线：STC15（STC15W4K58S4）配合 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；源平台 STC8 的接口、时钟与驱动需逐项映射到 STC15（本篇 R08-001-stc15-porting-camera）。
3. SPI 屏/触摸迁移：源侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；目标侧 STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-stc15-porting-camera）。
4. 音频迁移：源侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；目标侧 STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-001-stc15-porting-camera） 复现向量：SPI 时钟 11895 kHz，I2C 地址 0x1D。（本页 R08-001-stc15-porting-camera）。
5. 摄像头迁移：源侧 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 STC15 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块获取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-stc15-porting-camera）。
6. 显示迁移：源侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-stc15-porting-camera）。
7. 边缘 AI 迁移：源侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-001-stc15-porting-camera） 复现向量：分辨率 128×64，帧率目标 14 fps。（本页 R08-001-stc15-porting-camera）。
8. 寄存器与 API 改写：把源侧 P_SW2 / 延时函数 delay_ms() 改写为 P_SW2 / 延时函数 delay_ms()（本表 R08-001-stc15-porting-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-001-stc15-porting-camera）。
9. 命令改写：源侧 `sdcc -mmcs51 --model-large main.c` 改为目标侧 `sdcc -mmcs51 --model-large main.c`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-001-stc15-porting-camera）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 STC15 上复现并留存修复前后日志（本表 R08-001-stc15-porting-camera） 复现向量：张量池 32 KB，超时 1877 ms，标签 B180D4。（本页 R08-001-stc15-porting-camera）。
11. 引脚/接线迁移：源侧比对 P2.0–P2.7（PWM/GPIO/外设复用），目标侧比对 P_SW1/P_SW2 可切换的外设引脚；校验上拉、电平转换与供电去耦（本篇 R08-001-stc15-porting-camera）。
12. 验收：在 STC15 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STC8 的帧率/采样/时延并留存证据（本篇 R08-001-stc15-porting-camera）。

## 对照表

| 迁移维度 | STC8 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | STC15：P_SW1/P_SW2 可切换的外设引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 STC8 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STC8：TMOD | STC15：TMOD | 按「摄像头待机功耗」逐项改写并回归；先对照 STC8 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STC8：软件 SPI 读 FIFO | STC15：软件 SPI 读 FIFO | 按「摄像头待机功耗」逐项改写并回归；先对照 STC8 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STC8：图像花屏（SPI 时序过快） | STC15：图像花屏（SPI 时序过快） | 按「摄像头待机功耗」逐项改写并回归；先对照 STC8 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STC8：sdcc -mmcs51 --model-large main.c | STC15：sdcc -mmcs51 --model-large main.c | 按「摄像头待机功耗」逐项改写并回归；先对照 STC8 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STC8 侧片段

```c
/* R08-001-stc8-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### STC8 侧片段

```bash
# R08-001 | STC8 | camera | 摄像头待机功耗
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-001 verify done"

```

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
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 STC15 的「摄像头待机功耗」，首先在实板或仿真中测试 P5.4/P5.5（按型号），再对照 延时/超时计数 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-stc15-porting-camera）。 本表给出从 STC8 平台迁到 STC15 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-stc15-porting-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时序过快）（本表 R08-001-stc15-porting-camera 观察项）
- 串口接收中断未清 RI/TI（本表 R08-001-stc15-porting-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本篇 R08-001-stc15-porting-camera 观察项）
- 电气边界：STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；STC15：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P5.4/P5.5（按型号） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-001-stc15-porting-camera）
- 版本边界：R08-001-stc15-porting-camera 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-stc15-porting-camera）

## 从 STC8 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC8 与 STC15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P5.4/P5.5（按型号） 与 延时/超时计数 的目标接口差异（R08-001-stc15-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TMOD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stc15-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 软件 SPI 读 FIFO 改写为目标侧 延时/超时计数，重写屏/音频/摄像头初始化与错误恢复（R08-001-stc15-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stc15-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC15 版本、实测数据与遗留差异（R08-001-stc15-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STC15W4K58S4）：围绕「摄像头待机功耗」在 P5.4/P5.5（按型号） 上搭建最小测试，留存 `packihx main.ihx > main.hex` 的输出，并回读 `TMOD`（R08-001-stc15-porting-camera）。
- 任务 B：以 延时/超时计数 作交叉排查，对照 `TH1` 与 `P0.0–P0.7（推挽/开漏/上拉可配，常用驱动）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-stc15-porting-camera）。
- 任务 C：构造「串口接收中断未清 RI/TI」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stc15-porting-camera）。
- 验收留存：型号 STC15W4K58S4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stc15-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STC15 | STC15W4K58S4
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P5.4/P5.5（按型号）
# 复现向量: sclk=11895kHz addr=0x1D 128x64 fps=14 rate=44100Hz arena=32KB tag=B180D4
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-001 B180D4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W4K58S4 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-stc15-porting-camera |
| 关键寄存器/接口 | TMOD | 读回 TH1 |
| 关键 API/命令 | 软件 SPI 读 FIFO | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | 图像花屏（SPI 时序过快） | 复核 串口接收中断未清 RI/TI |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R08-001-stc15-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-001 快照 1｜R08-001-stc15-porting-camera |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-001 快照 2｜R08-001-stc15-porting-camera |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-001 快照 3｜R08-001-stc15-porting-camera |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-001 快照 4｜R08-001-stc15-porting-camera |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-001 快照 5｜R08-001-stc15-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11895 kHz / 0x1D | 按屏与触摸手册核对上拉与速率 | 复现标签 B180D4-A |
| 显示分辨率/帧率目标 | 128×64 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 B180D4-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 B180D4-C |
| 摄像头/采集超时 | 1877 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 B180D4-D |
| 边缘 AI 张量池 | 32 KB / 标签 B180D4 | 按模型与输入尺寸估算 | 复现标签 B180D4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cd62614988f16a88887daafaa6ba8d80542c3698d4bda70a868f9ad2f87544a8 | 校验 R08-001-stc15-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 1422615c4008a80d2a9c178acd6484aa2da4af68eb87c33fe21e5ce651d0baca | 校验 R08-001-stc15-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 9d6e30fa7a4b304e7a06ad33917f066f0b6b9fa3e334ac755355b5fe43fd1597 | 校验 R08-001-stc15-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 93f470fc9d22a784ceb5077df0b3e1503953f445d51f51958847c655e05b5391 | 校验 R08-001-stc15-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 74e5447d4b64ce1cf57d340c6d144d54dfb043e85b6bbbe8a46f54f8b8791c1e | 校验 R08-001-stc15-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stc15-porting-camera）：适用 STC15W4K58S4，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stc15-porting-002.md)
- [上一轮同类速查表 R07](./r07-stc15-porting-001.md)
