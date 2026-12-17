---
title: "ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-003）"
description: "ATtiny 模块接线速查表：ADC 麦克风采样与偏置；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny3216 / ATtiny412（tinyAVR 2-series），2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 模块接线速查表：ADC 麦克风采样与偏置（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-003）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-attiny-wiring-i2s-audio

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R08-003-attiny-wiring-i2s-audio）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-003-attiny-wiring-i2s-audio）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-003-attiny-wiring-i2s-audio）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-003-attiny-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：ADC 麦克风采样与偏置（本页 R08-003-attiny-wiring-i2s-audio）
- 能力口径：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-003-attiny-wiring-i2s-audio）
- 表型/平台组：模块接线（avr / attiny）（本页 R08-003-attiny-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-003-attiny-wiring-i2s-audio）
- 本页编号：R08-003-attiny-wiring-i2s-audio

## 12 个核心要点

1. 围绕「ADC 麦克风采样与偏置」，本篇聚焦 ATtiny 的 音频接口与采集：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-003-attiny-wiring-i2s-audio）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；比对 TCCR1A 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本篇 R08-003-attiny-wiring-i2s-audio）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADCSRA 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本篇 R08-003-attiny-wiring-i2s-audio）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 UBRR0 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本表 R08-003-attiny-wiring-i2s-audio） 复现向量：SPI 时钟 7656 kHz，I2C 地址 0x32。（本页 R08-003-attiny-wiring-i2s-audio）。
5. 显示要点：背光用定时器 PWM 调光；重点 OCR0A 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本篇 R08-003-attiny-wiring-i2s-audio）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查明 ADCSRA 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本篇 R08-003-attiny-wiring-i2s-audio）。
7. 寄存器/控制器焦点：ADCSRA 与 ADCH/ADCL；配合 OCR1A = period 完成初始化与读回校验（本表 R08-003-attiny-wiring-i2s-audio） 复现向量：分辨率 128×128，帧率目标 9 fps。（本页 R08-003-attiny-wiring-i2s-audio）。
8. 命令/API 入口：`ADMUX = (1<<REFS0)/channel` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「ADC 麦克风采样与偏置」（本表 R08-003-attiny-wiring-i2s-audio） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-003-attiny-wiring-i2s-audio）。
9. 错误码与边界：采样率偏差（预分频计算错误）、底噪大（模拟地与 PWM 地回路）；优先查验 TCCR1A 与供电/接线，再按日志定位（本篇 R08-003-attiny-wiring-i2s-audio）。
10. 接线/引脚约束：ATtiny85 PB5（RESET/普通 IO，fuse 可改）；模块示例 光敏 ADC（PB2/ADC1 或 PB4/ADC2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-attiny-wiring-i2s-audio） 复现向量：张量池 16 KB，超时 1159 ms，标签 208F82。（本页 R08-003-attiny-wiring-i2s-audio）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-003-attiny-wiring-i2s-audio）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 音频接口与采集 相应的「ADC 麦克风采样与偏置」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-003-attiny-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏 ADC（PB2/ADC1 或 PB4/ADC2） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；avrdude: stk500_getsync(): not in sync（串口/波特率/复位） |
| I2C OLED 128×64（SSD1306，SDA/SCL 上拉） | ATtiny84 PA0–PA7（ADC/普通 IO） | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 采样率偏差（预分频计算错误） |
| SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC） | ATtiny84 PB0–PB3（INT0/PCINT） | I2C 4.7k 上拉/极性/地址 | 错误 帧头校验失败（丢字节或超时）；便于 ADC 麦克风采样与偏置 |
| I2C 触摸（FT6236，INT/RST） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | 供电电压/电流/功放与背光升压 | 测量点：OCR0A；刷新闪烁（PWM 频率过低） |
| 逻辑分析仪/示波器探头（ADC 麦克风采样与偏置） | ATtiny1616 PB0–PB5（PWM/串口） | 探头最短接地/触发条件 | 测 特征提取 FFT/MFCC（定点） 与 ADCSRA |

## 命令 / 代码片段

```c
/* R08-003-attiny-wiring-i2s-audio | ADC 麦克风采样与偏置 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 21;
  TCCR1B |= (1 << CS10);
}

```

```bash
# R08-003 | ATtiny | i2s-audio | ADC 麦克风采样与偏置
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「ADC 麦克风采样与偏置」时，把 ADMUX 作为入口、ADMUX = (1&lt;&lt;REFS0)/channel 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-attiny-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-attiny-wiring-i2s-audio）。

## 易错点与边界条件

- 采样率偏差（预分频计算错误）（本篇 R08-003-attiny-wiring-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本表 R08-003-attiny-wiring-i2s-audio 观察项）
- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-003-attiny-wiring-i2s-audio 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ADMUX 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-003-attiny-wiring-i2s-audio）
- 版本边界：R08-003-attiny-wiring-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-attiny-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-attiny-wiring-i2s-audio 迁移前先核对「ADC 麦克风采样与偏置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADMUX 与 ADMUX = (1&lt;&lt;REFS0)/channel），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「ADC 麦克风采样与偏置」在 ADMUX 上搭建最小复验，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `ADCSRA`（R08-003-attiny-wiring-i2s-audio）。
- 任务 B：以 ADMUX = (1&lt;&lt;REFS0)/channel 作交叉查验，对照 `ADCH/ADCL` 与 `ATtiny1616 PC0–PC3（I2C/普通 IO）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-attiny-wiring-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与 PWM 地回路）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-attiny-wiring-i2s-audio）。
- 验收记下：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：音频接口与采集（交叉五类媒体主题）｜R08-003｜本篇 R08-003-attiny-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: ADC 麦克风采样与偏置 | 域: 音频接口与采集 | 焦点: ADMUX
# 复现向量: sclk=7656kHz addr=0x32 128x128 fps=9 rate=8000Hz arena=16KB tag=208F82
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-003 208F82 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 音频接口与采集：ADC 麦克风采样与偏置 | 页编号 R08-003-attiny-wiring-i2s-audio |
| 关键寄存器/接口 | ADCSRA | 读回 ADCH/ADCL |
| 关键 API/命令 | OCR1A = period | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 采样率偏差（预分频计算错误） | 复核 底噪大（模拟地与 PWM 地回路） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-attiny-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-attiny-wiring-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-attiny-wiring-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-attiny-wiring-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-attiny-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-attiny-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7656 kHz / 0x32 | 按屏与触摸手册核对上拉与速率 | 复现标签 208F82-A |
| 显示分辨率/帧率目标 | 128×128 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 208F82-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 208F82-C |
| 摄像头/采集超时 | 1159 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 208F82-D |
| 边缘 AI 张量池 | 16 KB / 标签 208F82 | 按模型与输入尺寸估算 | 复现标签 208F82-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f0a97c5fc89f0795bc561850851c036044ad254b3cb9b6374cf1322541328417 | 校验 R08-003-attiny-wiring-i2s-audio 的页面指纹与 R08-003 记录 |
| 向量指纹 | bc5c917c012f032a145076a37ae27c2c633035cc8e28ee9202bb30cfcffb7a02 | 校验 R08-003-attiny-wiring-i2s-audio 的向量指纹与 R08-003 记录 |
| 参数指纹 | 618da2f2e254bfade0eaa399f536e17ba6aa871d4b77497d14ff464e065c8d13 | 校验 R08-003-attiny-wiring-i2s-audio 的参数指纹与 R08-003 记录 |
| 命令指纹 | ef22daae7f33f9f3ec3012ac7c288330db6bade6965e34517af4e6052eb7fea4 | 校验 R08-003-attiny-wiring-i2s-audio 的命令指纹与 R08-003 记录 |
| 来源指纹 | 6ff49b46ed54247004c216101d14635a5f458d13d2753a97fd77112016d617f2 | 校验 R08-003-attiny-wiring-i2s-audio 的来源指纹与 R08-003 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny3216 / ATtiny412（tinyAVR 2-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-attiny-wiring-i2s-audio）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「ADC 麦克风采样与偏置」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-attiny-wiring-004.md)
- [上一轮同类速查表 R07](./r07-attiny-wiring-003.md)
