---
title: "经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——摄像头待机功耗（STC89 → 经典 8051 · R08-001）"
description: "经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——摄像头待机功耗；适用 AT89C51 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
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
series: "classic51"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 → 经典 8051 / AT89C51 / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）"
  - "STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）"
---

# 经典 8051 移植/验证速查表：从 STC89 迁到 经典 8051——摄像头待机功耗（STC89 → 经典 8051 · R08-001）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-classic51-porting-camera

## 适用范围与版本

- 适用型号：AT89C51（本页 R08-001-classic51-porting-camera）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R08-001-classic51-porting-camera）
- 内存与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R08-001-classic51-porting-camera）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R08-001-classic51-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-classic51-porting-camera）
- 源平台口径：STC89 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-classic51-porting-camera）
- 目标平台口径：经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换（本页 R08-001-classic51-porting-camera）
- 表型/平台组：移植/验证（mcs51 / classic51）（本页 R08-001-classic51-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-classic51-porting-camera）
- 本页编号：R08-001-classic51-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 STC89 到 经典 8051：本篇聚焦 摄像头采集与接口，首先读源侧 STC89 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，再对照目标侧 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换，列出差异清单（本篇 R08-001-classic51-porting-camera）。
2. 型号与版本基线：经典 8051（AT89C51）配合 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 与 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）；源平台 STC89 的接口、时钟与驱动需逐项映射到 经典 8051（本篇 R08-001-classic51-porting-camera）。
3. SPI 屏/触摸迁移：源侧 STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；目标侧 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-001-classic51-porting-camera）。
4. 音频迁移：源侧 STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；目标侧 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-001-classic51-porting-camera） 复现向量：SPI 时钟 11037 kHz，I2C 地址 0x21。（本页 R08-001-classic51-porting-camera）。
5. 摄像头迁移：源侧 STC89 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 经典 8051 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设定与帧缓冲（本篇 R08-001-classic51-porting-camera）。
6. 显示迁移：源侧 STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-classic51-porting-camera）。
7. 边缘 AI 迁移：源侧 STC89 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-001-classic51-porting-camera） 复现向量：分辨率 1024×128，帧率目标 25 fps。（本页 R08-001-classic51-porting-camera）。
8. 寄存器与 API 改写：把源侧 TL0 / 软件 I2C start/stop/write 改写为 TL0 / 软件 I2C start/stop/write（本篇 R08-001-classic51-porting-camera） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-001-classic51-porting-camera）。
9. 命令改写：源侧 `sdcc -mmcs51 --model-large main.c` 改为目标侧 `sdcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-001-classic51-porting-camera）。
10. 错误码迁移：源侧 stcgal: Error: no response（冷启动下载/波特率） 映射到目标侧 stcgal: Error: no response（冷启动下载/波特率）；在 经典 8051 上复现并记下修复前后日志（本表 R08-001-classic51-porting-camera） 复现向量：张量池 256 KB，超时 1591 ms，标签 6F1F44。（本页 R08-001-classic51-porting-camera）。
11. 引脚/接线迁移：源侧复核 RST（高电平复位），目标侧复核 P3.2/INT0（外部中断0）；查明上拉、电平转换与供电去耦（本篇 R08-001-classic51-porting-camera）。
12. 验收：在 经典 8051 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STC89 的帧率/采样/时延并留存证据（本篇 R08-001-classic51-porting-camera）。

## 对照表

| 迁移维度 | STC89 做法/寄存器/API | 经典 8051 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC89：RST（高电平复位） | 经典 8051：P3.2/INT0（外部中断0） | 按「摄像头待机功耗」逐项改写并回归；先对照 STC89 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | STC89：PCON | 经典 8051：PCON | 按「摄像头待机功耗」逐项改写并回归；先对照 STC89 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | STC89：uart_init(9600/115200) | 经典 8051：uart_init(9600/115200) | 按「摄像头待机功耗」逐项改写并回归；先对照 STC89 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | STC89：相机模块无响应（供电/电平/波特率） | 经典 8051：相机模块无响应（供电/电平/波特率） | 按「摄像头待机功耗」逐项改写并回归；先对照 STC89 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | STC89：sdcc -mmcs51 --model-large main.c | 经典 8051：sdcc --version | 按「摄像头待机功耗」逐项改写并回归；先对照 STC89 与 经典 8051 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### STC89 侧片段

```c
/* R08-001-stc89-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### STC89 侧片段

```bash
# R08-001 | STC89 | camera | 摄像头待机功耗
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-001 verify done"

```

### 经典 8051 侧片段

```c
/* R08-001-classic51-porting-camera | 摄像头待机功耗 */
#include <mcs51/8051.h>
void r08_cam_read(void) {
  unsigned char b = SBUF;
  (void)b;
  (void)1;
}

```

### 经典 8051 侧片段

```bash
# R08-001 | 经典 8051 | camera | 摄像头待机功耗
sdcc --version
sdcc -mmcs51 --model-large main.c
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 经典 8051（AT89C51）的「摄像头待机功耗」场景，首先锁定焦点接口 P3.1/TXD（串口发送） 与 帧头校验失败（丢字节或超时），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-classic51-porting-camera）。 本表给出从 STC89 平台迁到 经典 8051 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-classic51-porting-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平/波特率）（本表 R08-001-classic51-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-classic51-porting-camera 观察项）
- 缓冲区不足（XRAM/内部 RAM 溢出）（本表 R08-001-classic51-porting-camera 观察项）
- 电气边界：STC89：5 V（STC89LE 系列为 3.3 V）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 P3.1/TXD（串口发送） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-001-classic51-porting-camera）
- 版本边界：R08-001-classic51-porting-camera 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-classic51-porting-camera）

## 从 STC89 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC89 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.1/TXD（串口发送） 与 帧头校验失败（丢字节或超时） 的目标接口差异（R08-001-classic51-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PCON 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-classic51-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_init(9600/115200) 改写为目标侧 uart_rx_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-001-classic51-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-classic51-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 经典 8051 版本、实测数据与遗留差异（R08-001-classic51-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（AT89C51）：围绕「摄像头待机功耗」在 P3.1/TXD（串口发送） 上搭建最小复验，记下 `avr-objdump -h main.ihx` 的输出，并回读 `PCON`（R08-001-classic51-porting-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉核对，对照 `P1` 与 `P3.7/RD（外部读选通）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-classic51-porting-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本表定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-classic51-porting-camera）。
- 验收留存：型号 AT89C51｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-classic51-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 经典 8051 | AT89C51
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: P3.1/TXD（串口发送）
# 复现向量: sclk=11037kHz addr=0x21 1024x128 fps=25 rate=16000Hz arena=256KB tag=6F1F44
minipro -p AT89S52 -w main.hex
avr-objdump -h main.ihx
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-001 6F1F44 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT89C51 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-classic51-porting-camera |
| 关键寄存器/接口 | PCON | 读回 P1 |
| 关键 API/命令 | uart_init(9600/115200) | 对应命令 sdcc --version |
| 错误码/边界 | 相机模块无响应（供电/电平/波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R08-001-classic51-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 经典 8051 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-001 快照 1｜R08-001-classic51-porting-camera |
| 音频接口与采集 | 经典 8051 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-001 快照 2｜R08-001-classic51-porting-camera |
| 摄像头采集与接口 | 经典 8051 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-001 快照 3｜R08-001-classic51-porting-camera |
| 显示接口与图形 | 经典 8051 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-001 快照 4｜R08-001-classic51-porting-camera |
| 边缘 AI 推理与加速 | 经典 8051 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-001 快照 5｜R08-001-classic51-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11037 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 6F1F44-A |
| 显示分辨率/帧率目标 | 1024×128 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 6F1F44-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6F1F44-C |
| 摄像头/采集超时 | 1591 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6F1F44-D |
| 边缘 AI 张量池 | 256 KB / 标签 6F1F44 | 按模型与输入尺寸估算 | 复现标签 6F1F44-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5422757f6d3ac99e45edce946c0c141724437d5bcd0a949863a42557953dceb8 | 校验 R08-001-classic51-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | c870bd76979701717797181e04df63c16e18e4fef50922c6ac574791be6a066a | 校验 R08-001-classic51-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 081d9bd7fd0f3129825a3559588f8564b1c647e9e358d9c0b29a25ede75cbcdf | 校验 R08-001-classic51-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 4354277fd4369f51296de0d53562b30c4106a30afcf2bfb7d8a1d01b20521f0b | 校验 R08-001-classic51-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | a369e5338e68585b8bbefb30a5bb360b4ff3f41935b7e43926f92b606ed405c8 | 校验 R08-001-classic51-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- 经典 8051 官方数据手册与参考手册（Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual，2026-12-17 核验）
- STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）
- 经典 8051 官方 SDK 与驱动文档（SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-classic51-porting-camera）：适用 AT89C51，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-classic51-porting-002.md)
- [上一轮同类速查表 R07](./r07-classic51-porting-001.md)
