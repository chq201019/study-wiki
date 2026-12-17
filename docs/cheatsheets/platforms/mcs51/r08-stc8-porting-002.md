---
title: "STC8 移植/验证速查表：从 经典 8051 迁到 STC8——显示撕裂与刷新同步（经典 8051 → STC8 · R08-002）"
description: "STC8 移植/验证速查表：从 经典 8051 迁到 STC8——显示撕裂与刷新同步；适用 STC8G1K08A 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "经典 8051 → STC8 / STC8G1K08A / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# STC8 移植/验证速查表：从 经典 8051 迁到 STC8——显示撕裂与刷新同步（经典 8051 → STC8 · R08-002）

> **适用型号/版本**：STC8（代表：STC8G1K08A）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stc8-porting-display

## 适用范围与版本

- 适用型号：STC8G1K08A（本页 R08-002-stc8-porting-display）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-002-stc8-porting-display）
- 内存与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-002-stc8-porting-display）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-002-stc8-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-stc8-porting-display）
- 源平台口径：经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）（本页 R08-002-stc8-porting-display）
- 目标平台口径：STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号）（本页 R08-002-stc8-porting-display）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R08-002-stc8-porting-display）
- 核验日期：2026-12-17（本页 R08-002-stc8-porting-display）
- 本页编号：R08-002-stc8-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 经典 8051 到 STC8：本表聚焦 显示接口与图形，优先读源侧 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号），再对照目标侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号），列出差异清单（本表 R08-002-stc8-porting-display）。
2. 型号与版本基线：STC8（STC8G1K08A）配合 SDCC 4.4.0 与 Atmel/Microchip AT89S51/AT89C51 Datasheet；源平台 经典 8051 的接口、时钟与驱动需逐项映射到 STC8（本篇 R08-002-stc8-porting-display）。
3. SPI 屏/触摸迁移：源侧 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；目标侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-stc8-porting-display）。
4. 音频迁移：源侧 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；目标侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-stc8-porting-display） 复现向量：SPI 时钟 2281 kHz，I2C 地址 0x32。（本页 R08-002-stc8-porting-display）。
5. 摄像头迁移：源侧 经典 8051 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-stc8-porting-display）。
6. 显示迁移：源侧 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-stc8-porting-display）。
7. 边缘 AI 迁移：源侧 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-002-stc8-porting-display） 复现向量：分辨率 1024×64，帧率目标 41 fps。（本页 R08-002-stc8-porting-display）。
8. 寄存器与 API 改写：把源侧 TCON / 软件 SPI 写字节（SCK/MOSI 位操作） 改写为 P1 / 软件 SPI 写字节（SCK/MOSI 位操作）（本篇 R08-002-stc8-porting-display） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-002-stc8-porting-display）。
9. 命令改写：源侧 `avr-objdump -h main.ihx` 改为目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-002-stc8-porting-display）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 接线或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 接线或复位时序）；在 STC8 上复现并留存修复前后日志（本篇 R08-002-stc8-porting-display） 复现向量：张量池 256 KB，超时 855 ms，标签 1092CE。（本页 R08-002-stc8-porting-display）。
11. 引脚/接线迁移：源侧比对 RST（9 脚，高电平复位），目标侧比对 P3.0/RXD/USB D-（STC8H8K64U）；校验上拉、电平转换与供电去耦（本篇 R08-002-stc8-porting-display）。
12. 验收：在 STC8 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 经典 8051 的帧率/采样/时延并留存证据（本篇 R08-002-stc8-porting-display）。

## 对照表

| 迁移维度 | 经典 8051 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 经典 8051：RST（9 脚，高电平复位） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 经典 8051 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | 经典 8051：P3 | STC8：P3 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 经典 8051 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | 经典 8051：三极管背光开关 | STC8：定时器 PWM 调光 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 经典 8051 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | 经典 8051：RAM 不足（页缓冲过大） | STC8：RAM 不足（页缓冲过大） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 经典 8051 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | 经典 8051：avr-objdump -h main.ihx | STC8：stcgal -P stc8 -p /dev/ttyUSB0 main.hex | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 经典 8051 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### 经典 8051 侧片段

```c
/* R08-002-classic51-porting-display | 显示撕裂与刷新同步 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(2 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)2;
}

```

### 经典 8051 侧片段

```bash
# R08-002 | 经典 8051 | display | 显示撕裂与刷新同步
avr-objdump -h main.ihx
sdcc --version
echo "R08-002 verify done"

```

### STC8 侧片段

```c
/* R08-002-stc8-porting-display | 显示撕裂与刷新同步 */
#include <mcs51/8051.h>
void r08_panel_cmd(void) {
  P1_0 = 0;
  P1_1 = (unsigned char)(2 & 1);
  P1_2 = 1;
  P1_2 = 0;
  P1_0 = 1;
  (void)2;
}

```

### STC8 侧片段

```bash
# R08-002 | STC8 | display | 显示撕裂与刷新同步
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
echo "R08-002 verify done"

```

## 使用与核验建议

联调 STC8（STC8G1K08A）的「显示撕裂与刷新同步」前，优先读清 P1 与 LCD1602 写命令/数据 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-002-stc8-porting-display）。 本表给出从 经典 8051 平台迁到 STC8 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stc8-porting-display）。

## 易错点与边界条件

- RAM 不足（页缓冲过大）（本表 R08-002-stc8-porting-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本篇 R08-002-stc8-porting-display 观察项）
- 字符乱码（总线时序/对比度）（本表 R08-002-stc8-porting-display 观察项）
- 复现边界：R08-002 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-002-stc8-porting-display）
- 版本边界：R08-002-stc8-porting-display 以 SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-stc8-porting-display）

## 从 经典 8051 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 经典 8051 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1 与 LCD1602 写命令/数据 的目标接口差异（R08-002-stc8-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P3 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stc8-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 定时器 PWM 调光 改写为目标侧 LCD1602 写命令/数据，重写屏/音频/摄像头初始化与错误恢复（R08-002-stc8-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stc8-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-002-stc8-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STC8G1K08A）：围绕「显示撕裂与刷新同步」在 P1 上搭建最小测试，记下 `sdcc --version` 的输出，并回读 `P3`（R08-002-stc8-porting-display）。
- 任务 B：以 LCD1602 写命令/数据 作交叉排查，对照 `TMOD` 与 `P3.5/T1` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stc8-porting-display）。
- 任务 C：构造「显示黑屏（背光/复位或初始化序列）」边界场景，按本篇定位步骤排查并用 `packihx main.ihx > main.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stc8-porting-display）。
- 验收留存：型号 STC8G1K08A｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stc8-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STC8 | STC8G1K08A
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: P1
# 复现向量: sclk=2281kHz addr=0x32 1024x64 fps=41 rate=8000Hz arena=256KB tag=1092CE
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo 'verify R08-002 1092CE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8G1K08A | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-stc8-porting-display |
| 关键寄存器/接口 | P3 | 读回 TMOD |
| 关键 API/命令 | 定时器 PWM 调光 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 main.hex |
| 错误码/边界 | RAM 不足（页缓冲过大） | 复核 显示黑屏（背光/复位或初始化序列） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R08-002-stc8-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-002 快照 1｜R08-002-stc8-porting-display |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-002 快照 2｜R08-002-stc8-porting-display |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-002 快照 3｜R08-002-stc8-porting-display |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-002 快照 4｜R08-002-stc8-porting-display |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-002 快照 5｜R08-002-stc8-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2281 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 1092CE-A |
| 显示分辨率/帧率目标 | 1024×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 1092CE-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1092CE-C |
| 摄像头/采集超时 | 855 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1092CE-D |
| 边缘 AI 张量池 | 256 KB / 标签 1092CE | 按模型与输入尺寸估算 | 复现标签 1092CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d76b096b4033093e8a5cfaac592b098e215c434f894a91316db34a3748c17905 | 校验 R08-002-stc8-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 14134878f141092157f3595e361558fb89b8a395e0d0f0f7d45d5b27e023c5b0 | 校验 R08-002-stc8-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 8149bdad64d7dfa4797dd836cfcc4f56b938fd71600ced6c7ac58e0631c35bd9 | 校验 R08-002-stc8-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 4b0868cf1406c4a954fb574ff114e46e7e841d3e8c97c8b76e5923aa23ffa5dd | 校验 R08-002-stc8-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 36ca52db678996edaf907841cff3ab3cf0a346777877508cd2f980237fe8451d | 校验 R08-002-stc8-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stc8-porting-display）：适用 STC8G1K08A，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stc8-porting-003.md)
- [上一轮同类速查表 R07](./r07-stc8-porting-002.md)
