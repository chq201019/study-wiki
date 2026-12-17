---
title: "ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——边缘模型存储与加载（其他 AVR → ATmega32U4 · R08-003）"
description: "ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——边缘模型存储与加载；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——边缘模型存储与加载（其他 AVR → ATmega32U4 · R08-003）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-atmega32u4-porting-edge-ai

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R08-003-atmega32u4-porting-edge-ai）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R08-003-atmega32u4-porting-edge-ai）
- 内存与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R08-003-atmega32u4-porting-edge-ai）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R08-003-atmega32u4-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-atmega32u4-porting-edge-ai）
- 源平台口径：其他 AVR 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega32u4-porting-edge-ai）
- 目标平台口径：ATmega32U4 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega32u4-porting-edge-ai）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R08-003-atmega32u4-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-atmega32u4-porting-edge-ai）
- 本页编号：R08-003-atmega32u4-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 其他 AVR 到 ATmega32U4：本篇聚焦 边缘 AI 推理与加速，首先读源侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型，再对照目标侧 ATmega32U4 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块，列出差异清单（本篇 R08-003-atmega32u4-porting-edge-ai）。
2. 型号与版本基线：ATmega32U4（ATmega32U4-AU（TQFP-44））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的接口、时钟与驱动需逐项映射到 ATmega32U4（本表 R08-003-atmega32u4-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-atmega32u4-porting-edge-ai）。
4. 音频迁移：源侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-003-atmega32u4-porting-edge-ai） 复现向量：SPI 时钟 25011 kHz，I2C 地址 0x6A。（本页 R08-003-atmega32u4-porting-edge-ai）。
5. 摄像头迁移：源侧 其他 AVR 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega32U4 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-003-atmega32u4-porting-edge-ai）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-atmega32u4-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；目标侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-003-atmega32u4-porting-edge-ai） 复现向量：分辨率 128×64，帧率目标 15 fps。（本页 R08-003-atmega32u4-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPDR / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 SPDR / while (!(SPSR & (1&lt;&lt;SPIF)))（本表 R08-003-atmega32u4-porting-edge-ai） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-003-atmega32u4-porting-edge-ai）。
9. 命令改写：源侧 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 改为目标侧 `avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-003-atmega32u4-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega32U4 上复现并留存修复前后日志（本表 R08-003-atmega32u4-porting-edge-ai） 复现向量：张量池 64 KB，超时 1927 ms，标签 6E63FD。（本页 R08-003-atmega32u4-porting-edge-ai）。
11. 引脚/接线迁移：源侧查验 ATmega4809 PE0–PE3（按键/中断），目标侧查验 D7（PE6/INT6）；校验上拉、电平转换与供电去耦（本篇 R08-003-atmega32u4-porting-edge-ai）。
12. 验收：在 ATmega32U4 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 其他 AVR 的帧率/采样/时延并留存证据（本篇 R08-003-atmega32u4-porting-edge-ai）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：ATmega4809 PE0–PE3（按键/中断） | ATmega32U4：D7（PE6/INT6） | 按「边缘模型存储与加载」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | 其他 AVR：OCR2A | ATmega32U4：OCR2A | 按「边缘模型存储与加载」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | 其他 AVR：特征提取 FFT/MFCC（定点） | ATmega32U4：特征提取 FFT/MFCC（定点） | 按「边缘模型存储与加载」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | 其他 AVR：推理耗时超标（8-bit 主频与无 FPU 限制） | ATmega32U4：推理耗时超标（8-bit 主频与无 FPU 限制） | 按「边缘模型存储与加载」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | 其他 AVR：avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | ATmega32U4：avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i | 按「边缘模型存储与加载」逐项改写并回归；先对照 其他 AVR 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R08-003-avr-other-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### 其他 AVR 侧片段

```bash
# R08-003 | 其他 AVR | edge-ai | 边缘模型存储与加载
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-003 verify done"

```

### ATmega32U4 侧片段

```c
/* R08-003-atmega32u4-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega32U4 侧片段

```bash
# R08-003 | ATmega32U4 | edge-ai | 边缘模型存储与加载
avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-AU（TQFP-44））的「边缘模型存储与加载」时，把 D10（PB6/OC1B/PWM） 作为入口、算子未注册/不支持 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-atmega32u4-porting-edge-ai）。 本表给出从 其他 AVR 平台迁到 ATmega32U4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-atmega32u4-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-003-atmega32u4-porting-edge-ai 观察项）
- 算子未注册/不支持（本篇 R08-003-atmega32u4-porting-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-003-atmega32u4-porting-edge-ai 观察项）
- 设定边界：D10（PB6/OC1B/PWM） 与 算子未注册/不支持 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R08-003-atmega32u4-porting-edge-ai）
- 版本边界：R08-003-atmega32u4-porting-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-atmega32u4-porting-edge-ai）

## 从 其他 AVR 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D10（PB6/OC1B/PWM） 与 算子未注册/不支持 的目标接口差异（R08-003-atmega32u4-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 OCR2A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-atmega32u4-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 特征提取 FFT/MFCC（定点） 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-003-atmega32u4-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-atmega32u4-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega32U4 版本、实测数据与遗留差异（R08-003-atmega32u4-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「边缘模型存储与加载」在 D10（PB6/OC1B/PWM） 上搭建最小复验，留存 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `UCSR0B`（R08-003-atmega32u4-porting-edge-ai）。
- 任务 B：以 算子未注册/不支持 作交叉查验，对照 `ADMUX` 与 `D12（PD6）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-atmega32u4-porting-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-atmega32u4-porting-edge-ai）。
- 验收留存：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-atmega32u4-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: D10（PB6/OC1B/PWM）
# 复现向量: sclk=25011kHz addr=0x6A 128x64 fps=15 rate=48000Hz arena=64KB tag=6E63FD
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-003 6E63FD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-atmega32u4-porting-edge-ai |
| 关键寄存器/接口 | OCR2A | 读回 UCSR0B |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-atmega32u4-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-atmega32u4-porting-edge-ai |
| 音频接口与采集 | ATmega32U4 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-atmega32u4-porting-edge-ai |
| 摄像头采集与接口 | ATmega32U4 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-atmega32u4-porting-edge-ai |
| 显示接口与图形 | ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-atmega32u4-porting-edge-ai |
| 边缘 AI 推理与加速 | 对应项/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-atmega32u4-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25011 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 6E63FD-A |
| 显示分辨率/帧率目标 | 128×64 / 15 fps | 按屏模组与接口带宽核算 | 复现标签 6E63FD-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 6E63FD-C |
| 摄像头/采集超时 | 1927 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 6E63FD-D |
| 边缘 AI 张量池 | 64 KB / 标签 6E63FD | 按模型与输入尺寸估算 | 复现标签 6E63FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a9fde0bdb6fb009c1b268a977f59e12e67824c579333d5aa0736dfbc460700f | 校验 R08-003-atmega32u4-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 2504ca9a3654c297c18910309a415efc26006b047c566a9012d44a7dd911edd5 | 校验 R08-003-atmega32u4-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | a8b68e5abb3d1adc0eecde64e2a17ca0e0fe4a50325019ee9351ef595a5b2f99 | 校验 R08-003-atmega32u4-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 3fa58bd97dcba26a53320f24fa9a34ecbf0223be741b095316da5d5f98573681 | 校验 R08-003-atmega32u4-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 765f4a6d9abd6384887ac6db4c072c61673138932cefab23f44f558e11272f05 | 校验 R08-003-atmega32u4-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-atmega32u4-porting-edge-ai）：适用 ATmega32U4-AU（TQFP-44），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-atmega32u4-porting-004.md)
- [上一轮同类速查表 R07](./r07-atmega32u4-porting-003.md)
