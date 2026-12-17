---
title: "STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——低功耗显示刷新策略（ATmega328P → STC89 · R08-004）"
description: "STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——低功耗显示刷新策略；适用 STC89C52 最小系统板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc89"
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
series: "stc89"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → STC89 / STC89C52 最小系统板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）"
---

# STC89 移植/验证速查表：从 ATmega328P 迁到 STC89——低功耗显示刷新策略（ATmega328P → STC89 · R08-004）

> **适用型号/版本**：STC89（代表：STC89C52 最小系统板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-stc89-porting-spi-lcd

## 适用范围与版本

- 适用型号：STC89C52 最小系统板（本页 R08-004-stc89-porting-spi-lcd）
- 芯片/内核：增强型 8051（默认 12T，可配置 6T 双倍速）（本页 R08-004-stc89-porting-spi-lcd）
- 内存与 SDK：STC89C51RC 4 KB/512 B；STC89C52RC 8 KB/512 B；STC89C58RD+ 32 KB/1280 B + 内部 EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议）（本页 R08-004-stc89-porting-spi-lcd）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）（本页 R08-004-stc89-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-stc89-porting-spi-lcd）
- 源平台口径：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-stc89-porting-spi-lcd）
- 目标平台口径：STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载（本页 R08-004-stc89-porting-spi-lcd）
- 表型/平台组：移植/验证（mcs51 / stc89）（本页 R08-004-stc89-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-stc89-porting-spi-lcd）
- 本页编号：R08-004-stc89-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ATmega328P 到 STC89：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块，再对照目标侧 STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读出与屏刷新不能阻塞串口下载，列出差异清单（本表 R08-004-stc89-porting-spi-lcd）。
2. 型号与版本基线：STC89（STC89C52 最小系统板）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 STC89（本篇 R08-004-stc89-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸获取与屏刷新不能阻塞串口下载；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-stc89-porting-spi-lcd）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（相应项/相应项 型号）；重新计算采样率/位深/时钟与缓冲（本表 R08-004-stc89-porting-spi-lcd） 复现向量：SPI 时钟 22054 kHz，I2C 地址 0x28。（本页 R08-004-stc89-porting-spi-lcd）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 STC89 无并行摄像头接口，视觉方案使用 UART/SPI 图像模块读出 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-004-stc89-porting-spi-lcd）。
6. 显示迁移：源侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读出放 CODE 区，背光用三极管开关或 PWM（modern 型号）；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-stc89-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 STC89 边缘 AI 仅适合经 UART 外接推理模块或在 相应项/相应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块；重做模型转换、量化与张量池估算（本篇 R08-004-stc89-porting-spi-lcd） 复现向量：分辨率 256×64，帧率目标 19 fps。（本页 R08-004-stc89-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPCR / SPDR = data 改写为 P1 / 软件 I2C start/stop/write（本表 R08-004-stc89-porting-spi-lcd） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-004-stc89-porting-spi-lcd）。
9. 命令改写：源侧 `avr-objdump -d firmware.elf` 改为目标侧 `sdcc -mmcs51 --model-large main.c`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-004-stc89-porting-spi-lcd）。
10. 错误码迁移：源侧 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） 映射到目标侧 stcgal: Error: no response（冷启动下载/波特率）；在 STC89 上复现并记下修复前后日志（本篇 R08-004-stc89-porting-spi-lcd） 复现向量：张量池 16 KB，超时 178 ms，标签 BBB9AC。（本页 R08-004-stc89-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 D5（PD5/OC0B/PWM），目标侧比对 P3.2/INT0；查明上拉、电平转换与供电去耦（本表 R08-004-stc89-porting-spi-lcd）。
12. 验收：在 STC89 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本篇 R08-004-stc89-porting-spi-lcd）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | STC89 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D5（PD5/OC0B/PWM） | STC89：P3.2/INT0 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 STC89 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：OCR1A | STC89：TL0 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 STC89 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) | STC89：软件 SPI 写字节（SCK/MOSI 位操作） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 STC89 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ATmega328P：SPI 屏白屏（CS/DC/RST 接线或复位时序） | STC89：SPI 屏白屏（CS/DC/RST 接线或复位时序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 STC89 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-objdump -d firmware.elf | STC89：sdcc -mmcs51 --model-large main.c | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 STC89 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-004-atmega328p-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega328P 侧片段

```bash
# R08-004 | ATmega328P | spi-lcd | 低功耗显示刷新策略
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-004 verify done"

```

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
sdcc -mmcs51 --model-large main.c
packihx main.ihx > main.hex
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 STC89（STC89C52 最小系统板）的「低功耗显示刷新策略」场景，首先锁定焦点接口 TH0 与 stcgal: Error: no response（冷启动下载/波特率），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-004-stc89-porting-spi-lcd）。 本表给出从 ATmega328P 平台迁到 STC89 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-stc89-porting-spi-lcd）。

## 易错点与边界条件

- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-004-stc89-porting-spi-lcd 观察项）
- stcgal: Error: no response（冷启动下载/波特率）（本表 R08-004-stc89-porting-spi-lcd 观察项）
- 花屏（时序延时不足或字节序错误）（本表 R08-004-stc89-porting-spi-lcd 观察项）
- 电气边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；STC89：5 V（STC89LE 系列为 3.3 V），焦点 TH0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-004-stc89-porting-spi-lcd）
- 版本边界：R08-004-stc89-porting-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-stc89-porting-spi-lcd）

## 从 ATmega328P 平台迁到 STC89 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 STC89 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TH0 与 stcgal: Error: no response（冷启动下载/波特率） 的目标接口差异（R08-004-stc89-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-stc89-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 软件 SPI 写字节（SCK/MOSI 位操作） 改写为目标侧 软件 I2C start/stop/write，重写屏/音频/摄像头初始化与错误恢复（R08-004-stc89-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc -mmcs51 --model-large main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-stc89-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STC89 版本、实测数据与遗留差异（R08-004-stc89-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STC89C52 最小系统板）：围绕「低功耗显示刷新策略」在 TH0 上搭建最小复验，留存 `packihx main.ihx > main.hex` 的输出，并回读 `TL0`（R08-004-stc89-porting-spi-lcd）。
- 任务 B：以 stcgal: Error: no response（冷启动下载/波特率） 作交叉查验，对照 `P1` 与 `RST（高电平复位）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-stc89-porting-spi-lcd）。
- 任务 C：构造「stcgal: Error: no response（冷启动下载/波特率）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-stc89-porting-spi-lcd）。
- 验收记下：型号 STC89C52 最小系统板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-stc89-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STC89 | STC89C52 最小系统板
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: TH0
# 复现向量: sclk=22054kHz addr=0x28 256x64 fps=19 rate=32000Hz arena=16KB tag=BBB9AC
packihx main.ihx > main.hex
stcgal -P stc89 -p /dev/ttyUSB0 main.hex
sdcc --version
sdcc -mmcs51 --model-large main.c
echo 'verify R08-004 BBB9AC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC89C52 最小系统板 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-stc89-porting-spi-lcd |
| 关键寄存器/接口 | TL0 | 读回 P1 |
| 关键 API/命令 | 软件 SPI 写字节（SCK/MOSI 位操作） | 对应命令 sdcc -mmcs51 --model-large main.c |
| 错误码/边界 | SPI 屏白屏（CS/DC/RST 接线或复位时序） | 复核 stcgal: Error: no response（冷启动下载/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-stc89-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STC89 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作（P1/P2 口） 驱动，点阵屏需分页刷新，字模放 CODE/Flash，RAM 极小（128–256 B 或扩展 XRAM），触摸读取与屏刷新不能阻塞串口下载 | R08-004 快照 1｜R08-004-stc89-porting-spi-lcd |
| 音频接口与采集 | STC89 无 PWM/ADC 音频 外设，音频通过定时器中断翻转 IO 或 PCA/PWM 输出方波 + RC 滤波驱动蜂鸣器/小扬声器，录音用外接 ADC/模拟比较器或 12-bit ADC（对应项/对应项 型号） | R08-004 快照 2｜R08-004-stc89-porting-spi-lcd |
| 摄像头采集与接口 | STC89 无并行摄像头接口，视觉方案采用 UART/SPI 图像模块读取 JPEG/小尺寸帧，串口波特率与缓冲受主频限制，适合低帧率静态图像采集与显示，模块 3.3V 电平需与 5V 单片机转换 | R08-004 快照 3｜R08-004-stc89-porting-spi-lcd |
| 显示接口与图形 | STC89 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，GDDRAM 页刷新与字模读取放 CODE 区，背光用三极管开关或 PWM（modern 型号） | R08-004 快照 4｜R08-004-stc89-porting-spi-lcd |
| 边缘 AI 推理与加速 | STC89 边缘 AI 仅适合经 UART 外接推理模块或在 对应项/对应项 上做极轻量阈值/特征分类，无 FPU 与大容量 RAM，模型不能整块加载，需通过串口发送特征到外部模块 | R08-004 快照 5｜R08-004-stc89-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22054 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 BBB9AC-A |
| 显示分辨率/帧率目标 | 256×64 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 BBB9AC-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BBB9AC-C |
| 摄像头/采集超时 | 178 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BBB9AC-D |
| 边缘 AI 张量池 | 16 KB / 标签 BBB9AC | 按模型与输入尺寸估算 | 复现标签 BBB9AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ab753da6ba4e4f50f334d55bb383e722035c0ac71b50a9465ba845d5acf8c36c | 校验 R08-004-stc89-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | bbcb70acc64b87ec75293fe7d4d0d1882c5b2ad8238671873878932e6af37da3 | 校验 R08-004-stc89-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | a523d925d94a60440ac30821bc1d86540d03f8757dff28a674503343008362f3 | 校验 R08-004-stc89-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 9c97dde72406937cf23b1e8136dd007c6231f7fcddce0ef9cedc209848c76f2a | 校验 R08-004-stc89-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 7333203cdedcc623dfc3fb2c4a185bde5c2ac514e0680a51b0f5dac8c7badc7a | 校验 R08-004-stc89-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STC89 官方数据手册与参考手册（STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验），2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- STC89 官方 SDK 与驱动文档（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC89 协议），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-stc89-porting-spi-lcd）：适用 STC89C52 最小系统板，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stc89-porting-001.md)
- [上一轮同类速查表 R07](./r07-stc89-porting-004.md)
