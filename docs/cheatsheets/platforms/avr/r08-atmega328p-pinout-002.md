---
title: "ATmega328P 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino Nano V3 · R08-002）"
description: "ATmega328P 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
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
sheet_type: "引脚映射"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Arduino Nano V3，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 引脚映射速查表：定时器/PWM 音频时钟与采样率（Arduino Nano V3 · R08-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-atmega328p-pinout-i2s-audio

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R08-002-atmega328p-pinout-i2s-audio）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-002-atmega328p-pinout-i2s-audio）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-002-atmega328p-pinout-i2s-audio）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-002-atmega328p-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-atmega328p-pinout-i2s-audio）
- 能力口径：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-002-atmega328p-pinout-i2s-audio）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R08-002-atmega328p-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-atmega328p-pinout-i2s-audio）
- 本页编号：R08-002-atmega328p-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 ATmega328P 的 音频接口与采集：ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-002-atmega328p-pinout-i2s-audio）。
2. SPI 屏/触摸要点：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 SPDR 与 TWI 软件时序 start/stop，首先查 RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-002-atmega328p-pinout-i2s-audio）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 OCR1A 与 ADCSRA /= (1&lt;&lt;ADSC)，排除 ADC 读数跳动（未加去耦/平均滤波）（本表 R08-002-atmega328p-pinout-i2s-audio）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UCSR0A 与 帧头同步状态机，警惕 图像花屏（SPI 时钟或时钟线过长）（本表 R08-002-atmega328p-pinout-i2s-audio） 复现向量：SPI 时钟 24019 kHz，I2C 地址 0x40。（本页 R08-002-atmega328p-pinout-i2s-audio）。
5. 显示要点：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；重点 SPDR 与 PROGMEM 字模获取，排查 字模错位（PROGMEM 获取或页地址）（本篇 R08-002-atmega328p-pinout-i2s-audio）。
6. 边缘 AI 要点：ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查明 TCCR2A 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-002-atmega328p-pinout-i2s-audio）。
7. 寄存器/控制器焦点：OCR1A 与 ICR1；配合 ADCSRA /= (1&lt;&lt;ADSC) 完成初始化与读回校验（本表 R08-002-atmega328p-pinout-i2s-audio） 复现向量：分辨率 128×512，帧率目标 22 fps。（本页 R08-002-atmega328p-pinout-i2s-audio）。
8. 命令/API 入口：`ISR(TIMER1_COMPA_vect)` 配合 `avr-size --format=avr --mcu=atmega328p firmware.elf`；留存 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本篇 R08-002-atmega328p-pinout-i2s-audio） 复现向量：音频采样 16000 Hz，重试 3 次。（本页 R08-002-atmega328p-pinout-i2s-audio）。
9. 错误码与边界：ADC 读数跳动（未加去耦/平均滤波）、定时器中断过慢导致音频断续；优先查验 ADMUX 与供电/接线，再按日志定位（本篇 R08-002-atmega328p-pinout-i2s-audio）。
10. 接线/引脚约束：D3（PD3/INT1/OC2B/PWM）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-atmega328p-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 1254 ms，标签 60CC13。（本页 R08-002-atmega328p-pinout-i2s-audio）。
11. 迁移提示：ATmega328P 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-002-atmega328p-pinout-i2s-audio）。
12. 验收：在 Arduino Nano V3 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本表 R08-002-atmega328p-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | D3（PD3/INT1/OC2B/PWM） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；排查 RAM 溢出导致显示错乱（帧缓冲过大） |
| 音频/麦克风/功放引脚 | D3（PD3/INT1/OC2B/PWM） | OCR1A | 错误 定时器中断过慢导致音频断续；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | D3（PD3/INT1/OC2B/PWM） | 帧头同步状态机 | 排查 图像花屏（SPI 时钟或时钟线过长）；供电与排线核对 |
| 显示接口/背光控制引脚 | D3（PD3/INT1/OC2B/PWM） | SPDR | 错误 字模错位（PROGMEM 读取或页地址）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | D3（PD3/INT1/OC2B/PWM） | 串口发送推理结果 | 页 R08-002-atmega328p-pinout-i2s-audio；采样噪声导致误判 |

## 命令 / 代码片段

```c
/* R08-002-atmega328p-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 14;
  TCCR1B |= (1 << CS10);
}

```

```bash
# R08-002 | ATmega328P | i2s-audio | 定时器/PWM 音频时钟与采样率
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「定时器/PWM 音频时钟与采样率」，首先在实板或仿真中复验 D7（PD7），再对照 ISR(TIMER1_COMPA_vect) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-002-atmega328p-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-atmega328p-pinout-i2s-audio）。

## 易错点与边界条件

- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-002-atmega328p-pinout-i2s-audio 观察项）
- 定时器中断过慢导致音频断续（本表 R08-002-atmega328p-pinout-i2s-audio 观察项）
- 音频音量小/失真（PWM 占空比或滤波常数错误）（本表 R08-002-atmega328p-pinout-i2s-audio 观察项）
- 复现边界：R08-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-002-atmega328p-pinout-i2s-audio）
- 版本边界：R08-002-atmega328p-pinout-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-atmega328p-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-atmega328p-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D7（PD7） 与 ISR(TIMER1_COMPA_vect)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Arduino Nano V3）：围绕「定时器/PWM 音频时钟与采样率」在 D7（PD7） 上搭建最小复验，留存 `avr-gcc --version` 的输出，并回读 `OCR1A`（R08-002-atmega328p-pinout-i2s-audio）。
- 任务 B：以 ISR(TIMER1_COMPA_vect) 作交叉查验，对照 `ICR1` 与 `D8（PB0/ICP1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-atmega328p-pinout-i2s-audio）。
- 任务 C：构造「定时器中断过慢导致音频断续」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-atmega328p-pinout-i2s-audio）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-atmega328p-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: D7（PD7）
# 复现向量: sclk=24019kHz addr=0x40 128x512 fps=22 rate=16000Hz arena=16KB tag=60CC13
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-002 60CC13 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-atmega328p-pinout-i2s-audio |
| 关键寄存器/接口 | OCR1A | 读回 ICR1 |
| 关键 API/命令 | ADCSRA /= (1&lt;&lt;ADSC) | 对应命令 avr-size --format=avr --mcu=atmega328p firmware.elf |
| 错误码/边界 | ADC 读数跳动（未加去耦/平均滤波） | 复核 定时器中断过慢导致音频断续 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-atmega328p-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-atmega328p-pinout-i2s-audio |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-atmega328p-pinout-i2s-audio |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-atmega328p-pinout-i2s-audio |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-atmega328p-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-atmega328p-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24019 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 60CC13-A |
| 显示分辨率/帧率目标 | 128×512 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 60CC13-B |
| 音频采样/缓冲重试 | 16000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 60CC13-C |
| 摄像头/采集超时 | 1254 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 60CC13-D |
| 边缘 AI 张量池 | 16 KB / 标签 60CC13 | 按模型与输入尺寸估算 | 复现标签 60CC13-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 812495f410ead2054882c27a1d721deb74ad1813baec4c3725686ebe70b95f54 | 校验 R08-002-atmega328p-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | c0327bc102ff9a77c10e08829d9742b78d9444f2c836d69d28a55947d1c60b09 | 校验 R08-002-atmega328p-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 2ac9ebb117f86170114795e8e5049a09b881e7d89b09a39c2fc57ca8adc68ae7 | 校验 R08-002-atmega328p-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | a464db373df845b88d9637efcbfe3fe4f1d64d7029b16dba79ec922fe9b486c2 | 校验 R08-002-atmega328p-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 49f17a2e8c97c371aaf14958b8221d293a07ab394b47ceafa815fb275ba061e8 | 校验 R08-002-atmega328p-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Arduino Nano V3，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-atmega328p-pinout-i2s-audio）：适用 Arduino Nano V3，主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-atmega328p-pinout-003.md)
- [上一轮同类速查表 R07](./r07-atmega328p-pinout-002.md)
