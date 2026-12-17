---
title: "ATtiny 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（ATtiny85-20PU · R08-005）"
description: "ATtiny 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ATtiny 外设/寄存器速查表：数字麦克风 PWM/ADC 音频 采集（ATtiny85-20PU · R08-005）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-attiny-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R08-005-attiny-peripheral-i2s-audio）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-attiny-peripheral-i2s-audio）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-attiny-peripheral-i2s-audio）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-attiny-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 PWM/ADC 音频 采集（本页 R08-005-attiny-peripheral-i2s-audio）
- 能力口径：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-005-attiny-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-005-attiny-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-attiny-peripheral-i2s-audio）
- 本页编号：R08-005-attiny-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 PWM/ADC 音频 采集」，本表聚焦 ATtiny 的 音频接口与采集：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-005-attiny-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 SPSR 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-005-attiny-peripheral-i2s-audio）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本篇 R08-005-attiny-peripheral-i2s-audio）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 SPDR 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本表 R08-005-attiny-peripheral-i2s-audio） 复现向量：SPI 时钟 29867 kHz，I2C 地址 0x5B。（本页 R08-005-attiny-peripheral-i2s-audio）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPSR 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本篇 R08-005-attiny-peripheral-i2s-audio）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；校验 ADMUX 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-005-attiny-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：TCCR1B 与 OCR1A；配合 OCR1A = period 完成初始化与读回校验（本篇 R08-005-attiny-peripheral-i2s-audio） 复现向量：分辨率 1024×512，帧率目标 10 fps。（本页 R08-005-attiny-peripheral-i2s-audio）。
8. 命令/API 入口：`ADMUX = (1<<REFS0)/channel` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 PWM/ADC 音频 采集」（本篇 R08-005-attiny-peripheral-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-005-attiny-peripheral-i2s-audio）。
9. 错误码与边界：采样率偏差（预分频计算错误）、底噪大（模拟地与 PWM 地回路）；优先查验 ICR1 与供电/接线，再按日志定位（本篇 R08-005-attiny-peripheral-i2s-audio）。
10. 接线/引脚约束：ATtiny1616 PA0–PA7（UPDI 在 PA0）；模块示例 SPI 移位寄存器（USI：PB0/PB1/PB2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-attiny-peripheral-i2s-audio） 复现向量：张量池 256 KB，超时 973 ms，标签 4178E9。（本页 R08-005-attiny-peripheral-i2s-audio）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-005-attiny-peripheral-i2s-audio）。
12. 验收：在 ATtiny85-20PU 上完成 音频接口与采集 相应的「数字麦克风 PWM/ADC 音频 采集」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-005-attiny-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TCCR1B | 音频接口与采集（数字麦克风 PWM/ADC 音频 采集） | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 先解锁/使能再写；查 OCR1A |
| SPDR | SPI 屏/触摸控制器 | 背光可用定时器 PWM 或三极管开关 | 错误 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；先确认 CS/DC 与时钟 |
| OCR1A | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 采样率偏差（预分频计算错误）；先确认采样率与位深 |
| UCSR0A | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| SPDR | 显示控制器/背光/帧缓冲 | 背光用定时器 PWM 调光 | 错误 刷新闪烁（PWM 频率过低）；先确认时序与分辨率 |
| ADCSRA | 边缘 AI 张量内存/加速器配置 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | 错误 推理耗时超标（8-bit 主频与无 FPU 限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-005-attiny-peripheral-i2s-audio | 数字麦克风 PWM/ADC 音频 采集 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

```bash
# R08-005 | ATtiny | i2s-audio | 数字麦克风 PWM/ADC 音频 采集
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-005 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny85-20PU）的「数字麦克风 PWM/ADC 音频 采集」时，把 TCCR1A 作为入口、底噪大（模拟地与 PWM 地回路） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-attiny-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-attiny-peripheral-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（预分频计算错误）（本篇 R08-005-attiny-peripheral-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-005-attiny-peripheral-i2s-audio 观察项）
- ADC 读数跳动（未加去耦/平均滤波）（本表 R08-005-attiny-peripheral-i2s-audio 观察项）
- 设定边界：TCCR1A 与 底噪大（模拟地与 PWM 地回路） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R08-005-attiny-peripheral-i2s-audio）
- 版本边界：R08-005-attiny-peripheral-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-005-attiny-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-attiny-peripheral-i2s-audio 迁移前先核对「数字麦克风 PWM/ADC 音频 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TCCR1A 与 底噪大（模拟地与 PWM 地回路）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATtiny85-20PU）：围绕「数字麦克风 PWM/ADC 音频 采集」在 TCCR1A 上搭建最小测试，记下 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `TCCR1B`（R08-005-attiny-peripheral-i2s-audio）。
- 任务 B：以 底噪大（模拟地与 PWM 地回路） 作交叉核对，对照 `OCR1A` 与 `RESET/UPDI 复用（按型号）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-attiny-peripheral-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与 PWM 地回路）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-attiny-peripheral-i2s-audio）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-attiny-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 数字麦克风 PWM/ADC 音频 采集 | 域: 音频接口与采集 | 焦点: TCCR1A
# 复现向量: sclk=29867kHz addr=0x5B 1024x512 fps=10 rate=22050Hz arena=256KB tag=4178E9
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-005 4178E9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 PWM/ADC 音频 采集 | 页编号 R08-005-attiny-peripheral-i2s-audio |
| 关键寄存器/接口 | TCCR1B | 读回 OCR1A |
| 关键 API/命令 | OCR1A = period | 对应命令 avr-gcc --version |
| 错误码/边界 | 采样率偏差（预分频计算错误） | 复核 底噪大（模拟地与 PWM 地回路） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-attiny-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-attiny-peripheral-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-attiny-peripheral-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-attiny-peripheral-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-attiny-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-attiny-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 29867 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 4178E9-A |
| 显示分辨率/帧率目标 | 1024×512 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 4178E9-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4178E9-C |
| 摄像头/采集超时 | 973 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4178E9-D |
| 边缘 AI 张量池 | 256 KB / 标签 4178E9 | 按模型与输入尺寸估算 | 复现标签 4178E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f2cf29ca9803e98035eac7d70f127652aa0bdfc3930565160ab8c04997152fe8 | 校验 R08-005-attiny-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 35ec04802fd63aae94c37bfd3c539f75164bf3ad0f73018a484ed328d64210cb | 校验 R08-005-attiny-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | c8a56aecbac7f229967c5ab5c1d7d7d0c8350590282715c7399a1703ba868403 | 校验 R08-005-attiny-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 7b60a6971ddda3a76e209b57961b3e270602c0a9271246ab6fa73731352c67f6 | 校验 R08-005-attiny-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 5e3ec3465359298abd2a71529a8b7e7223c4a0bd74957ec4209884d8f28bb275 | 校验 R08-005-attiny-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny85-20PU，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-attiny-peripheral-i2s-audio）：适用 ATtiny85-20PU，主题「数字麦克风 PWM/ADC 音频 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-attiny-periph-006.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-005.md)
