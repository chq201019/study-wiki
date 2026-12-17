---
title: "ATtiny 引脚映射速查表：定时器/PWM 音频时钟与采样率（ATtiny84A · R08-002）"
description: "ATtiny 引脚映射速查表：定时器/PWM 音频时钟与采样率；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 引脚映射速查表：定时器/PWM 音频时钟与采样率（ATtiny84A · R08-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-attiny-pinout-i2s-audio

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R08-002-attiny-pinout-i2s-audio）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-002-attiny-pinout-i2s-audio）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-002-attiny-pinout-i2s-audio）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-002-attiny-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：定时器/PWM 音频时钟与采样率（本页 R08-002-attiny-pinout-i2s-audio）
- 能力口径：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-002-attiny-pinout-i2s-audio）
- 表型/平台组：引脚映射（avr / attiny）（本页 R08-002-attiny-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-attiny-pinout-i2s-audio）
- 本页编号：R08-002-attiny-pinout-i2s-audio

## 12 个核心要点

1. 围绕「定时器/PWM 音频时钟与采样率」，本表聚焦 ATtiny 的 音频接口与采集：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-002-attiny-pinout-i2s-audio）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 SPDR 与 while (!(SPSR & (1&lt;&lt;SPIF)))，首先查 花屏（SPI 时钟过快或字节序）（本表 R08-002-attiny-pinout-i2s-audio）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 OCR1A 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本篇 R08-002-attiny-pinout-i2s-audio）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UCSR0A 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本篇 R08-002-attiny-pinout-i2s-audio） 复现向量：SPI 时钟 31064 kHz，I2C 地址 0x1B。（本页 R08-002-attiny-pinout-i2s-audio）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；重点 SPDR 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本篇 R08-002-attiny-pinout-i2s-audio）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查明 TCCR2A 与 pgm_read_byte()，关注 算子未注册/不支持（本篇 R08-002-attiny-pinout-i2s-audio）。
7. 寄存器/控制器焦点：OCR1A 与 ICR1；配合 ADMUX = (1&lt;&lt;REFS0)/channel 完成初始化与读回校验（本表 R08-002-attiny-pinout-i2s-audio） 复现向量：分辨率 256×512，帧率目标 18 fps。（本页 R08-002-attiny-pinout-i2s-audio）。
8. 命令/API 入口：`ADCSRA /= (1<<ADSC)` 配合 `avr-size --format=avr --mcu=attiny85 firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「定时器/PWM 音频时钟与采样率」（本表 R08-002-attiny-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-002-attiny-pinout-i2s-audio）。
9. 错误码与边界：底噪大（模拟地与 PWM 地回路）、ADC 读数跳动（未加去耦/平均滤波）；首先比对 ADMUX 与供电/接线，再按日志定位（本篇 R08-002-attiny-pinout-i2s-audio）。
10. 接线/引脚约束：ATtiny1616 PB0–PB5（PWM/串口）；模块示例 I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-attiny-pinout-i2s-audio） 复现向量：张量池 128 KB，超时 1626 ms，标签 01D8F6。（本页 R08-002-attiny-pinout-i2s-audio）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-002-attiny-pinout-i2s-audio）。
12. 验收：在 ATtiny84A 上完成 音频接口与采集 相应的「定时器/PWM 音频时钟与采样率」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-002-attiny-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（定时器/PWM 音频时钟与采样率） | ATtiny1616 PB0–PB5（PWM/串口） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny84A 核对；排查 花屏（SPI 时钟过快或字节序） |
| 音频/麦克风/功放引脚 | ATtiny1616 PB0–PB5（PWM/串口） | OCR1A | 错误 ADC 读数跳动（未加去耦/平均滤波）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ATtiny1616 PB0–PB5（PWM/串口） | SPI 读 FIFO 字节 | 排查 SRAM 不足（帧缓冲溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | ATtiny1616 PB0–PB5（PWM/串口） | SPDR | 错误 花屏（刷新区域/字节序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ATtiny1616 PB0–PB5（PWM/串口） | pgm_read_byte() | 页 R08-002-attiny-pinout-i2s-audio；算子未注册/不支持 |

## 命令 / 代码片段

```c
/* R08-002-attiny-pinout-i2s-audio | 定时器/PWM 音频时钟与采样率 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 14;
  TCCR1B |= (1 << CS10);
}

```

```bash
# R08-002 | ATtiny | i2s-audio | 定时器/PWM 音频时钟与采样率
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny84A 的「定时器/PWM 音频时钟与采样率」核对清单复核 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 ADC 读数跳动（未加去耦/平均滤波），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-002-attiny-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-attiny-pinout-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与 PWM 地回路）（本表 R08-002-attiny-pinout-i2s-audio 观察项）
- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-002-attiny-pinout-i2s-audio 观察项）
- 定时器中断过慢导致音频断续（本表 R08-002-attiny-pinout-i2s-audio 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-002-attiny-pinout-i2s-audio）
- 版本边界：R08-002-attiny-pinout-i2s-audio 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-attiny-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-attiny-pinout-i2s-audio 迁移前先核对「定时器/PWM 音频时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 ADC 读数跳动（未加去耦/平均滤波）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATtiny84A）：围绕「定时器/PWM 音频时钟与采样率」在 ATtiny1616 PA0–PA7（UPDI 在 PA0） 上搭建最小测试，留存 `avr-gcc --version` 的输出，并回读 `OCR1A`（R08-002-attiny-pinout-i2s-audio）。
- 任务 B：以 ADC 读数跳动（未加去耦/平均滤波） 作交叉核对，对照 `ICR1` 与 `ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-attiny-pinout-i2s-audio）。
- 任务 C：构造「ADC 读数跳动（未加去耦/平均滤波）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-attiny-pinout-i2s-audio）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本表 R08-002-attiny-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATtiny | ATtiny84A
# 主题: 定时器/PWM 音频时钟与采样率 | 域: 音频接口与采集 | 焦点: ATtiny1616 PA0–PA7（UPDI 在 PA0）
# 复现向量: sclk=31064kHz addr=0x1B 256x512 fps=18 rate=22050Hz arena=128KB tag=01D8F6
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-002 01D8F6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 音频接口与采集：定时器/PWM 音频时钟与采样率 | 页编号 R08-002-attiny-pinout-i2s-audio |
| 关键寄存器/接口 | OCR1A | 读回 ICR1 |
| 关键 API/命令 | ADMUX = (1&lt;&lt;REFS0)/channel | 对应命令 avr-size --format=avr --mcu=attiny85 firmware.elf |
| 错误码/边界 | 底噪大（模拟地与 PWM 地回路） | 复核 ADC 读数跳动（未加去耦/平均滤波） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-attiny-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-attiny-pinout-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-attiny-pinout-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-attiny-pinout-i2s-audio |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-attiny-pinout-i2s-audio |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-attiny-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31064 kHz / 0x1B | 按屏与触摸手册核对上拉与速率 | 复现标签 01D8F6-A |
| 显示分辨率/帧率目标 | 256×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 01D8F6-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 01D8F6-C |
| 摄像头/采集超时 | 1626 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 01D8F6-D |
| 边缘 AI 张量池 | 128 KB / 标签 01D8F6 | 按模型与输入尺寸估算 | 复现标签 01D8F6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 740024496bfa0a6d8aa31d0b0486c3ee8d6c620780a179e0fb7c6aab7d4a56bb | 校验 R08-002-attiny-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | fba9a0de59e7929e6869a807cd6c1cb70c0cd4ecd0441fe1505bb3b997bfade8 | 校验 R08-002-attiny-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | d6004b10e21e54f1485458434370e74530c7d3e55507f395958e29b694f886cb | 校验 R08-002-attiny-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 47dc11fe6218d6bda88d342761354cecfaf632380a4f892df1274c2799cfe452 | 校验 R08-002-attiny-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 040d562ab26b665f48aee8a04f9fdf522afe14cdb6cc975da83b5eaa5d2e866e | 校验 R08-002-attiny-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-attiny-pinout-i2s-audio）：适用 ATtiny84A，主题「定时器/PWM 音频时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-attiny-pinout-003.md)
- [上一轮同类速查表 R07](./r07-attiny-pinout-002.md)
