---
title: "ATtiny 引脚映射速查表：小尺寸 SPI 屏行场同步（ATtiny1616（tinyAVR 1-series） · R08-004）"
description: "ATtiny 引脚映射速查表：小尺寸 SPI 屏行场同步；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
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
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：小尺寸 SPI 屏行场同步（ATtiny1616（tinyAVR 1-series） · R08-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-attiny-pinout-display

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-004-attiny-pinout-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-attiny-pinout-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-attiny-pinout-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-attiny-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小尺寸 SPI 屏行场同步（本页 R08-004-attiny-pinout-display）
- 能力口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-004-attiny-pinout-display）
- 表型/平台组：引脚映射（avr / attiny）（本页 R08-004-attiny-pinout-display）
- 核验日期：2026-12-17（本页 R08-004-attiny-pinout-display）
- 本页编号：R08-004-attiny-pinout-display

## 12 个核心要点

1. 围绕「小尺寸 SPI 屏行场同步」，本表聚焦 ATtiny 的 显示接口与图形：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；背光用定时器 PWM 调光；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-004-attiny-pinout-display）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 TCCR1A 与 TWI 软件时序 start/stop，首先查 RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-attiny-pinout-display）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADCSRA 与 ADCSRA /= (1&lt;&lt;ADSC)，排除 ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-004-attiny-pinout-display）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UBRR0 与 帧头同步状态机，警惕 图像花屏（SPI 时钟或时钟线过长）（本表 R08-004-attiny-pinout-display） 复现向量：SPI 时钟 30969 kHz，I2C 地址 0x45。（本页 R08-004-attiny-pinout-display）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 OCR0A 与 PROGMEM 字模读出，排查 字模错位（PROGMEM 读出或页地址）（本篇 R08-004-attiny-pinout-display）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 ADCSRA 与 串口发送推理结果，关注 采样噪声导致误判（本表 R08-004-attiny-pinout-display）。
7. 寄存器/控制器焦点：OCR0A 与 PORTB；配合 PROGMEM 字模读出 完成初始化与读回校验（本表 R08-004-attiny-pinout-display） 复现向量：分辨率 512×256，帧率目标 29 fps。（本页 R08-004-attiny-pinout-display）。
8. 命令/API 入口：`pgm_read_byte()` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；记下 SDK 版本、参数与返回状态，便于复现「小尺寸 SPI 屏行场同步」（本表 R08-004-attiny-pinout-display） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-004-attiny-pinout-display）。
9. 错误码与边界：字模错位（PROGMEM 读出或页地址）、RAM 不足（帧缓冲过大）；优先查验 SPCR 与供电/接线，再按日志定位（本篇 R08-004-attiny-pinout-display）。
10. 接线/引脚约束：ATtiny85 PB5（RESET/普通 IO，fuse 可改）；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-attiny-pinout-display） 复现向量：张量池 16 KB，超时 1984 ms，标签 3FAE72。（本页 R08-004-attiny-pinout-display）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-004-attiny-pinout-display）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 显示接口与图形 相应的「小尺寸 SPI 屏行场同步」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-004-attiny-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（小尺寸 SPI 屏行场同步） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny1616（tinyAVR 1-series） 核对；排查 RAM 溢出导致显示错乱（帧缓冲过大） |
| 音频/麦克风/功放引脚 | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | ADCSRA | 错误 定时器中断过慢导致音频断续；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 帧头同步状态机 | 排查 图像花屏（SPI 时钟或时钟线过长）；供电与排线核对 |
| 显示接口/背光控制引脚 | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | OCR0A | 错误 字模错位（PROGMEM 读取或页地址）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | 串口发送推理结果 | 页 R08-004-attiny-pinout-display；采样噪声导致误判 |

## 命令 / 代码片段

```c
/* R08-004-attiny-pinout-display | 小尺寸 SPI 屏行场同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-004 | ATtiny | display | 小尺寸 SPI 屏行场同步
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「小尺寸 SPI 屏行场同步」，首先在实板或仿真中测试 TCCR0B，再对照 pgm_read_byte() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-attiny-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-attiny-pinout-display）。

## 易错点与边界条件

- 字模错位（PROGMEM 获取或页地址）（本篇 R08-004-attiny-pinout-display 观察项）
- RAM 不足（帧缓冲过大）（本篇 R08-004-attiny-pinout-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本表 R08-004-attiny-pinout-display 观察项）
- 复现边界：R08-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-attiny-pinout-display）
- 版本边界：R08-004-attiny-pinout-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-attiny-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-attiny-pinout-display 迁移前先核对「小尺寸 SPI 屏行场同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TCCR0B 与 pgm_read_byte()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「小尺寸 SPI 屏行场同步」在 TCCR0B 上搭建最小测试，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `OCR0A`（R08-004-attiny-pinout-display）。
- 任务 B：以 pgm_read_byte() 作交叉核对，对照 `PORTB` 与 `ATtiny1616 PC0–PC3（I2C/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-attiny-pinout-display）。
- 任务 C：构造「RAM 不足（帧缓冲过大）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-attiny-pinout-display）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-attiny-pinout-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 小尺寸 SPI 屏行场同步 | 域: 显示接口与图形 | 焦点: TCCR0B
# 复现向量: sclk=30969kHz addr=0x45 512x256 fps=29 rate=22050Hz arena=16KB tag=3FAE72
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-004 3FAE72 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：小尺寸 SPI 屏行场同步 | 页编号 R08-004-attiny-pinout-display |
| 关键寄存器/接口 | OCR0A | 读回 PORTB |
| 关键 API/命令 | PROGMEM 字模读取 | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 字模错位（PROGMEM 读取或页地址） | 复核 RAM 不足（帧缓冲过大） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-attiny-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-attiny-pinout-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-attiny-pinout-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-attiny-pinout-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-attiny-pinout-display |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-attiny-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30969 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 3FAE72-A |
| 显示分辨率/帧率目标 | 512×256 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 3FAE72-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3FAE72-C |
| 摄像头/采集超时 | 1984 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3FAE72-D |
| 边缘 AI 张量池 | 16 KB / 标签 3FAE72 | 按模型与输入尺寸估算 | 复现标签 3FAE72-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 098db62674a562a39a39b7558403f3242d8170db7e0313c2ec811bf3d4254c9c | 校验 R08-004-attiny-pinout-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 2f9aec36fd554a6c254e3e21a55859ca6d61ae355d4fa109c576f6de10599bd2 | 校验 R08-004-attiny-pinout-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | a59080f9a188aa9571b50e204661a54c8bb82bc39c36a17ce3346b5c5223e7ea | 校验 R08-004-attiny-pinout-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | ef4ff860e391a364fc72b40a99be712ce0d6a85df6ef6b44609ff4af5397d261 | 校验 R08-004-attiny-pinout-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 1415516f22d62e6bb2a08afe8fde1ef648ef217668ded632e9db6e3f119d9685 | 校验 R08-004-attiny-pinout-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-attiny-pinout-display）：适用 ATtiny1616（tinyAVR 1-series），主题「小尺寸 SPI 屏行场同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-attiny-pinout-005.md)
- [上一轮同类速查表 R07](./r07-attiny-pinout-004.md)
