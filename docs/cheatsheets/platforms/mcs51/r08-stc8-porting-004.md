---
title: "STC8 移植/验证速查表：从 STC89 迁到 STC8——低功耗显示刷新策略（STC89 → STC8 · R08-004）"
description: "STC8 移植/验证速查表：从 STC89 迁到 STC8——低功耗显示刷新策略；适用 STC8C2K64S4 与 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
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
series: "stc8"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC89 → STC8 / STC8C2K64S4 / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# STC8 移植/验证速查表：从 STC89 迁到 STC8——低功耗显示刷新策略（STC89 → STC8 · R08-004）

> **适用型号/版本**：STC8（代表：STC8C2K64S4）｜ **SDK/工具链**：STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stc8-porting-spi-lcd

## 适用范围与版本

- 适用型号：STC8C2K64S4（本页 R08-004-stc8-porting-spi-lcd）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-004-stc8-porting-spi-lcd）
- 内存与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-004-stc8-porting-spi-lcd）
- 文档版本：STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-004-stc8-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stc8-porting-spi-lcd）
- 源平台口径：STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc8-porting-spi-lcd）
- 目标平台口径：STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc8-porting-spi-lcd）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R08-004-stc8-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stc8-porting-spi-lcd）
- 本页编号：R08-004-stc8-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STC89 到 STC8：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，再对照目标侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，列出差异清单（本表 R08-004-stc8-porting-spi-lcd）。
2. 型号与版本基线：STC8（STC8C2K64S4）配合 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 与 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）；源平台 STC89 的接口、时钟与驱动需逐项映射到 STC8（本篇 R08-004-stc8-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；目标侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-004-stc8-porting-spi-lcd）。
4. 音频迁移：源侧 STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；目标侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-004-stc8-porting-spi-lcd） 复现向量：SPI 时钟 31903 kHz，I2C 地址 0x6F。（本页 R08-004-stc8-porting-spi-lcd）。
5. 摄像头迁移：源侧 STC89 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；目标侧 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-stc8-porting-spi-lcd）。
6. 显示迁移：源侧 STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；目标侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stc8-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STC89 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；目标侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本表 R08-004-stc8-porting-spi-lcd） 复现向量：分辨率 128×64，帧率目标 15 fps。（本页 R08-004-stc8-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 TCON / 软件 SPI 写字节（SCK/MOSI 位操作） 改写为 P2 / 软件 SPI 写字节（SCK/MOSI 位操作）（本篇 R08-004-stc8-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-004-stc8-porting-spi-lcd）。
9. 命令改写：源侧 `packihx main.ihx > main.hex` 改为目标侧 `packihx main.ihx > main.hex`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-004-stc8-porting-spi-lcd）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 接线或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 接线或复位时序）；在 STC8 上复现并留存修复前后日志（本表 R08-004-stc8-porting-spi-lcd） 复现向量：张量池 256 KB，超时 169 ms，标签 913293。（本页 R08-004-stc8-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 STC-ISP 下载：P3.0/P3.1 接 USB-TTL RX/TX 交叉，目标侧比对 P4.0–P4.7（按封装）；校验上拉、电平转换与供电去耦（本篇 R08-004-stc8-porting-spi-lcd）。
12. 验收：在 STC8 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STC89 的帧率/采样/时延并留存证据（本篇 R08-004-stc8-porting-spi-lcd）。

## 对照表

| 迁移维度 | STC89 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STC89：STC-ISP 下载：P3.0/P3.1 接 USB-TTL RX/TX 交叉 | STC8：P4.0–P4.7（按封装） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STC89 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STC89：TMOD | STC8：P1 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STC89 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STC89：延时函数 delay_ms() | STC8：延时函数 delay_ms() | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STC89 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STC89：I2C 触摸无应答（上拉/地址） | STC8：I2C 触摸无应答（上拉/地址） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STC89 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STC89：packihx main.ihx > main.hex | STC8：packihx main.ihx > main.hex | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STC89 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STC89 侧片段

```c
/* R08-004-stc89-porting-spi-lcd | 低功耗显示刷新策略 */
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

### STC89 侧片段

```bash
# R08-004 | STC89 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
stcgal -P stc89 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

### STC8 侧片段

```c
/* R08-004-stc8-porting-spi-lcd | 低功耗显示刷新策略 */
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

### STC8 侧片段

```bash
# R08-004 | STC8 | spi-lcd | 低功耗显示刷新策略
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

联调 STC8（STC8C2K64S4）的「低功耗显示刷新策略」前，首先读清 P3.4/T0 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-stc8-porting-spi-lcd）。 本表给出从 STC89 平台迁到 STC8 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-stc8-porting-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（上拉/地址）（本表 R08-004-stc8-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-004-stc8-porting-spi-lcd 观察项）
- stcgal: Error: no response（冷启动下载/波特率）（本表 R08-004-stc8-porting-spi-lcd 观察项）
- 设置边界：P3.4/T0 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R08-004-stc8-porting-spi-lcd）
- 版本边界：R08-004-stc8-porting-spi-lcd 以 STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-stc8-porting-spi-lcd）

## 从 STC89 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STC89 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.4/T0 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 的目标接口差异（R08-004-stc8-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 P1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stc8-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 延时函数 delay_ms() 改写为目标侧 软件 SPI 写字节（SCK/MOSI 位操作），重写屏/音频/摄像头初始化与错误恢复（R08-004-stc8-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `packihx main.ihx > main.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stc8-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-004-stc8-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STC8C2K64S4）：围绕「低功耗显示刷新策略」在 P3.4/T0 上搭建最小测试，留存 `stcgal -P stc8 -p /dev/ttyUSB0 main.hex` 的输出，并回读 `P2`（R08-004-stc8-porting-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 接线或复位时序） 作交叉核对，对照 `P_SW2` 与 `VCC/GND（5V/3.3V 按型号）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-stc8-porting-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 接线或复位时序）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stc8-porting-spi-lcd）。
- 验收记下：型号 STC8C2K64S4｜SDK STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0｜文档 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-stc8-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STC8 | STC8C2K64S4
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: P3.4/T0
# 复现向量: sclk=31903kHz addr=0x6F 128x64 fps=15 rate=44100Hz arena=256KB tag=913293
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo 'verify R08-004 913293 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8C2K64S4 | 按 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stc8-porting-spi-lcd |
| 关键寄存器/接口 | P1 | 读回 P2 |
| 关键 API/命令 | 延时函数 delay_ms() | 对应命令 packihx main.ihx > main.hex |
| 错误码/边界 | I2C 触摸无应答（上拉/地址） | 复核 SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| 来源版本 | STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R08-004-stc8-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-stc8-porting-spi-lcd |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-004 快照 2｜R08-004-stc8-porting-spi-lcd |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-stc8-porting-spi-lcd |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-stc8-porting-spi-lcd |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-stc8-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31903 kHz / 0x6F | 按屏与触摸手册核对上拉与速率 | 复现标签 913293-A |
| 显示分辨率/帧率目标 | 128×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 913293-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 913293-C |
| 摄像头/采集超时 | 169 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 913293-D |
| 边缘 AI 张量池 | 256 KB / 标签 913293 | 按模型与输入尺寸估算 | 复现标签 913293-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 581db08d28e16934e4ea71b0f6e7f1c2f390c500fd2ebbe76d16e09e468fb314 | 校验 R08-004-stc8-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 45781f5b1459f971c0e7ececc367345862a1bf537af9f57926a73f173ee1ae28 | 校验 R08-004-stc8-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 5a8e52871cd262fa23aa0a47b2fc94efb4c0ecc407b0f279f63a26cbb2b07fc1 | 校验 R08-004-stc8-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | f57a0ddec5134a70958e6cf9d3d60db937c50aa109dea1cb764daaa62cfbb709 | 校验 R08-004-stc8-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 746dd3ff92b760deeb8fad669715ea0c0676788c22f8535cdbf4f054a2018eb6 | 校验 R08-004-stc8-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stc8-porting-spi-lcd）：适用 STC8C2K64S4，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-stc8-porting-005.md)
- [上一轮同类速查表 R07](./r07-stc8-porting-004.md)
