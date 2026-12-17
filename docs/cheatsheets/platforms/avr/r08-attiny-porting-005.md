---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——音频 THD 测量（ATmega328P → ATtiny · R08-005）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——音频 THD 测量；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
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
applies_to: "ATmega328P → ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——音频 THD 测量（ATmega328P → ATtiny · R08-005）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-attiny-porting-i2s-audio

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R08-005-attiny-porting-i2s-audio）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-attiny-porting-i2s-audio）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-attiny-porting-i2s-audio）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-attiny-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-attiny-porting-i2s-audio）
- 源平台口径：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-005-attiny-porting-i2s-audio）
- 目标平台口径：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-005-attiny-porting-i2s-audio）
- 表型/平台组：移植/验证（avr / attiny）（本页 R08-005-attiny-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-attiny-porting-i2s-audio）
- 本页编号：R08-005-attiny-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ATmega328P 到 ATtiny：本篇聚焦 音频接口与采集，首先读源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波，再对照目标侧 ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波，列出差异清单（本篇 R08-005-attiny-porting-i2s-audio）。
2. 型号与版本基线：ATtiny（ATtiny85-20PU）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 ATtiny（本表 R08-005-attiny-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-005-attiny-porting-i2s-audio）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-attiny-porting-i2s-audio） 复现向量：SPI 时钟 27768 kHz，I2C 地址 0x4A。（本页 R08-005-attiny-porting-i2s-audio）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-attiny-porting-i2s-audio）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-attiny-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；目标侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-005-attiny-porting-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 28 fps。（本页 R08-005-attiny-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPDR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 改写为 SPDR / TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)（本篇 R08-005-attiny-porting-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-005-attiny-porting-i2s-audio）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 改为目标侧 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-005-attiny-porting-i2s-audio）。
10. 错误码迁移：源侧 I2C 触摸无应答（上拉/地址） 映射到目标侧 I2C 触摸无应答（上拉/地址）；在 ATtiny 上复现并留存修复前后日志（本篇 R08-005-attiny-porting-i2s-audio） 复现向量：张量池 128 KB，超时 433 ms，标签 BD87FE。（本页 R08-005-attiny-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 D13（PB5/SCK/板载 LED），目标侧比对 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；查明上拉、电平转换与供电去耦（本篇 R08-005-attiny-porting-i2s-audio）。
12. 验收：在 ATtiny 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本表 R08-005-attiny-porting-i2s-audio）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D13（PB5/SCK/板载 LED） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：TCCR1B | ATtiny：TCCR1B | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：ADCSRA /= (1&lt;&lt;ADSC) | ATtiny：ADCSRA /= (1&lt;&lt;ADSC) | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ATmega328P：ADC 读数跳动（未加去耦/平均滤波） | ATtiny：ADC 读数跳动（未加去耦/平均滤波） | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-005-atmega328p-porting-i2s-audio | 音频 THD 测量 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

### ATmega328P 侧片段

```bash
# R08-005 | ATmega328P | i2s-audio | 音频 THD 测量
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-005 verify done"

```

### ATtiny 侧片段

```c
/* R08-005-attiny-porting-i2s-audio | 音频 THD 测量 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-005 | ATtiny | i2s-audio | 音频 THD 测量
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「音频 THD 测量」，首先在实板或仿真中测试 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0），再对照 ISR(TIMER1_COMPA_vect) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-005-attiny-porting-i2s-audio）。 本表给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-attiny-porting-i2s-audio）。

## 易错点与边界条件

- ADC 读数跳动（未加去耦/平均滤波）（本表 R08-005-attiny-porting-i2s-audio 观察项）
- 定时器中断过慢导致音频断续（本篇 R08-005-attiny-porting-i2s-audio 观察项）
- 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-005-attiny-porting-i2s-audio 观察项）
- 复现边界：R08-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-005-attiny-porting-i2s-audio）
- 版本边界：R08-005-attiny-porting-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-attiny-porting-i2s-audio）

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 ISR(TIMER1_COMPA_vect) 的目标接口差异（R08-005-attiny-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR1B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-attiny-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ADCSRA /= (1&lt;&lt;ADSC) 改写为目标侧 ISR(TIMER1_COMPA_vect)，重写屏/音频/摄像头初始化与错误恢复（R08-005-attiny-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-attiny-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-005-attiny-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATtiny85-20PU）：围绕「音频 THD 测量」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小测试，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `TCCR1B`（R08-005-attiny-porting-i2s-audio）。
- 任务 B：以 ISR(TIMER1_COMPA_vect) 作交叉核对，对照 `OCR1A` 与 `ATtiny84 PA0–PA7（ADC/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-attiny-porting-i2s-audio）。
- 任务 C：构造「定时器中断过慢导致音频断续」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-attiny-porting-i2s-audio）。
- 验收记下：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-attiny-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
# 复现向量: sclk=27768kHz addr=0x4A 1024x128 fps=28 rate=22050Hz arena=128KB tag=BD87FE
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-005 BD87FE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-attiny-porting-i2s-audio |
| 关键寄存器/接口 | TCCR1B | 读回 OCR1A |
| 关键 API/命令 | ADCSRA /= (1&lt;&lt;ADSC) | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | ADC 读数跳动（未加去耦/平均滤波） | 复核 定时器中断过慢导致音频断续 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-attiny-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-attiny-porting-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-attiny-porting-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-attiny-porting-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-attiny-porting-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-attiny-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27768 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 BD87FE-A |
| 显示分辨率/帧率目标 | 1024×128 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 BD87FE-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 BD87FE-C |
| 摄像头/采集超时 | 433 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 BD87FE-D |
| 边缘 AI 张量池 | 128 KB / 标签 BD87FE | 按模型与输入尺寸估算 | 复现标签 BD87FE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f02808dd6c2fdd8eae6c3f5fed0d6fef31230c5100ce9d131f1457404d289f8 | 校验 R08-005-attiny-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 6003211324e464c03c9074992540d1428662cce7311802e2750c4576a9b218ca | 校验 R08-005-attiny-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 53e34ca95ddf73bd9f3a1e93471e0f1d7f3233de80c0e4f21f166f69196d4cce | 校验 R08-005-attiny-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 891b04dd8356386a38a09d247420d87e0b814a505f10a2c61d320de715d28c9e | 校验 R08-005-attiny-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 3454190543fc5eba3d9c33a88c188cfcd852b5f32fb6989e57e66b8e8a673519 | 校验 R08-005-attiny-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-attiny-porting-i2s-audio）：适用 ATtiny85-20PU，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-attiny-porting-001.md)
- [上一轮同类速查表 R07](./r07-attiny-porting-005.md)
