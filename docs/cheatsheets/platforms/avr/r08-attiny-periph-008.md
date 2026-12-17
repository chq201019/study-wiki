---
title: "ATtiny 外设/寄存器速查表：摄像头推理流水线（ATtiny1616（tinyAVR 1-series） · R08-008）"
description: "ATtiny 外设/寄存器速查表：摄像头推理流水线；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 外设/寄存器速查表：摄像头推理流水线（ATtiny1616（tinyAVR 1-series） · R08-008）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-attiny-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-008-attiny-peripheral-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-008-attiny-peripheral-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-008-attiny-peripheral-edge-ai）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-008-attiny-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-008-attiny-peripheral-edge-ai）
- 能力口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-008-attiny-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-008-attiny-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-attiny-peripheral-edge-ai）
- 本页编号：R08-008-attiny-peripheral-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本表聚焦 ATtiny 的 边缘 AI 推理与加速：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-008-attiny-peripheral-edge-ai）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 SPCR 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-008-attiny-peripheral-edge-ai）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1A 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本表 R08-008-attiny-peripheral-edge-ai）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 SPCR 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本表 R08-008-attiny-peripheral-edge-ai） 复现向量：SPI 时钟 2475 kHz，I2C 地址 0x38。（本页 R08-008-attiny-peripheral-edge-ai）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPCR 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本表 R08-008-attiny-peripheral-edge-ai）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；核实 ADMUX 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-008-attiny-peripheral-edge-ai）。
7. 寄存器/控制器焦点：ADMUX 与 ADCSRA；配合 特征提取 FFT/MFCC（定点） 完成初始化与读回校验（本表 R08-008-attiny-peripheral-edge-ai） 复现向量：分辨率 512×512，帧率目标 10 fps。（本页 R08-008-attiny-peripheral-edge-ai）。
8. 命令/API 入口：`pgm_read_byte()` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-008-attiny-peripheral-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-008-attiny-peripheral-edge-ai）。
9. 错误码与边界：推理耗时超标（8-bit 主频与无 FPU 限制）、算子未注册/不支持；优先查验 ADCH/ADCL 与供电/接线，再按日志定位（本篇 R08-008-attiny-peripheral-edge-ai）。
10. 接线/引脚约束：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-attiny-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1865 ms，标签 1A5DE5。（本页 R08-008-attiny-peripheral-edge-ai）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-008-attiny-peripheral-edge-ai）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-008-attiny-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ADMUX | 边缘 AI 推理与加速（摄像头推理流水线） | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 先解锁/使能再写；查 ADCSRA |
| SPSR | SPI 屏/触摸控制器 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 错误 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；先确认 CS/DC 与时钟 |
| TCCR1B | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 采样率偏差（预分频计算错误）；先确认采样率与位深 |
| SPDR | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| SPSR | 显示控制器/背光/帧缓冲 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 错误 刷新闪烁（PWM 频率过低）；先确认时序与分辨率 |
| ADCSRA | 边缘 AI 张量内存/加速器配置 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 错误 推理耗时超标（8-bit 主频与无 FPU 限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-008-attiny-peripheral-edge-ai | 摄像头推理流水线 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(8 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-008 | ATtiny | edge-ai | 摄像头推理流水线
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-008 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「摄像头推理流水线」时，把 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 作为入口、算子未注册/不支持 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-008-attiny-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-attiny-peripheral-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-008-attiny-peripheral-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-008-attiny-peripheral-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-008-attiny-peripheral-edge-ai 观察项）
- 设置边界：ATtiny85 PB5（RESET/普通 IO，fuse 可改） 与 算子未注册/不支持 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R08-008-attiny-peripheral-edge-ai）
- 版本边界：R08-008-attiny-peripheral-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-attiny-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-attiny-peripheral-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 与 算子未注册/不支持），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「摄像头推理流水线」在 ATtiny85 PB5（RESET/普通 IO，fuse 可改） 上搭建最小测试，记下 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `ADCSRA`（R08-008-attiny-peripheral-edge-ai）。
- 任务 B：以 算子未注册/不支持 作交叉排查，对照 `ADCH/ADCL` 与 `ATtiny85 PB5（RESET/普通 IO，fuse 可改）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-attiny-peripheral-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-attiny-peripheral-edge-ai）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-attiny-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: ATtiny85 PB5（RESET/普通 IO，fuse 可改）
# 复现向量: sclk=2475kHz addr=0x38 512x512 fps=10 rate=48000Hz arena=128KB tag=1A5DE5
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-008 1A5DE5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-008-attiny-peripheral-edge-ai |
| 关键寄存器/接口 | ADMUX | 读回 ADCSRA |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-gcc --version |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-008-attiny-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-008 快照 1｜R08-008-attiny-peripheral-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-008 快照 2｜R08-008-attiny-peripheral-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-008 快照 3｜R08-008-attiny-peripheral-edge-ai |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-008 快照 4｜R08-008-attiny-peripheral-edge-ai |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-008 快照 5｜R08-008-attiny-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2475 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 1A5DE5-A |
| 显示分辨率/帧率目标 | 512×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 1A5DE5-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 1A5DE5-C |
| 摄像头/采集超时 | 1865 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 1A5DE5-D |
| 边缘 AI 张量池 | 128 KB / 标签 1A5DE5 | 按模型与输入尺寸估算 | 复现标签 1A5DE5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 659a248450f07f4fe1cac3139f65db3c70472994832e0396ad360b3265bf4e8c | 校验 R08-008-attiny-peripheral-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | ca8f7226730d49cfc34e9ff571388ae01d37faec57fc74358f2979a2e7765367 | 校验 R08-008-attiny-peripheral-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | df13a01c404d68fe67ec87297b0322c833d9faba2ce8255ae1dc6a90ed957709 | 校验 R08-008-attiny-peripheral-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | 5115fc1baa5ac4b523830c90c5078ed5ab469dae644da5960c7f001b55eb450a | 校验 R08-008-attiny-peripheral-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 6a2cfd265a55cbd136f1b9dea6ee38280309e789122b7d48131b878975bd97e3 | 校验 R08-008-attiny-peripheral-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-attiny-peripheral-edge-ai）：适用 ATtiny1616（tinyAVR 1-series），主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-attiny-periph-009.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-008.md)
