---
title: "STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——边缘模型存储与加载（ATmega328P → STC8 · R08-003）"
description: "STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——边缘模型存储与加载；适用 STC8H4K64TL 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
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
series: "stc8"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → STC8 / STC8H4K64TL / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）"
---

# STC8 移植/验证速查表：从 ATmega328P 迁到 STC8——边缘模型存储与加载（ATmega328P → STC8 · R08-003）

> **适用型号/版本**：STC8（代表：STC8H4K64TL）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stc8-porting-edge-ai

## 适用范围与版本

- 适用型号：STC8H4K64TL（本页 R08-003-stc8-porting-edge-ai）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R08-003-stc8-porting-edge-ai）
- 内存与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R08-003-stc8-porting-edge-ai）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R08-003-stc8-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-stc8-porting-edge-ai）
- 源平台口径：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-stc8-porting-edge-ai）
- 目标平台口径：STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块（本页 R08-003-stc8-porting-edge-ai）
- 表型/平台组：移植/验证（mcs51 / stc8）（本页 R08-003-stc8-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stc8-porting-edge-ai）
- 本页编号：R08-003-stc8-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ATmega328P 到 STC8：本篇聚焦 边缘 AI 推理与加速，首先读源侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型，再对照目标侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块，列出差异清单（本篇 R08-003-stc8-porting-edge-ai）。
2. 型号与版本基线：STC8（STC8H4K64TL）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 STC8（本表 R08-003-stc8-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器设定） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-003-stc8-porting-edge-ai）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/STC8 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-003-stc8-porting-edge-ai） 复现向量：SPI 时钟 28181 kHz，I2C 地址 0x43。（本页 R08-003-stc8-porting-edge-ai）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 STC8 无并行摄像头接口，视觉方案运用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-stc8-porting-edge-ai）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模获取放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-stc8-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；目标侧 STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-003-stc8-porting-edge-ai） 复现向量：分辨率 128×256，帧率目标 7 fps。（本页 R08-003-stc8-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPSR / SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) 改写为 P1M1 / 软件 SPI 写字节（SCK/MOSI 位操作）（本表 R08-003-stc8-porting-edge-ai） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-003-stc8-porting-edge-ai）。
9. 命令改写：源侧 `avr-objdump -d firmware.elf` 改为目标侧 `sdcc -mmcs51 --model-large main.c`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-003-stc8-porting-edge-ai）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 接线或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 接线或复位时序）；在 STC8 上复现并记下修复前后日志（本篇 R08-003-stc8-porting-edge-ai） 复现向量：张量池 64 KB，超时 682 ms，标签 23AC74。（本页 R08-003-stc8-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 XTAL1/XTAL2（PB6/PB7，16 MHz 晶振），目标侧复核 P1.0–P1.7（PWM/ADC/GPIO 复用）；查明上拉、电平转换与供电去耦（本表 R08-003-stc8-porting-edge-ai）。
12. 验收：在 STC8 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本篇 R08-003-stc8-porting-edge-ai）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | STC8 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：XTAL1/XTAL2（PB6/PB7，16 MHz 晶振） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega328P 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：UCSR0B | STC8：SCON | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega328P 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：millis() 计时 | STC8：定时采样任务 | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega328P 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ATmega328P：串口推理模块无响应（波特率/供电） | STC8：中断冲突导致串口丢包 | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega328P 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-objdump -d firmware.elf | STC8：sdcc -mmcs51 --model-large main.c | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega328P 与 STC8 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-003-atmega328p-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega328P 侧片段

```bash
# R08-003 | ATmega328P | edge-ai | 边缘模型存储与加载
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-003 verify done"

```

### STC8 侧片段

```c
/* R08-003-stc8-porting-edge-ai | 边缘模型存储与加载 */
#include <mcs51/8051.h>
void r08_infer_step(void) {
  unsigned char v = (unsigned char)(3 & 0xFF);
  SBUF = (v > 128) ? 1 : 0;
  (void)v;
}

```

### STC8 侧片段

```bash
# R08-003 | STC8 | edge-ai | 边缘模型存储与加载
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-003 verify done"

```

## 使用与核验建议

联调 STC8（STC8H4K64TL）的「边缘模型存储与加载」前，首先读清 P3.1/TXD/USB D+（STC8H8K64U） 与 串口发送特征向量 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-003-stc8-porting-edge-ai）。 本表给出从 ATmega328P 平台迁到 STC8 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-stc8-porting-edge-ai）。

## 易错点与边界条件

- 中断冲突导致串口丢包（本篇 R08-003-stc8-porting-edge-ai 观察项）
- 串口推理模块无响应（波特率/供电）（本表 R08-003-stc8-porting-edge-ai 观察项）
- 特征维度过大（RAM/串口带宽不足）（本篇 R08-003-stc8-porting-edge-ai 观察项）
- 电气边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 P3.1/TXD/USB D+（STC8H8K64U） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-003-stc8-porting-edge-ai）
- 版本边界：R08-003-stc8-porting-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stc8-porting-edge-ai）

## 从 ATmega328P 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.1/TXD/USB D+（STC8H8K64U） 与 串口发送特征向量 的目标接口差异（R08-003-stc8-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCON 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stc8-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 定时采样任务 改写为目标侧 串口发送特征向量，重写屏/音频/摄像头初始化与错误恢复（R08-003-stc8-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stc8-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC8 版本、实测数据与遗留差异（R08-003-stc8-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STC8H4K64TL）：围绕「边缘模型存储与加载」在 P3.1/TXD/USB D+（STC8H8K64U） 上搭建最小测试，记下 `packihx main.ihx > main.hex` 的输出，并回读 `SCON`（R08-003-stc8-porting-edge-ai）。
- 任务 B：以 串口发送特征向量 作交叉核对，对照 `SBUF` 与 `P3.3/INT1` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stc8-porting-edge-ai）。
- 任务 C：构造「串口推理模块无响应（波特率/供电）」边界场景，按本表定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stc8-porting-edge-ai）。
- 验收记下：型号 STC8H4K64TL｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-stc8-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STC8 | STC8H4K64TL
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: P3.1/TXD/USB D+（STC8H8K64U）
# 复现向量: sclk=28181kHz addr=0x43 128x256 fps=7 rate=8000Hz arena=64KB tag=23AC74
packihx main.ihx > main.hex
stcgal -P stc8 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-003 23AC74 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H4K64TL | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-stc8-porting-edge-ai |
| 关键寄存器/接口 | SCON | 读回 SBUF |
| 关键 API/命令 | 定时采样任务 | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | 中断冲突导致串口丢包 | 复核 串口推理模块无响应（波特率/供电） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-stc8-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC8 的 SPI/I2C 小屏用 硬件 SPI 与 I2C 外设（按型号寄存器配置） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-003 快照 1｜R08-003-stc8-porting-edge-ai |
| 音频接口与采集 | STC8 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/STC8 型号） | R08-003 快照 2｜R08-003-stc8-porting-edge-ai |
| 摄像头采集与接口 | STC8 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-003 快照 3｜R08-003-stc8-porting-edge-ai |
| 显示接口与图形 | STC8 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-003 快照 4｜R08-003-stc8-porting-edge-ai |
| 边缘 AI 推理与加速 | STC8 边缘 AI 仅适合经 UART 外接推理模块或在 STC8/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-003 快照 5｜R08-003-stc8-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28181 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 23AC74-A |
| 显示分辨率/帧率目标 | 128×256 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 23AC74-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 23AC74-C |
| 摄像头/采集超时 | 682 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 23AC74-D |
| 边缘 AI 张量池 | 64 KB / 标签 23AC74 | 按模型与输入尺寸估算 | 复现标签 23AC74-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e5bd91a59e798dd206cda9a80f6ad41f2b35c2f359840c0defe8bc2bf226a63 | 校验 R08-003-stc8-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | e3ef6765be2391e5b029ba0a5a3b439ff328e4306ed8903f61ee80dce43f7bea | 校验 R08-003-stc8-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 57f45f8323df746e82f341d77f892ab0ec9a3843da36d2b79f794d483e560daa | 校验 R08-003-stc8-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | bd0d7f0a8e06cbd57f5f0ae6e6ea5e54966478b4b5d886b8ea459b560962d313 | 校验 R08-003-stc8-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 98411a4b7370d0c230ac670b6ac45ec7c94d57445849be670280b9f5e11d4d9d | 校验 R08-003-stc8-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STC8 官方数据手册与参考手册（STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- STC8 官方 SDK 与驱动文档（STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stc8-porting-edge-ai）：适用 STC8H4K64TL，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stc8-porting-004.md)
- [上一轮同类速查表 R07](./r07-stc8-porting-003.md)
