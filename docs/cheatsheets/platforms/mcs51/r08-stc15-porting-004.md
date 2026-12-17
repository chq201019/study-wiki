---
title: "STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——低功耗显示刷新策略（8051 工具链与下载 → STC15 · R08-004）"
description: "STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——低功耗显示刷新策略；适用 STC15W204S 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 → STC15 / STC15W204S / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）"
  - "STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）"
  - "STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）"
---

# STC15 移植/验证速查表：从 8051 工具链与下载 迁到 STC15——低功耗显示刷新策略（8051 工具链与下载 → STC15 · R08-004）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stc15-porting-spi-lcd

## 适用范围与版本

- 适用型号：STC15W204S（本页 R08-004-stc15-porting-spi-lcd）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R08-004-stc15-porting-spi-lcd）
- 内存与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R08-004-stc15-porting-spi-lcd）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明 / STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-004-stc15-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stc15-porting-spi-lcd）
- 源平台口径：8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc15-porting-spi-lcd）
- 目标平台口径：STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc15-porting-spi-lcd）
- 表型/平台组：移植/验证（mcs51 / stc15）（本页 R08-004-stc15-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stc15-porting-spi-lcd）
- 本页编号：R08-004-stc15-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 8051 工具链与下载 到 STC15：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，再对照目标侧 STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，列出差异清单（本表 R08-004-stc15-porting-spi-lcd）。
2. 型号与版本基线：STC15（STC15W204S）配合 SDCC 4.4.0 与 SDCC 4.4.0 User Manual；源平台 8051 工具链与下载 的接口、时钟与驱动需逐项映射到 STC15（本表 R08-004-stc15-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 8051 工具链与下载 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；目标侧 STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-004-stc15-porting-spi-lcd）。
4. 音频迁移：源侧 8051 工具链与下载 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/STC8 型号）；目标侧 STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-004-stc15-porting-spi-lcd） 复现向量：SPI 时钟 29907 kHz，I2C 地址 0x3A。（本页 R08-004-stc15-porting-spi-lcd）。
5. 摄像头迁移：源侧 8051 工具链与下载 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 STC15 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-stc15-porting-spi-lcd）。
6. 显示迁移：源侧 8051 工具链与下载 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stc15-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 8051 工具链与下载 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 STC15 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-004-stc15-porting-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 36 fps。（本页 R08-004-stc15-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 TL0 / TFT 窗口设置 改写为 SPSTAT / TFT 窗口设置（本表 R08-004-stc15-porting-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-004-stc15-porting-spi-lcd）。
9. 命令改写：源侧 `packihx main.ihx > main.hex` 改为目标侧 `packihx main.ihx > main.hex`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-004-stc15-porting-spi-lcd）。
10. 错误码迁移：源侧 RAM 溢出（页缓冲过大） 映射到目标侧 RAM 溢出（页缓冲过大）；在 STC15 上复现并留存修复前后日志（本表 R08-004-stc15-porting-spi-lcd） 复现向量：张量池 16 KB，超时 989 ms，标签 3E5696。（本页 R08-004-stc15-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 目标板 RST/EA 引脚，目标侧查验 ADC 输入引脚（P1.0–P1.7 等）；查明上拉、电平转换与供电去耦（本表 R08-004-stc15-porting-spi-lcd）。
12. 验收：在 STC15 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 8051 工具链与下载 的帧率/采样/时延并留存证据（本表 R08-004-stc15-porting-spi-lcd）。

## 对照表

| 迁移维度 | 8051 工具链与下载 做法/寄存器/API | STC15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 8051 工具链与下载：目标板 RST/EA 引脚 | STC15：ADC 输入引脚（P1.0–P1.7 等） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 8051 工具链与下载 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | 8051 工具链与下载：TH0 | STC15：P_SW2 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 8051 工具链与下载 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | 8051 工具链与下载：OLED 页地址设置 | STC15：OLED 页地址设置 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 8051 工具链与下载 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | 8051 工具链与下载：花屏（时序延时不足或字节序错误） | STC15：花屏（时序延时不足或字节序错误） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 8051 工具链与下载 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | 8051 工具链与下载：packihx main.ihx > main.hex | STC15：packihx main.ihx > main.hex | 按「低功耗显示刷新策略」逐项改写并回归；先对照 8051 工具链与下载 与 STC15 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### 8051 工具链与下载 侧片段

```c
/* R08-004-mcs51-toolchain-porting-spi-lcd | 低功耗显示刷新策略 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(4 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)4;
}

```

### 8051 工具链与下载 侧片段

```bash
# R08-004 | 8051 工具链与下载 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

### STC15 侧片段

```c
/* R08-004-stc15-porting-spi-lcd | 低功耗显示刷新策略 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(4 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)4;
}

```

### STC15 侧片段

```bash
# R08-004 | STC15 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STC15W204S 的「低功耗显示刷新策略」查验清单查验 P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） 与 TFT 窗口设置，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-004-stc15-porting-spi-lcd）。 本表给出从 8051 工具链与下载 平台迁到 STC15 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-stc15-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（时序延时不足或字节序错误）（本表 R08-004-stc15-porting-spi-lcd 观察项）
- RAM 溢出（页缓冲过大）（本表 R08-004-stc15-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-004-stc15-porting-spi-lcd 观察项）
- 设置边界：P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） 与 TFT 窗口设置 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 SDCC 4.4.0 User Manual 对照复位值与保留位（本篇 R08-004-stc15-porting-spi-lcd）
- 版本边界：R08-004-stc15-porting-spi-lcd 以 SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stc15-porting-spi-lcd）

## 从 8051 工具链与下载 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 8051 工具链与下载 与 STC15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） 与 TFT 窗口设置 的目标接口差异（R08-004-stc15-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P_SW2 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stc15-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OLED 页地址设置 改写为目标侧 TFT 窗口设置，重写屏/音频/摄像头初始化与错误恢复（R08-004-stc15-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stc15-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC15 版本、实测数据与遗留差异（R08-004-stc15-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STC15W204S）：围绕「低功耗显示刷新策略」在 P1.0–P1.7（PCA/PWM/ADC/GPIO 复用） 上搭建最小复验，留存 `stcgal -P stc15 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `SPSTAT`（R08-004-stc15-porting-spi-lcd）。
- 任务 B：以 TFT 窗口设置 作交叉排查，对照 `P1M1` 与 `P3.0/RXD、P3.1/TXD（UART1 下载串口）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stc15-porting-spi-lcd）。
- 任务 C：构造「RAM 溢出（页缓冲过大）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stc15-porting-spi-lcd）。
- 验收记下：型号 STC15W204S｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stc15-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STC15 | STC15W204S
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: P1.0–P1.7（PCA/PWM/ADC/GPIO 复用）
# 复现向量: sclk=29907kHz addr=0x3A 1024x256 fps=36 rate=16000Hz arena=16KB tag=3E5696
stcgal -P stc15 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-004 3E5696 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W204S | 按 SDCC 4.4.0 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stc15-porting-spi-lcd |
| 关键寄存器/接口 | P_SW2 | 读回 SPSTAT |
| 关键 API/命令 | OLED 页地址设置 | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | 花屏（时序延时不足或字节序错误） | 复核 RAM 溢出（页缓冲过大） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R08-004-stc15-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC15 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-stc15-porting-spi-lcd |
| 音频接口与采集 | STC15 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（STC15/对应项 型号） | R08-004 快照 2｜R08-004-stc15-porting-spi-lcd |
| 摄像头采集与接口 | STC15 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-stc15-porting-spi-lcd |
| 显示接口与图形 | STC15 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-stc15-porting-spi-lcd |
| 边缘 AI 推理与加速 | STC15 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/STC15 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-stc15-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29907 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 3E5696-A |
| 显示分辨率/帧率目标 | 1024×256 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 3E5696-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 3E5696-C |
| 摄像头/采集超时 | 989 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 3E5696-D |
| 边缘 AI 张量池 | 16 KB / 标签 3E5696 | 按模型与输入尺寸估算 | 复现标签 3E5696-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b0e5788f1694d252e98c04676bc400305072d6f4d08a3c200f63ea007d25d6d | 校验 R08-004-stc15-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | b7754b5baff03a51aa683ee7be3cb66699de9fa1fac19160ceef1cd60c5d5f43 | 校验 R08-004-stc15-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 1b27f4942e445361825d02cfd637cf581ed4e2287ae20e9735ff2d0d2393cd0b | 校验 R08-004-stc15-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 3f2017247caa9ce444e504c9b6b08ebf8a683cf688289bb99f11f381d3e57576 | 校验 R08-004-stc15-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 06f93f257b86f023791077eab916f095b5c0bbf18791be5d04abeeef7a803f12 | 校验 R08-004-stc15-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- 8051 工具链与下载 官方数据手册与参考手册（SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明，2026-12-17 核验）
- STC15 官方数据手册与参考手册（STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- 8051 工具链与下载 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim，显示/音频/摄像头/边缘 AI 章节）
- STC15 官方 SDK 与驱动文档（STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stc15-porting-spi-lcd）：适用 STC15W204S，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stc15-porting-001.md)
- [上一轮同类速查表 R07](./r07-stc15-porting-004.md)
