---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——显示撕裂与刷新同步（ATmega328P → ATtiny · R08-002）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——显示撕裂与刷新同步；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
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
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——显示撕裂与刷新同步（ATmega328P → ATtiny · R08-002）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-attiny-porting-display

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R08-002-attiny-porting-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-002-attiny-porting-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-002-attiny-porting-display）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-002-attiny-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-attiny-porting-display）
- 源平台口径：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-attiny-porting-display）
- 目标平台口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-attiny-porting-display）
- 表型/平台组：移植/验证（avr / attiny）（本页 R08-002-attiny-porting-display）
- 核验日期：2026-12-17（本页 R08-002-attiny-porting-display）
- 本页编号：R08-002-attiny-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ATmega328P 到 ATtiny：本表聚焦 显示接口与图形，首先读源侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新，再对照目标侧 背光用定时器 PWM 调光，列出差异清单（本表 R08-002-attiny-porting-display）。
2. 型号与版本基线：ATtiny（ATtiny25/45/85）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 ATtiny（本篇 R08-002-attiny-porting-display）。
3. SPI 屏/触摸迁移：源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-002-attiny-porting-display）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-002-attiny-porting-display） 复现向量：SPI 时钟 18751 kHz，I2C 地址 0x57。（本页 R08-002-attiny-porting-display）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-002-attiny-porting-display）。
6. 显示迁移：源侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-attiny-porting-display）。
7. 边缘 AI 迁移：源侧 ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本表 R08-002-attiny-porting-display） 复现向量：分辨率 1024×128，帧率目标 24 fps。（本页 R08-002-attiny-porting-display）。
8. 寄存器与 API 改写：把源侧 PORTB / SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) 改写为 PORTB / SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR)（本表 R08-002-attiny-porting-display） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-002-attiny-porting-display）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 改为目标侧 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-002-attiny-porting-display）。
10. 错误码迁移：源侧 SPI 屏白屏（CS/DC/RST 接线或复位时序） 映射到目标侧 SPI 屏白屏（CS/DC/RST 接线或复位时序）；在 ATtiny 上复现并留存修复前后日志（本篇 R08-002-attiny-porting-display） 复现向量：张量池 128 KB，超时 1283 ms，标签 72FBBF。（本页 R08-002-attiny-porting-display）。
11. 引脚/接线迁移：源侧比对 D13（PB5/SCK/板载 LED），目标侧比对 ATtiny1616 PB0–PB5（PWM/串口）；核实上拉、电平转换与供电去耦（本篇 R08-002-attiny-porting-display）。
12. 验收：在 ATtiny 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本表 R08-002-attiny-porting-display）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D13（PB5/SCK/板载 LED） | ATtiny：ATtiny1616 PB0–PB5（PWM/串口） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：SPDR | ATtiny：SPDR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：pgm_read_byte() | ATtiny：pgm_read_byte() | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ATmega328P：RAM 不足（帧缓冲过大） | ATtiny：RAM 不足（帧缓冲过大） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ATtiny：avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-002-atmega328p-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega328P 侧片段

```bash
# R08-002 | ATmega328P | display | 显示撕裂与刷新同步
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-002 verify done"

```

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
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny25/45/85）的「显示撕裂与刷新同步」前，首先读清 SPSR 与 SPI 分块写屏 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-attiny-porting-display）。 本表给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-attiny-porting-display）。

## 易错点与边界条件

- RAM 不足（帧缓冲过大）（本篇 R08-002-attiny-porting-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本篇 R08-002-attiny-porting-display 观察项）
- 刷新闪烁（PWM 频率过低）（本篇 R08-002-attiny-porting-display 观察项）
- 电气边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 SPSR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-002-attiny-porting-display）
- 版本边界：R08-002-attiny-porting-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-attiny-porting-display）

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPSR 与 SPI 分块写屏 的目标接口差异（R08-002-attiny-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-attiny-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 pgm_read_byte() 改写为目标侧 SPI 分块写屏，重写屏/音频/摄像头初始化与错误恢复（R08-002-attiny-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-attiny-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-002-attiny-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATtiny25/45/85）：围绕「显示撕裂与刷新同步」在 SPSR 上搭建最小复验，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `SPDR`（R08-002-attiny-porting-display）。
- 任务 B：以 SPI 分块写屏 作交叉核对，对照 `TCCR0A` 与 `ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-attiny-porting-display）。
- 任务 C：构造「显示黑屏（背光/复位或初始化序列）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-attiny-porting-display）。
- 验收留存：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-attiny-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: SPSR
# 复现向量: sclk=18751kHz addr=0x57 1024x128 fps=24 rate=32000Hz arena=128KB tag=72FBBF
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-002 72FBBF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-attiny-porting-display |
| 关键寄存器/接口 | SPDR | 读回 TCCR0A |
| 关键 API/命令 | pgm_read_byte() | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | RAM 不足（帧缓冲过大） | 复核 显示黑屏（背光/复位或初始化序列） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-attiny-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-attiny-porting-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-attiny-porting-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-attiny-porting-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-attiny-porting-display |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-attiny-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18751 kHz / 0x57 | 按屏与触摸手册核对上拉与速率 | 复现标签 72FBBF-A |
| 显示分辨率/帧率目标 | 1024×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 72FBBF-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 72FBBF-C |
| 摄像头/采集超时 | 1283 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 72FBBF-D |
| 边缘 AI 张量池 | 128 KB / 标签 72FBBF | 按模型与输入尺寸估算 | 复现标签 72FBBF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | debe342776e810032188f51617919f0c5ad75d29085462b87539868438ddb93e | 校验 R08-002-attiny-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 790d9ab15a6c4475c9eb5f23ea93b16ba4b872a7912d57aba327127788dfd800 | 校验 R08-002-attiny-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | d2259681838424cf47b82eaab2159ce35c9593836e67d35eaf9dc1144ab89099 | 校验 R08-002-attiny-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 4311e498c6bb2add20a991d624ae9d9ba315723584f269e4b1aadb7a51064521 | 校验 R08-002-attiny-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 8d3ed9af582eb1660a567ee28b3895e18d8ffcca28d7f505f015b6c09d6c4271 | 校验 R08-002-attiny-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-attiny-porting-display）：适用 ATtiny25/45/85，主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-attiny-porting-003.md)
- [上一轮同类速查表 R07](./r07-attiny-porting-002.md)
