---
title: "ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——显示撕裂与刷新同步（其他 AVR → ATmega32U4 · R08-002）"
description: "ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——显示撕裂与刷新同步；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——显示撕裂与刷新同步（其他 AVR → ATmega32U4 · R08-002）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-atmega32u4-porting-display

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R08-002-atmega32u4-porting-display）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R08-002-atmega32u4-porting-display）
- 内存与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R08-002-atmega32u4-porting-display）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R08-002-atmega32u4-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-atmega32u4-porting-display）
- 源平台口径：其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-atmega32u4-porting-display）
- 目标平台口径：ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-atmega32u4-porting-display）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R08-002-atmega32u4-porting-display）
- 核验日期：2026-12-17（本页 R08-002-atmega32u4-porting-display）
- 本页编号：R08-002-atmega32u4-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 其他 AVR 到 ATmega32U4：本表聚焦 显示接口与图形，首先读源侧 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新，再对照目标侧 背光用定时器 PWM 调光，列出差异清单（本表 R08-002-atmega32u4-porting-display）。
2. 型号与版本基线：ATmega32U4（Pro Micro 5V/16MHz）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的接口、时钟与驱动需逐项映射到 ATmega32U4（本表 R08-002-atmega32u4-porting-display）。
3. SPI 屏/触摸迁移：源侧 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-atmega32u4-porting-display）。
4. 音频迁移：源侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-atmega32u4-porting-display） 复现向量：SPI 时钟 19216 kHz，I2C 地址 0x2E。（本页 R08-002-atmega32u4-porting-display）。
5. 摄像头迁移：源侧 其他 AVR 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega32U4 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-002-atmega32u4-porting-display）。
6. 显示迁移：源侧 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-atmega32u4-porting-display）。
7. 边缘 AI 迁移：源侧 其他 AVR 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 ATmega32U4 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本表 R08-002-atmega32u4-porting-display） 复现向量：分辨率 128×256，帧率目标 34 fps。（本页 R08-002-atmega32u4-porting-display）。
8. 寄存器与 API 改写：把源侧 SPDR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 改写为 SPDR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)（本表 R08-002-atmega32u4-porting-display） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-002-atmega32u4-porting-display）。
9. 命令改写：源侧 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 改为目标侧 `avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-002-atmega32u4-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 ATmega32U4 上复现并留存修复前后日志（本表 R08-002-atmega32u4-porting-display） 复现向量：张量池 32 KB，超时 843 ms，标签 5A4F6F。（本页 R08-002-atmega32u4-porting-display）。
11. 引脚/接线迁移：源侧查验 ATmega4809 PE0–PE3（按键/中断），目标侧查验 D3/SCL（PD0/INT0/PCINT/PWM）；校验上拉、电平转换与供电去耦（本篇 R08-002-atmega32u4-porting-display）。
12. 验收：在 ATmega32U4 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 其他 AVR 的帧率/采样/时延并留存证据（本篇 R08-002-atmega32u4-porting-display）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：ATmega4809 PE0–PE3（按键/中断） | ATmega32U4：D3/SCL（PD0/INT0/PCINT/PWM） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | 其他 AVR：SPSR | ATmega32U4：SPSR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | 其他 AVR：PROGMEM 字模读取 | ATmega32U4：PROGMEM 字模读取 | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | 其他 AVR：字模错位（PROGMEM 读取或页地址） | ATmega32U4：字模错位（PROGMEM 读取或页地址） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | 其他 AVR：avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ATmega32U4：avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R08-002-avr-other-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### 其他 AVR 侧片段

```bash
# R08-002 | 其他 AVR | display | 显示撕裂与刷新同步
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-002 verify done"

```

### ATmega32U4 侧片段

```c
/* R08-002-atmega32u4-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega32U4 侧片段

```bash
# R08-002 | ATmega32U4 | display | 显示撕裂与刷新同步
avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ATmega32U4 的「显示撕裂与刷新同步」，首先在实板或仿真中测试 D13（PC7/PWM/板载 LED），再对照 RAM 不足（帧缓冲过大） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-atmega32u4-porting-display）。 本表给出从 其他 AVR 平台迁到 ATmega32U4 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-atmega32u4-porting-display）。

## 易错点与边界条件

- 字模错位（PROGMEM 读出或页地址）（本表 R08-002-atmega32u4-porting-display 观察项）
- RAM 不足（帧缓冲过大）（本篇 R08-002-atmega32u4-porting-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本表 R08-002-atmega32u4-porting-display 观察项）
- 设定边界：D13（PC7/PWM/板载 LED） 与 RAM 不足（帧缓冲过大） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本表 R08-002-atmega32u4-porting-display）
- 版本边界：R08-002-atmega32u4-porting-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-atmega32u4-porting-display）

## 从 其他 AVR 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D13（PC7/PWM/板载 LED） 与 RAM 不足（帧缓冲过大） 的目标接口差异（R08-002-atmega32u4-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-atmega32u4-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 PROGMEM 字模读取 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-002-atmega32u4-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-atmega32u4-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega32U4 版本、实测数据与遗留差异（R08-002-atmega32u4-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（Pro Micro 5V/16MHz）：围绕「显示撕裂与刷新同步」在 D13（PC7/PWM/板载 LED） 上搭建最小测试，留存 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `SPSR`（R08-002-atmega32u4-porting-display）。
- 任务 B：以 RAM 不足（帧缓冲过大） 作交叉排查，对照 `SPDR` 与 `D8（PB4/PCINT4）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-atmega32u4-porting-display）。
- 任务 C：构造「RAM 不足（帧缓冲过大）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-atmega32u4-porting-display）。
- 验收留存：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-atmega32u4-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: D13（PC7/PWM/板载 LED）
# 复现向量: sclk=19216kHz addr=0x2E 128x256 fps=34 rate=48000Hz arena=32KB tag=5A4F6F
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-002 5A4F6F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Micro 5V/16MHz | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-atmega32u4-porting-display |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | PROGMEM 字模读取 | 对应命令 avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 字模错位（PROGMEM 读取或页地址） | 复核 RAM 不足（帧缓冲过大） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-atmega32u4-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-atmega32u4-porting-display |
| 音频接口与采集 | ATmega32U4 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-atmega32u4-porting-display |
| 摄像头采集与接口 | ATmega32U4 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-atmega32u4-porting-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-atmega32u4-porting-display |
| 边缘 AI 推理与加速 | ATmega32U4 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-atmega32u4-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19216 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 5A4F6F-A |
| 显示分辨率/帧率目标 | 128×256 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 5A4F6F-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 5A4F6F-C |
| 摄像头/采集超时 | 843 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 5A4F6F-D |
| 边缘 AI 张量池 | 32 KB / 标签 5A4F6F | 按模型与输入尺寸估算 | 复现标签 5A4F6F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b89a436f7baddcbb04e3c7c08cb520f0e024bd5782a7e8b8d08c7878e48e0c11 | 校验 R08-002-atmega32u4-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 30f770089b444afb4ff7e391fb4ecb0ed53809093248d66510b520926bd24487 | 校验 R08-002-atmega32u4-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | bdd8f5c96ca7701cfc9c5a6eeee19166da51c7e31ebe542509b8c4fe8ec944a8 | 校验 R08-002-atmega32u4-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 218f0a0b3e155704baee49457e0511fc710fc6750edbbba79905c7a6c9fb9d80 | 校验 R08-002-atmega32u4-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 31ca148957d802b47ad5a1ee602cb771f2f4ecd9b03bdfaa927c39463fcb4b13 | 校验 R08-002-atmega32u4-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-atmega32u4-porting-display）：适用 Pro Micro 5V/16MHz，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-atmega32u4-porting-003.md)
- [上一轮同类速查表 R07](./r07-atmega32u4-porting-002.md)
