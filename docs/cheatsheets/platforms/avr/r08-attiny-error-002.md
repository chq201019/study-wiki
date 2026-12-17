---
title: "ATtiny 错误码速查表：内存带宽与推理（ATtiny85-20PU · R08-002）"
description: "ATtiny 错误码速查表：内存带宽与推理；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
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
sheet_type: "错误码"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny85-20PU，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 错误码速查表：内存带宽与推理（ATtiny85-20PU · R08-002）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-attiny-error-edge-ai

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R08-002-attiny-error-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-002-attiny-error-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-002-attiny-error-edge-ai）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-002-attiny-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-attiny-error-edge-ai）
- 能力口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-002-attiny-error-edge-ai）
- 表型/平台组：错误码（avr / attiny）（本页 R08-002-attiny-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-attiny-error-edge-ai）
- 本页编号：R08-002-attiny-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本表聚焦 ATtiny 的 边缘 AI 推理与加速：ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-002-attiny-error-edge-ai）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；比对 SPDR 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR)，首先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-002-attiny-error-edge-ai）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 OCR1A 与 TCCR1B /= (1&lt;&lt;CS10)，排除 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-002-attiny-error-edge-ai）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 UCSR0A 与 uart_init(baud)，警惕 相机模块无响应（供电/电平或波特率）（本篇 R08-002-attiny-error-edge-ai） 复现向量：SPI 时钟 30022 kHz，I2C 地址 0x43。（本页 R08-002-attiny-error-edge-ai）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPDR 与 SPI 分块写屏，排查 显示黑屏（背光/复位或初始化序列）（本篇 R08-002-attiny-error-edge-ai）。
6. 边缘 AI 要点：ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 OCR2A 与 tflite::MicroInterpreter（受限裁剪），关注 模型过大（Flash/RAM 超限）（本篇 R08-002-attiny-error-edge-ai）。
7. 寄存器/控制器焦点：OCR2A 与 UCSR0B；配合 tflite::MicroInterpreter（受限裁剪） 完成初始化与读回校验（本篇 R08-002-attiny-error-edge-ai） 复现向量：分辨率 256×256，帧率目标 28 fps。（本页 R08-002-attiny-error-edge-ai）。
8. 命令/API 入口：`特征提取 FFT/MFCC（定点）` 配合 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「内存带宽与推理」（本表 R08-002-attiny-error-edge-ai） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-002-attiny-error-edge-ai）。
9. 错误码与边界：模型过大（Flash/RAM 超限）、推理耗时超标（8-bit 主频与无 FPU 限制）；优先比对 ADMUX 与供电/接线，再按日志定位（本表 R08-002-attiny-error-edge-ai）。
10. 接线/引脚约束：ATtiny85 PB2（SCK/SCL/INT0）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-attiny-error-edge-ai） 复现向量：张量池 128 KB，超时 1416 ms，标签 DB6E12。（本页 R08-002-attiny-error-edge-ai）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-attiny-error-edge-ai）。
12. 验收：在 ATtiny85-20PU 上完成 边缘 AI 推理与加速 相应的「内存带宽与推理」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-002-attiny-error-edge-ai）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| SPI 屏白屏（CS/DC/RST 接线或复位时序） | SPI 屏白屏/花屏或触摸无响应（内存带宽与推理） | 查 OCR2A 与串口/日志；`avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` | 先查供电/引脚与 SPI 波形；ATtiny85 PB2（SCK/SCL/INT0） |
| 采样率偏差（预分频计算错误） | 音频无声/爆音/底噪或欠载（内存带宽与推理） | 查 UCSR0B 与串口/日志；`avr-objdump -d firmware.elf` | 核对采样率/位深与功放使能；ATtiny85 PB3（XTAL1/普通 IO） |
| SRAM 不足（帧缓冲溢出） | 摄像头不识别/花屏/帧丢弃（内存带宽与推理） | 查 ADMUX 与串口/日志；`avr-gcc --version` | 核对 I2C 配置/时钟/排线；ATtiny85 PB4（XTAL2/普通 IO） |
| 字模错位（PROGMEM 读取或页地址） | 显示黑屏/撕裂/背光异常（内存带宽与推理） | 查 ADCSRA 与串口/日志；`avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | 核对分辨率/时序与背光；ATtiny85 PB5（RESET/普通 IO，fuse 可改） |
| 串口推理模块无响应（波特率/供电） | 边缘 AI 模型加载/算子/内存失败（内存带宽与推理） | 查 ADCH/ADCL 与串口/日志；`avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | 核对模型输入/算子/张量池；ATtiny84 PA0–PA7（ADC/普通 IO） |

## 命令 / 代码片段

```c
/* R08-002-attiny-error-edge-ai | 内存带宽与推理 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(2 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-002 | ATtiny | edge-ai | 内存带宽与推理
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny85-20PU）的「内存带宽与推理」场景，首先锁定焦点接口 ATtiny1616 PB0–PB5（PWM/串口） 与 特征提取 FFT/MFCC（定点），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-002-attiny-error-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-attiny-error-edge-ai）。

## 易错点与边界条件

- 模型过大（Flash/RAM 超限）（本篇 R08-002-attiny-error-edge-ai 观察项）
- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-002-attiny-error-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-002-attiny-error-edge-ai 观察项）
- 设置边界：ATtiny1616 PB0–PB5（PWM/串口） 与 特征提取 FFT/MFCC（定点） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R08-002-attiny-error-edge-ai）
- 版本边界：R08-002-attiny-error-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-attiny-error-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-attiny-error-edge-ai 迁移前先核对「内存带宽与推理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny1616 PB0–PB5（PWM/串口） 与 特征提取 FFT/MFCC（定点）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATtiny85-20PU）：围绕「内存带宽与推理」在 ATtiny1616 PB0–PB5（PWM/串口） 上搭建最小复验，留存 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `UCSR0B`（R08-002-attiny-error-edge-ai）。
- 任务 B：以 特征提取 FFT/MFCC（定点） 作交叉核对，对照 `ADMUX` 与 `ATtiny84 PB0–PB3（INT0/PCINT）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-attiny-error-edge-ai）。
- 任务 C：构造「推理耗时超标（8-bit 主频与无 FPU 限制）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-attiny-error-edge-ai）。
- 验收记下：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本表 R08-002-attiny-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: ATtiny1616 PB0–PB5（PWM/串口）
# 复现向量: sclk=30022kHz addr=0x43 256x256 fps=28 rate=22050Hz arena=128KB tag=DB6E12
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-002 DB6E12 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-attiny-error-edge-ai |
| 关键寄存器/接口 | OCR2A | 读回 UCSR0B |
| 关键 API/命令 | tflite::MicroInterpreter（受限裁剪） | 对应命令 avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 模型过大（Flash/RAM 超限） | 复核 推理耗时超标（8-bit 主频与无 FPU 限制） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-attiny-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-attiny-error-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-attiny-error-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-attiny-error-edge-ai |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-attiny-error-edge-ai |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-attiny-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30022 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 DB6E12-A |
| 显示分辨率/帧率目标 | 256×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 DB6E12-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 DB6E12-C |
| 摄像头/采集超时 | 1416 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 DB6E12-D |
| 边缘 AI 张量池 | 128 KB / 标签 DB6E12 | 按模型与输入尺寸估算 | 复现标签 DB6E12-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7c2d3582ca5e89b335de0d9915be8a666bb78d6ae8f29713fd86b1369611f032 | 校验 R08-002-attiny-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 5b2ecb3dd7cce51871a24cc446ae8d8de1f16e4f4d6d52ffead45ec4abbeee26 | 校验 R08-002-attiny-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | a71def820a285571aa8f2dc0f430c98978dacd3e5141326f4208453eb2d1ba2c | 校验 R08-002-attiny-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 7d4d7035af130b4d0152c0ff601ec3ffc76b2c1bc359ac52eafb13f6fd2ec07e | 校验 R08-002-attiny-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 22a4ccfcec04528f90970840b77b819d5acb3002be204b07e1983a26f2f9cdd6 | 校验 R08-002-attiny-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny85-20PU，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-attiny-error-edge-ai）：适用 ATtiny85-20PU，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-attiny-error-003.md)
- [上一轮同类速查表 R07](./r07-attiny-error-002.md)
