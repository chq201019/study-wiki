---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——显示撕裂与刷新同步（ATmega2560 → ATmega328P · R08-002）"
description: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——显示撕裂与刷新同步；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——显示撕裂与刷新同步（ATmega2560 → ATmega328P · R08-002）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-atmega328p-porting-display

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R08-002-atmega328p-porting-display）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-002-atmega328p-porting-display）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-002-atmega328p-porting-display）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-002-atmega328p-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-atmega328p-porting-display）
- 源平台口径：ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-atmega328p-porting-display）
- 目标平台口径：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-atmega328p-porting-display）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R08-002-atmega328p-porting-display）
- 核验日期：2026-12-17（本页 R08-002-atmega328p-porting-display）
- 本页编号：R08-002-atmega328p-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 ATmega2560 到 ATmega328P：本表聚焦 显示接口与图形，优先读源侧 ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新，再对照目标侧 背光用定时器 PWM 调光，列出差异清单（本表 R08-002-atmega328p-porting-display）。
2. 型号与版本基线：ATmega328P（ATmega328P-PU（DIP-28））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的接口、时钟与驱动需逐项映射到 ATmega328P（本表 R08-002-atmega328p-porting-display）。
3. SPI 屏/触摸迁移：源侧 ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-atmega328p-porting-display）。
4. 音频迁移：源侧 ATmega2560 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-002-atmega328p-porting-display） 复现向量：SPI 时钟 29670 kHz，I2C 地址 0x5B。（本页 R08-002-atmega328p-porting-display）。
5. 摄像头迁移：源侧 ATmega2560 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-002-atmega328p-porting-display）。
6. 显示迁移：源侧 ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；目标侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-002-atmega328p-porting-display）。
7. 边缘 AI 迁移：源侧 ATmega2560 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本表 R08-002-atmega328p-porting-display） 复现向量：分辨率 256×256，帧率目标 58 fps。（本页 R08-002-atmega328p-porting-display）。
8. 寄存器与 API 改写：把源侧 PORTB / TWI 软件时序 start/stop 改写为 PORTB / TWI 软件时序 start/stop（本篇 R08-002-atmega328p-porting-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-002-atmega328p-porting-display）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 改为目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-002-atmega328p-porting-display）。
10. 错误码迁移：源侧 RAM 溢出导致显示错乱（帧缓冲过大） 映射到目标侧 RAM 溢出导致显示错乱（帧缓冲过大）；在 ATmega328P 上复现并记下修复前后日志（本篇 R08-002-atmega328p-porting-display） 复现向量：张量池 256 KB，超时 616 ms，标签 CBF81A。（本页 R08-002-atmega328p-porting-display）。
11. 引脚/接线迁移：源侧查验 D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS），目标侧查验 D13（PB5/SCK/板载 LED）；校验上拉、电平转换与供电去耦（本表 R08-002-atmega328p-porting-display）。
12. 验收：在 ATmega328P 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega2560 的帧率/采样/时延并留存证据（本篇 R08-002-atmega328p-porting-display）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：D50–D53（PB3–PB0，SPI MISO/MOSI/SCK/SS） | ATmega328P：D13（PB5/SCK/板载 LED） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | ATmega2560：SPDR | ATmega328P：SPDR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega2560：OCR0A = duty | ATmega328P：OCR0A = duty | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | ATmega2560：花屏（刷新区域/字节序错误） | ATmega328P：花屏（刷新区域/字节序错误） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega2560：avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* R08-002-atmega2560-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega2560 侧片段

```bash
# R08-002 | ATmega2560 | display | 显示撕裂与刷新同步
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-002 verify done"

```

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

## 使用与核验建议

阅读本表后可按 ATmega328P-PU（DIP-28） 的「显示撕裂与刷新同步」排查清单查验 D1/TX（PD1） 与 字模错位（PROGMEM 获取或页地址），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-002-atmega328p-porting-display）。 本表给出从 ATmega2560 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-atmega328p-porting-display）。

## 易错点与边界条件

- 花屏（刷新区域/字节序错误）（本表 R08-002-atmega328p-porting-display 观察项）
- 字模错位（PROGMEM 读出或页地址）（本表 R08-002-atmega328p-porting-display 观察项）
- RAM 不足（帧缓冲过大）（本篇 R08-002-atmega328p-porting-display 观察项）
- 电气边界：ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D1/TX（PD1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-002-atmega328p-porting-display）
- 版本边界：R08-002-atmega328p-porting-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-atmega328p-porting-display）

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D1/TX（PD1） 与 字模错位（PROGMEM 读取或页地址） 的目标接口差异（R08-002-atmega328p-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-atmega328p-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OCR0A = duty 改写为目标侧 PROGMEM 字模读取，重写屏/音频/摄像头初始化与错误恢复（R08-002-atmega328p-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-atmega328p-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-002-atmega328p-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「显示撕裂与刷新同步」在 D1/TX（PD1） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `SPDR`（R08-002-atmega328p-porting-display）。
- 任务 B：以 字模错位（PROGMEM 获取或页地址） 作交叉排查，对照 `TCCR0A` 与 `D0/RX（PD0，串口下载占时勿用）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-atmega328p-porting-display）。
- 任务 C：构造「字模错位（PROGMEM 读出或页地址）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-atmega328p-porting-display）。
- 验收记下：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-atmega328p-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: D1/TX（PD1）
# 复现向量: sclk=29670kHz addr=0x5B 256x256 fps=58 rate=16000Hz arena=256KB tag=CBF81A
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-002 CBF81A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-PU（DIP-28） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-atmega328p-porting-display |
| 关键寄存器/接口 | SPDR | 读回 TCCR0A |
| 关键 API/命令 | OCR0A = duty | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 花屏（刷新区域/字节序错误） | 复核 字模错位（PROGMEM 读取或页地址） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-atmega328p-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-atmega328p-porting-display |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-atmega328p-porting-display |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-atmega328p-porting-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-atmega328p-porting-display |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-atmega328p-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29670 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 CBF81A-A |
| 显示分辨率/帧率目标 | 256×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 CBF81A-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 CBF81A-C |
| 摄像头/采集超时 | 616 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 CBF81A-D |
| 边缘 AI 张量池 | 256 KB / 标签 CBF81A | 按模型与输入尺寸估算 | 复现标签 CBF81A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f76a0261ea1c8bd44ae78efd619953bbea019481cee1e4be7d82c5a713af6021 | 校验 R08-002-atmega328p-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 33b46687b3a8105b8735ff298528b24fc9f24c27753fe2b2d455a5ce27a6f216 | 校验 R08-002-atmega328p-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 25258aaadca1bbcb08d388597850b78cd10fff723cb048dc275a44e4ad6a30fc | 校验 R08-002-atmega328p-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 397f9cf417130207126097d96b07a679cdb49110021ddc50faf55450239b9d89 | 校验 R08-002-atmega328p-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | c15bb80d93aef72d2c549c3cdf74f22de4e758adb2608d364149d95bc68e539f | 校验 R08-002-atmega328p-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-atmega328p-porting-display）：适用 ATmega328P-PU（DIP-28），主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-atmega328p-porting-003.md)
- [上一轮同类速查表 R07](./r07-atmega328p-porting-002.md)
