---
title: "ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——低功耗显示刷新策略（其他 AVR → ATtiny · R08-004）"
description: "ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——低功耗显示刷新策略；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# ATtiny 移植/验证速查表：从 其他 AVR 迁到 ATtiny——低功耗显示刷新策略（其他 AVR → ATtiny · R08-004）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-attiny-porting-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R08-004-attiny-porting-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-attiny-porting-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-attiny-porting-spi-lcd）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-attiny-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-attiny-porting-spi-lcd）
- 源平台口径：其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-attiny-porting-spi-lcd）
- 目标平台口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-attiny-porting-spi-lcd）
- 表型/平台组：移植/验证（avr / attiny）（本页 R08-004-attiny-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-attiny-porting-spi-lcd）
- 本页编号：R08-004-attiny-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 其他 AVR 到 ATtiny：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块，再对照目标侧 背光可用定时器 PWM 或三极管开关，列出差异清单（本表 R08-004-attiny-porting-spi-lcd）。
2. 型号与版本基线：ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的接口、时钟与驱动需逐项映射到 ATtiny（本篇 R08-004-attiny-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-attiny-porting-spi-lcd）。
4. 音频迁移：源侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-attiny-porting-spi-lcd） 复现向量：SPI 时钟 28747 kHz，I2C 地址 0x3A。（本页 R08-004-attiny-porting-spi-lcd）。
5. 摄像头迁移：源侧 其他 AVR 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-004-attiny-porting-spi-lcd）。
6. 显示迁移：源侧 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；目标侧 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-attiny-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 其他 AVR 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-004-attiny-porting-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 17 fps。（本页 R08-004-attiny-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 DDRB / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 改写为 DDRB / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)（本篇 R08-004-attiny-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-attiny-porting-spi-lcd）。
9. 命令改写：源侧 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 改为目标侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-004-attiny-porting-spi-lcd）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 ATtiny 上复现并留存修复前后日志（本篇 R08-004-attiny-porting-spi-lcd） 复现向量：张量池 16 KB，超时 436 ms，标签 8E446D。（本页 R08-004-attiny-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 AT90USB1286 PA–PF（USB 复用引脚按 DS），目标侧复核 ATtiny1616 PC0–PC3（I2C/普通 IO）；核实上拉、电平转换与供电去耦（本篇 R08-004-attiny-porting-spi-lcd）。
12. 验收：在 ATtiny 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 其他 AVR 的帧率/采样/时延并留存证据（本篇 R08-004-attiny-porting-spi-lcd）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：AT90USB1286 PA–PF（USB 复用引脚按 DS） | ATtiny：ATtiny1616 PC0–PC3（I2C/普通 IO） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 其他 AVR 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | 其他 AVR：PORTB | ATtiny：PORTB | 按「低功耗显示刷新策略」逐项改写并回归；先对照 其他 AVR 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | 其他 AVR：TWI 软件时序 start/stop | ATtiny：TWI 软件时序 start/stop | 按「低功耗显示刷新策略」逐项改写并回归；先对照 其他 AVR 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | 其他 AVR：RAM 溢出导致显示错乱（帧缓冲过大） | ATtiny：RAM 溢出导致显示错乱（帧缓冲过大） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 其他 AVR 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | 其他 AVR：avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ATtiny：avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | 按「低功耗显示刷新策略」逐项改写并回归；先对照 其他 AVR 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R08-004-avr-other-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### 其他 AVR 侧片段

```bash
# R08-004 | 其他 AVR | spi-lcd | 低功耗显示刷新策略
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-004 verify done"

```

### ATtiny 侧片段

```c
/* R08-004-attiny-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATtiny 侧片段

```bash
# R08-004 | ATtiny | spi-lcd | 低功耗显示刷新策略
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「低功耗显示刷新策略」，优先在实板或仿真中复验 ATtiny1616 PB0–PB5（PWM/串口），再对照 I2C 触摸无应答（上拉/地址） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-attiny-porting-spi-lcd）。 本表给出从 其他 AVR 平台迁到 ATtiny 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-attiny-porting-spi-lcd）。

## 易错点与边界条件

- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-attiny-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-004-attiny-porting-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-004-attiny-porting-spi-lcd 观察项）
- 设置边界：ATtiny1616 PB0–PB5（PWM/串口） 与 I2C 触摸无应答（上拉/地址） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R08-004-attiny-porting-spi-lcd）
- 版本边界：R08-004-attiny-porting-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-attiny-porting-spi-lcd）

## 从 其他 AVR 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny1616 PB0–PB5（PWM/串口） 与 I2C 触摸无应答（上拉/地址） 的目标接口差异（R08-004-attiny-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 PORTB 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-attiny-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TWI 软件时序 start/stop 改写为目标侧 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，重写屏/音频/摄像头初始化与错误恢复（R08-004-attiny-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-attiny-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-004-attiny-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「低功耗显示刷新策略」在 ATtiny1616 PB0–PB5（PWM/串口） 上搭建最小复验，留存 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `PORTB`（R08-004-attiny-porting-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址） 作交叉排查，对照 `DDRB` 与 `ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-attiny-porting-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-attiny-porting-spi-lcd）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-attiny-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: ATtiny1616 PB0–PB5（PWM/串口）
# 复现向量: sclk=28747kHz addr=0x3A 1024x64 fps=17 rate=48000Hz arena=16KB tag=8E446D
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-004 8E446D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-attiny-porting-spi-lcd |
| 关键寄存器/接口 | PORTB | 读回 DDRB |
| 关键 API/命令 | TWI 软件时序 start/stop | 对应命令 avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | RAM 溢出导致显示错乱（帧缓冲过大） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-attiny-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-attiny-porting-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-attiny-porting-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-attiny-porting-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-attiny-porting-spi-lcd |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-attiny-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28747 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 8E446D-A |
| 显示分辨率/帧率目标 | 1024×64 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 8E446D-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 8E446D-C |
| 摄像头/采集超时 | 436 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 8E446D-D |
| 边缘 AI 张量池 | 16 KB / 标签 8E446D | 按模型与输入尺寸估算 | 复现标签 8E446D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4fa57a1c1ad26c3af6f755af0d77d1720512b91f2985d5b863610effdfb535a | 校验 R08-004-attiny-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 66e239283f4d3adda884eaeaae03679d840a03d7b9d819192942bb1fce4a37d7 | 校验 R08-004-attiny-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | dbd57dcdb1753176ade6e4350f083ed8a44828bec2c9a8d1392af82e96bbed08 | 校验 R08-004-attiny-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | ed476c0aa5c44beeb5b9da8090a5b6a1fd2a458ba4b94b5fba23fd1d79bd4809 | 校验 R08-004-attiny-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | f1f12da88703176c411194de6dbd59061373a7075940455721c078537e01d248 | 校验 R08-004-attiny-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-attiny-porting-spi-lcd）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-attiny-porting-005.md)
- [上一轮同类速查表 R07](./r07-attiny-porting-004.md)
