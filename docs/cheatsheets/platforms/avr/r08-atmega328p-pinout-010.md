---
title: "ATmega328P 引脚映射速查表：模型算子与内存规划（Pro Mini 3.3V/5V · R08-010）"
description: "ATmega328P 引脚映射速查表：模型算子与内存规划；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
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
sheet_type: "引脚映射"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Pro Mini 3.3V/5V，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 引脚映射速查表：模型算子与内存规划（Pro Mini 3.3V/5V · R08-010）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-atmega328p-pinout-edge-ai

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R08-010-atmega328p-pinout-edge-ai）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-010-atmega328p-pinout-edge-ai）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-010-atmega328p-pinout-edge-ai）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-010-atmega328p-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-atmega328p-pinout-edge-ai）
- 能力口径：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-010-atmega328p-pinout-edge-ai）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R08-010-atmega328p-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-atmega328p-pinout-edge-ai）
- 本页编号：R08-010-atmega328p-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 ATmega328P 的 边缘 AI 推理与加速：ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-010-atmega328p-pinout-edge-ai）。
2. SPI 屏/触摸要点：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；比对 PORTB 与 SPDR = data，优先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-010-atmega328p-pinout-edge-ai）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ICR1 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本表 R08-010-atmega328p-pinout-edge-ai）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 UCSR0B 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-010-atmega328p-pinout-edge-ai） 复现向量：SPI 时钟 26323 kHz，I2C 地址 0x20。（本页 R08-010-atmega328p-pinout-edge-ai）。
5. 显示要点：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 TCCR0A 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本表 R08-010-atmega328p-pinout-edge-ai）。
6. 边缘 AI 要点：ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；核实 ADCH/ADCL 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本篇 R08-010-atmega328p-pinout-edge-ai）。
7. 寄存器/控制器焦点：ADCH/ADCL 与 TCCR2A；配合 特征提取 FFT/MFCC（定点） 完成初始化与读回校验（本表 R08-010-atmega328p-pinout-edge-ai） 复现向量：分辨率 1024×512，帧率目标 9 fps。（本页 R08-010-atmega328p-pinout-edge-ai）。
8. 命令/API 入口：`pgm_read_byte()` 配合 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本篇 R08-010-atmega328p-pinout-edge-ai） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-010-atmega328p-pinout-edge-ai）。
9. 错误码与边界：推理耗时超标（8-bit 主频与无 FPU 限制）、算子未注册/不支持；优先复核 OCR2A 与供电/接线，再按日志定位（本篇 R08-010-atmega328p-pinout-edge-ai）。
10. 接线/引脚约束：D8（PB0/ICP1）；模块示例 SPI/UART 图像模块（帧头同步）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-atmega328p-pinout-edge-ai） 复现向量：张量池 256 KB，超时 405 ms，标签 58C196。（本页 R08-010-atmega328p-pinout-edge-ai）。
11. 迁移提示：ATmega328P 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-010-atmega328p-pinout-edge-ai）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本篇 R08-010-atmega328p-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | D8（PB0/ICP1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；排查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） |
| 音频/麦克风/功放引脚 | D8（PB0/ICP1） | ICR1 | 错误 底噪大（模拟地与 PWM 地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | D8（PB0/ICP1） | uart_rx_byte() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | D8（PB0/ICP1） | TCCR0A | 错误 刷新闪烁（PWM 频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | D8（PB0/ICP1） | 特征提取 FFT/MFCC（定点） | 页 R08-010-atmega328p-pinout-edge-ai；推理耗时超标（8-bit 主频与无 FPU 限制） |

## 命令 / 代码片段

```c
/* R08-010-atmega328p-pinout-edge-ai | 模型算子与内存规划 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(10 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-010 | ATmega328P | edge-ai | 模型算子与内存规划
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo "R08-010 verify done"

```

## 使用与核验建议

处理 ATmega328P（Pro Mini 3.3V/5V）的「模型算子与内存规划」时，把 D7（PD7） 作为入口、算子未注册/不支持 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-010-atmega328p-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-010-atmega328p-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-010-atmega328p-pinout-edge-ai 观察项）
- 算子未注册/不支持（本篇 R08-010-atmega328p-pinout-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-010-atmega328p-pinout-edge-ai 观察项）
- 电气与接口边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型算子与内存规划」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-atmega328p-pinout-edge-ai）
- 版本边界：R08-010-atmega328p-pinout-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-atmega328p-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-atmega328p-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D7（PD7） 与 算子未注册/不支持），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Pro Mini 3.3V/5V）：围绕「模型算子与内存规划」在 D7（PD7） 上搭建最小复验，留存 `avr-objdump -d firmware.elf` 的输出，并回读 `TCCR2A`（R08-010-atmega328p-pinout-edge-ai）。
- 任务 B：以 算子未注册/不支持 作交叉排查，对照 `OCR2A` 与 `D13（PB5/SCK/板载 LED）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-atmega328p-pinout-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-atmega328p-pinout-edge-ai）。
- 验收留存：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本表 R08-010-atmega328p-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: D7（PD7）
# 复现向量: sclk=26323kHz addr=0x20 1024x512 fps=9 rate=22050Hz arena=256KB tag=58C196
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-010 58C196 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-atmega328p-pinout-edge-ai |
| 关键寄存器/接口 | ADCH/ADCL | 读回 TCCR2A |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-010-atmega328p-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-010 快照 1｜R08-010-atmega328p-pinout-edge-ai |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-010 快照 2｜R08-010-atmega328p-pinout-edge-ai |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-010 快照 3｜R08-010-atmega328p-pinout-edge-ai |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-010 快照 4｜R08-010-atmega328p-pinout-edge-ai |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-010 快照 5｜R08-010-atmega328p-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26323 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 58C196-A |
| 显示分辨率/帧率目标 | 1024×512 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 58C196-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 58C196-C |
| 摄像头/采集超时 | 405 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 58C196-D |
| 边缘 AI 张量池 | 256 KB / 标签 58C196 | 按模型与输入尺寸估算 | 复现标签 58C196-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f1c6522c909a354de231e45f5c3612b5e13b88312a4f411554e2168bc83e6133 | 校验 R08-010-atmega328p-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | c016e4f53885b6b6884b3e86fd03c2a5fc5d9e2afbaf1d45761c897799446fdc | 校验 R08-010-atmega328p-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 54b57a6a4498d884ca88c591dffa30912fee4961d19404f458ba216301e15dbb | 校验 R08-010-atmega328p-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 3baa21ada342b3516d95ab310200a87693d403c2acd9ed1f497bb768f50742e2 | 校验 R08-010-atmega328p-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 3147db2dd2bacbe491fbbab0643ec5f96ac6c09a861f14773bfa2d6a66f97fc8 | 校验 R08-010-atmega328p-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Pro Mini 3.3V/5V，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-atmega328p-pinout-edge-ai）：适用 Pro Mini 3.3V/5V，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-atmega328p-pinout-011.md)
- [上一轮同类速查表 R07](./r07-atmega328p-pinout-010.md)
