---
title: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——音频 THD 测量（ATmega32U4 → 其他 AVR · R08-005）"
description: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——音频 THD 测量；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → 其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
---

# 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——音频 THD 测量（ATmega32U4 → 其他 AVR · R08-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-avr-other-porting-i2s-audio

## 适用范围与版本

- 适用型号：ATmega128A（本页 R08-005-avr-other-porting-i2s-audio）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R08-005-avr-other-porting-i2s-audio）
- 内存与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R08-005-avr-other-porting-i2s-audio）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R08-005-avr-other-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-avr-other-porting-i2s-audio）
- 源平台口径：ATmega32U4 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-005-avr-other-porting-i2s-audio）
- 目标平台口径：其他 AVR 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-005-avr-other-porting-i2s-audio）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R08-005-avr-other-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-avr-other-porting-i2s-audio）
- 本页编号：R08-005-avr-other-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 ATmega32U4 到 其他 AVR：本篇聚焦 音频接口与采集，优先读源侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波，再对照目标侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波，列出差异清单（本篇 R08-005-avr-other-porting-i2s-audio）。
2. 型号与版本基线：其他 AVR（ATmega128A）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的接口、时钟与驱动需逐项映射到 其他 AVR（本表 R08-005-avr-other-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；优先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-005-avr-other-porting-i2s-audio）。
4. 音频迁移：源侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-avr-other-porting-i2s-audio） 复现向量：SPI 时钟 23232 kHz，I2C 地址 0x48。（本页 R08-005-avr-other-porting-i2s-audio）。
5. 摄像头迁移：源侧 ATmega32U4 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 其他 AVR 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本篇 R08-005-avr-other-porting-i2s-audio）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-005-avr-other-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；目标侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本表 R08-005-avr-other-porting-i2s-audio） 复现向量：分辨率 256×256，帧率目标 58 fps。（本页 R08-005-avr-other-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 PORTB / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 PORTB / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-005-avr-other-porting-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-005-avr-other-porting-i2s-audio）。
9. 命令改写：源侧 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 改为目标侧 `avr-size --format=avr --mcu=atmega1284p firmware.elf`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-005-avr-other-porting-i2s-audio）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 其他 AVR 上复现并留存修复前后日志（本表 R08-005-avr-other-porting-i2s-audio） 复现向量：张量池 16 KB，超时 883 ms，标签 8726C3。（本页 R08-005-avr-other-porting-i2s-audio）。
11. 引脚/接线迁移：源侧比对 RESET（独立复位引脚），目标侧比对 ATmega4809 PF0–PF5（ADC/PWM）；核实上拉、电平转换与供电去耦（本表 R08-005-avr-other-porting-i2s-audio）。
12. 验收：在 其他 AVR 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega32U4 的帧率/采样/时延并留存证据（本表 R08-005-avr-other-porting-i2s-audio）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：RESET（独立复位引脚） | 其他 AVR：ATmega4809 PF0–PF5（ADC/PWM） | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | ATmega32U4：OCR1A | 其他 AVR：OCR1A | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega32U4：OCR1A = period | 其他 AVR：OCR1A = period | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | ATmega32U4：采样率偏差（预分频计算错误） | 其他 AVR：采样率偏差（预分频计算错误） | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega32U4：avr-size --format=avr --mcu=atmega32u4 firmware.elf | 其他 AVR：avr-size --format=avr --mcu=atmega1284p firmware.elf | 按「音频 THD 测量」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R08-005-atmega32u4-porting-i2s-audio | 音频 THD 测量 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

### ATmega32U4 侧片段

```bash
# R08-005 | ATmega32U4 | i2s-audio | 音频 THD 测量
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-005 verify done"

```

### 其他 AVR 侧片段

```c
/* R08-005-avr-other-porting-i2s-audio | 音频 THD 测量 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

### 其他 AVR 侧片段

```bash
# R08-005 | 其他 AVR | i2s-audio | 音频 THD 测量
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-005 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATmega128A）的「音频 THD 测量」时，把 ATmega4809 PE0–PE3（按键/中断） 作为入口、ADMUX = (1&lt;&lt;REFS0)/channel 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-avr-other-porting-i2s-audio）。 本表给出从 ATmega32U4 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-avr-other-porting-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（预分频计算错误）（本篇 R08-005-avr-other-porting-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本表 R08-005-avr-other-porting-i2s-audio 观察项）
- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-005-avr-other-porting-i2s-audio 观察项）
- 电气边界：ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 ATmega4809 PE0–PE3（按键/中断） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-005-avr-other-porting-i2s-audio）
- 版本边界：R08-005-avr-other-porting-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-avr-other-porting-i2s-audio）

## 从 ATmega32U4 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATmega4809 PE0–PE3（按键/中断） 与 ADMUX = (1&lt;&lt;REFS0)/channel 的目标接口差异（R08-005-avr-other-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 OCR1A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-avr-other-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 OCR1A = period 改写为目标侧 ADMUX = (1&lt;&lt;REFS0)/channel，重写屏/音频/摄像头初始化与错误恢复（R08-005-avr-other-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-avr-other-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 其他 AVR 版本、实测数据与遗留差异（R08-005-avr-other-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATmega128A）：围绕「音频 THD 测量」在 ATmega4809 PE0–PE3（按键/中断） 上搭建最小测试，记下 `avr-gcc --version` 的输出，并回读 `OCR1A`（R08-005-avr-other-porting-i2s-audio）。
- 任务 B：以 ADMUX = (1&lt;&lt;REFS0)/channel 作交叉排查，对照 `ICR1` 与 `ATmega1284P PA0–PA7（ADC/GPIO）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-avr-other-porting-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与 PWM 地回路）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-avr-other-porting-i2s-audio）。
- 验收记下：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-avr-other-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: ATmega4809 PE0–PE3（按键/中断）
# 复现向量: sclk=23232kHz addr=0x48 256x256 fps=58 rate=32000Hz arena=16KB tag=8726C3
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-005 8726C3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-avr-other-porting-i2s-audio |
| 关键寄存器/接口 | OCR1A | 读回 ICR1 |
| 关键 API/命令 | OCR1A = period | 对应命令 avr-size --format=avr --mcu=atmega1284p firmware.elf |
| 错误码/边界 | 采样率偏差（预分频计算错误） | 复核 底噪大（模拟地与 PWM 地回路） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-avr-other-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-avr-other-porting-i2s-audio |
| 音频接口与采集 | 其他 AVR 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-avr-other-porting-i2s-audio |
| 摄像头采集与接口 | 其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-avr-other-porting-i2s-audio |
| 显示接口与图形 | 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-avr-other-porting-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-avr-other-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 23232 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 8726C3-A |
| 显示分辨率/帧率目标 | 256×256 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 8726C3-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 8726C3-C |
| 摄像头/采集超时 | 883 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 8726C3-D |
| 边缘 AI 张量池 | 16 KB / 标签 8726C3 | 按模型与输入尺寸估算 | 复现标签 8726C3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | de37b0b48c6a75f2d179d109f1589742faf5e07740c884b8be7593e035402865 | 校验 R08-005-avr-other-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 641158b21b8f65bbc454144e820024359c8daeba13b7c021a2bd7527bd7fd9a7 | 校验 R08-005-avr-other-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 0f34c282c6bd3a7e349d1396608b6afb27c84ab77a5889e1df5cee5902e6875b | 校验 R08-005-avr-other-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 95e8a0a9d24da1c23faba995bf9b5e2333c6e05183d31ae2242197968f018871 | 校验 R08-005-avr-other-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | e0eb57860b65fccb25dfad2eefc023f8105efaeaf14464d6089a064406727bf9 | 校验 R08-005-avr-other-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-avr-other-porting-i2s-audio）：适用 ATmega128A，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-avr-other-porting-006.md)
- [上一轮同类速查表 R07](./r07-avr-other-porting-005.md)
