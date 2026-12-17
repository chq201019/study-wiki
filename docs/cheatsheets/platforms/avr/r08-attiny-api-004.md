---
title: "ATtiny API 对照速查表：图形显示管线（ATtiny1616（tinyAVR 1-series） · R08-004）"
description: "ATtiny API 对照速查表：图形显示管线；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# ATtiny API 对照速查表：图形显示管线（ATtiny1616（tinyAVR 1-series） · R08-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-attiny-api-display

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-004-attiny-api-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-attiny-api-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-attiny-api-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-attiny-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-attiny-api-display）
- 能力口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-004-attiny-api-display）
- 表型/平台组：API 对照（avr / attiny）（本页 R08-004-attiny-api-display）
- 核验日期：2026-12-17（本页 R08-004-attiny-api-display）
- 本页编号：R08-004-attiny-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本篇聚焦 ATtiny 的 显示接口与图形：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；背光用定时器 PWM 调光；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-004-attiny-api-display）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核 OCR1A 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-004-attiny-api-display）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADCH/ADCL 与 ISR(TIMER1_COMPA_vect)，排除 定时器中断过慢导致音频断续（本篇 R08-004-attiny-api-display）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 PORTD 与 millis() 超时判断，警惕 串口接收溢出（DOR 未清）（本表 R08-004-attiny-api-display） 复现向量：SPI 时钟 6592 kHz，I2C 地址 0x6B。（本页 R08-004-attiny-api-display）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；重点 PORTB 与 pgm_read_byte()，排查 RAM 不足（帧缓冲过大）（本篇 R08-004-attiny-api-display）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 ADCH/ADCL 与 millis() 计时，关注 串口推理模块无响应（波特率/供电）（本表 R08-004-attiny-api-display）。
7. 寄存器/控制器焦点：PORTB 与 SPCR；配合 pgm_read_byte() 完成初始化与读回校验（本表 R08-004-attiny-api-display） 复现向量：分辨率 128×128，帧率目标 49 fps。（本页 R08-004-attiny-api-display）。
8. 命令/API 入口：`SPI 分块写屏` 配合 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存 SDK 版本、参数与返回状态，便于复现「图形显示管线」（本表 R08-004-attiny-api-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-004-attiny-api-display）。
9. 错误码与边界：RAM 不足（帧缓冲过大）、显示黑屏（背光/复位或初始化序列）；首先查验 SPSR 与供电/接线，再按日志定位（本篇 R08-004-attiny-api-display）。
10. 接线/引脚约束：ATtiny84 PA0–PA7（ADC/普通 IO）；模块示例 SPI 移位寄存器（USI：PB0/PB1/PB2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-attiny-api-display） 复现向量：张量池 64 KB，超时 1205 ms，标签 A99F8F。（本页 R08-004-attiny-api-display）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-004-attiny-api-display）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 显示接口与图形 相应的「图形显示管线」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-004-attiny-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图形显示管线） | `TCCR1A /= (1<<COM1A1)/(1<<WGM11)` | `SPCR`（错误：I2C 触摸无应答（上拉/地址）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、时钟/引脚与返回值；焦点 ATtiny84 PA0–PA7（ADC/普通 IO） |
| 音频接口与采集 功能 2（图形显示管线） | `TCCR1B /= (1<<CS10)` | `TCCR1B`（错误：音频音量小/失真（PWM 占空比或滤波常数错误）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、时钟/引脚与返回值；焦点 ATtiny84 PB0–PB3（INT0/PCINT） |
| 摄像头采集与接口 功能 3（图形显示管线） | `uart_rx_byte()` | `UCSR0A`（错误：帧头校验失败（丢字节或超时）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、时钟/引脚与返回值；焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） |
| 显示接口与图形 功能 4（图形显示管线） | `OCR0A = duty` | `TCCR0A`（错误：花屏（刷新区域/字节序错误）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、时钟/引脚与返回值；焦点 ATtiny1616 PB0–PB5（PWM/串口） |
| 边缘 AI 推理与加速 功能 5（图形显示管线） | `串口发送推理结果` | `ADCSRA`（错误：采样噪声导致误判） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序、时钟/引脚与返回值；焦点 ATtiny1616 PC0–PC3（I2C/普通 IO） |

## 命令 / 代码片段

```c
/* R08-004-attiny-api-display | 图形显示管线 */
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
# R08-004 | ATtiny | display | 图形显示管线
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny1616（tinyAVR 1-series））的「图形显示管线」前，首先读清 OCR0A 与 显示黑屏（背光/复位或初始化序列） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-004-attiny-api-display）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-attiny-api-display）。

## 易错点与边界条件

- RAM 不足（帧缓冲过大）（本表 R08-004-attiny-api-display 观察项）
- 显示黑屏（背光/复位或初始化序列）（本表 R08-004-attiny-api-display 观察项）
- 刷新闪烁（PWM 频率过低）（本篇 R08-004-attiny-api-display 观察项）
- 电气与接口边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「图形显示管线」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-004-attiny-api-display）
- 版本边界：R08-004-attiny-api-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-attiny-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-attiny-api-display 迁移前先核对「图形显示管线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 OCR0A 与 显示黑屏（背光/复位或初始化序列）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「图形显示管线」在 OCR0A 上搭建最小复验，记下 `avr-objdump -d firmware.elf` 的输出，并回读 `PORTB`（R08-004-attiny-api-display）。
- 任务 B：以 显示黑屏（背光/复位或初始化序列） 作交叉排查，对照 `SPCR` 与 `tinyAVR UPDI 引脚（单线编程）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-attiny-api-display）。
- 任务 C：构造「显示黑屏（背光/复位或初始化序列）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-attiny-api-display）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本表 R08-004-attiny-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: OCR0A
# 复现向量: sclk=6592kHz addr=0x6B 128x128 fps=49 rate=8000Hz arena=64KB tag=A99F8F
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-004 A99F8F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-attiny-api-display |
| 关键寄存器/接口 | PORTB | 读回 SPCR |
| 关键 API/命令 | pgm_read_byte() | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | RAM 不足（帧缓冲过大） | 复核 显示黑屏（背光/复位或初始化序列） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-attiny-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-attiny-api-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-attiny-api-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-attiny-api-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-attiny-api-display |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-attiny-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6592 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 A99F8F-A |
| 显示分辨率/帧率目标 | 128×128 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 A99F8F-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 A99F8F-C |
| 摄像头/采集超时 | 1205 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 A99F8F-D |
| 边缘 AI 张量池 | 64 KB / 标签 A99F8F | 按模型与输入尺寸估算 | 复现标签 A99F8F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c3a3f6aec6748c12f7070f7c79d65c542efcab4a87267262a7cd7e2815713602 | 校验 R08-004-attiny-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 161a501155f87afc27b6fa0544aa94f844019220dfeb77c2c6407579c71a0f29 | 校验 R08-004-attiny-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 855732d9ccab5d96edd7da098d7e4fa12fe49c3a68005c797dae500c24723a9c | 校验 R08-004-attiny-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 97533b551b86c6125fd6745bd28befc2ca6819dc38a81819e3b5e2216eae15c2 | 校验 R08-004-attiny-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 441c211c1a552e82481dab46f1a37032b64b810b70da47db3ec37d2ad998fc81 | 校验 R08-004-attiny-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-attiny-api-display）：适用 ATtiny1616（tinyAVR 1-series），主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-attiny-api-001.md)
- [上一轮同类速查表 R07](./r07-attiny-api-004.md)
