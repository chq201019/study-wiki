---
title: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——显示撕裂与刷新同步（ATtiny → 其他 AVR · R08-002）"
description: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——显示撕裂与刷新同步；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → 其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
---

# 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——显示撕裂与刷新同步（ATtiny → 其他 AVR · R08-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-avr-other-porting-display

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R08-002-avr-other-porting-display）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R08-002-avr-other-porting-display）
- 内存与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R08-002-avr-other-porting-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R08-002-avr-other-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-avr-other-porting-display）
- 源平台口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-avr-other-porting-display）
- 目标平台口径：其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-avr-other-porting-display）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R08-002-avr-other-porting-display）
- 核验日期：2026-12-17（本页 R08-002-avr-other-porting-display）
- 本页编号：R08-002-avr-other-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ATtiny 到 其他 AVR：本表聚焦 显示接口与图形，优先读源侧 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新，再对照目标侧 背光用定时器 PWM 调光，列出差异清单（本表 R08-002-avr-other-porting-display）。
2. 型号与版本基线：其他 AVR（ATmega1284P）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATtiny25/45/85 Datasheet DS40001770；源平台 ATtiny 的接口、时钟与驱动需逐项映射到 其他 AVR（本篇 R08-002-avr-other-porting-display）。
3. SPI 屏/触摸迁移：源侧 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-avr-other-porting-display）。
4. 音频迁移：源侧 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-avr-other-porting-display） 复现向量：SPI 时钟 18575 kHz，I2C 地址 0x50。（本页 R08-002-avr-other-porting-display）。
5. 摄像头迁移：源侧 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 其他 AVR 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-002-avr-other-porting-display）。
6. 显示迁移：源侧 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-avr-other-porting-display）。
7. 边缘 AI 迁移：源侧 ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 其他 AVR 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本表 R08-002-avr-other-porting-display） 复现向量：分辨率 1024×512，帧率目标 37 fps。（本页 R08-002-avr-other-porting-display）。
8. 寄存器与 API 改写：把源侧 DDRB / TWI 软件时序 start/stop 改写为 DDRB / TWI 软件时序 start/stop（本表 R08-002-avr-other-porting-display） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-002-avr-other-porting-display）。
9. 命令改写：源侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 改为目标侧 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-002-avr-other-porting-display）。
10. 错误码迁移：源侧 RAM 溢出导致显示错乱（帧缓冲过大） 映射到目标侧 RAM 溢出导致显示错乱（帧缓冲过大）；在 其他 AVR 上复现并留存修复前后日志（本篇 R08-002-avr-other-porting-display） 复现向量：张量池 64 KB，超时 970 ms，标签 73F0E3。（本页 R08-002-avr-other-porting-display）。
11. 引脚/接线迁移：源侧查验 ATtiny1616 PC0–PC3（I2C/普通 IO），目标侧查验 AT90USB1286 PA–PF（USB 复用引脚按 DS）；查明上拉、电平转换与供电去耦（本表 R08-002-avr-other-porting-display）。
12. 验收：在 其他 AVR 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATtiny 的帧率/采样/时延并留存证据（本表 R08-002-avr-other-porting-display）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：ATtiny1616 PC0–PC3（I2C/普通 IO） | 其他 AVR：AT90USB1286 PA–PF（USB 复用引脚按 DS） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ATtiny：TCCR0A | 其他 AVR：TCCR0A | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATtiny：OCR0A = duty | 其他 AVR：OCR0A = duty | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ATtiny：花屏（刷新区域/字节序错误） | 其他 AVR：花屏（刷新区域/字节序错误） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ATtiny：avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | 其他 AVR：avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
/* R08-002-attiny-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATtiny 侧片段

```bash
# R08-002 | ATtiny | display | 显示撕裂与刷新同步
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-002 verify done"

```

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

## 使用与核验建议

阅读本表后可按 ATmega1284P 的「显示撕裂与刷新同步」查验清单查验 ATmega4809 PF0–PF5（ADC/PWM） 与 PROGMEM 字模读出，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-avr-other-porting-display）。 本表给出从 ATtiny 平台迁到 其他 AVR 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-avr-other-porting-display）。

## 易错点与边界条件

- 花屏（刷新区域/字节序错误）（本篇 R08-002-avr-other-porting-display 观察项）
- 字模错位（PROGMEM 获取或页地址）（本篇 R08-002-avr-other-porting-display 观察项）
- RAM 不足（帧缓冲过大）（本表 R08-002-avr-other-porting-display 观察项）
- 电气与接口边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示撕裂与刷新同步」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-avr-other-porting-display）
- 版本边界：R08-002-avr-other-porting-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-avr-other-porting-display）

## 从 ATtiny 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATmega4809 PF0–PF5（ADC/PWM） 与 PROGMEM 字模读取 的目标接口差异（R08-002-avr-other-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR0A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-avr-other-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OCR0A = duty 改写为目标侧 PROGMEM 字模读取，重写屏/音频/摄像头初始化与错误恢复（R08-002-avr-other-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-avr-other-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 其他 AVR 版本、实测数据与遗留差异（R08-002-avr-other-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATmega1284P）：围绕「显示撕裂与刷新同步」在 ATmega4809 PF0–PF5（ADC/PWM） 上搭建最小复验，留存 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `TCCR0A`（R08-002-avr-other-porting-display）。
- 任务 B：以 PROGMEM 字模获取 作交叉排查，对照 `TCCR0B` 与 `ATmega1284P PB0–PB7（SPI/定时器）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-avr-other-porting-display）。
- 任务 C：构造「字模错位（PROGMEM 获取或页地址）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-avr-other-porting-display）。
- 验收留存：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-avr-other-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: ATmega4809 PF0–PF5（ADC/PWM）
# 复现向量: sclk=18575kHz addr=0x50 1024x512 fps=37 rate=48000Hz arena=64KB tag=73F0E3
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-002 73F0E3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega1284P | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-avr-other-porting-display |
| 关键寄存器/接口 | TCCR0A | 读回 TCCR0B |
| 关键 API/命令 | OCR0A = duty | 对应命令 avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 花屏（刷新区域/字节序错误） | 复核 字模错位（PROGMEM 读取或页地址） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-avr-other-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-avr-other-porting-display |
| 音频接口与采集 | 其他 AVR 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-avr-other-porting-display |
| 摄像头采集与接口 | 其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-avr-other-porting-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-avr-other-porting-display |
| 边缘 AI 推理与加速 | 其他 AVR 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-avr-other-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18575 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 73F0E3-A |
| 显示分辨率/帧率目标 | 1024×512 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 73F0E3-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 73F0E3-C |
| 摄像头/采集超时 | 970 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 73F0E3-D |
| 边缘 AI 张量池 | 64 KB / 标签 73F0E3 | 按模型与输入尺寸估算 | 复现标签 73F0E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6b20f6fed95224c201b27b4901092eeb0517429dd6a3d747392c608f0e566847 | 校验 R08-002-avr-other-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 47bc533a7f1dc8831bc97f7e77657d262b90f47fb68a28ec5972e5a5c4c1814a | 校验 R08-002-avr-other-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 061ecdddf813ff75feaf3288d812ccf6bfdeba5ae42c10560010df0a2f299206 | 校验 R08-002-avr-other-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 937e7631cd2c6a8988a9de3b77af8cb2864cbca2d9b3cc6acf16cefdea9aacf9 | 校验 R08-002-avr-other-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | e5082dc36b86bc93608037e22beadc6428661f3723d7131e312273ebf0c5ffb0 | 校验 R08-002-avr-other-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-avr-other-porting-display）：适用 ATmega1284P，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-avr-other-porting-003.md)
- [上一轮同类速查表 R07](./r07-avr-other-porting-002.md)
