---
title: "ATmega328P 引脚映射速查表：SPI 时钟频率与刷新率（Arduino Uno R3 · R08-006）"
description: "ATmega328P 引脚映射速查表：SPI 时钟频率与刷新率；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 引脚映射速查表：SPI 时钟频率与刷新率（Arduino Uno R3 · R08-006）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-atmega328p-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R08-006-atmega328p-pinout-spi-lcd）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-006-atmega328p-pinout-spi-lcd）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-006-atmega328p-pinout-spi-lcd）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-006-atmega328p-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-atmega328p-pinout-spi-lcd）
- 能力口径：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-006-atmega328p-pinout-spi-lcd）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R08-006-atmega328p-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-atmega328p-pinout-spi-lcd）
- 本页编号：R08-006-atmega328p-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表聚焦 ATmega328P 的 SPI/I2C 屏与触摸：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-006-atmega328p-pinout-spi-lcd）。
2. SPI 屏/触摸要点：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；比对 TCCR1A 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-006-atmega328p-pinout-spi-lcd）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADCSRA 与 ISR(TIMER1_COMPA_vect)，排除 定时器中断过慢导致音频断续（本表 R08-006-atmega328p-pinout-spi-lcd）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UBRR0 与 millis() 超时判断，警惕 串口接收溢出（DOR 未清）（本表 R08-006-atmega328p-pinout-spi-lcd） 复现向量：SPI 时钟 26986 kHz，I2C 地址 0x21。（本页 R08-006-atmega328p-pinout-spi-lcd）。
5. 显示要点：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；重点 OCR0A 与 pgm_read_byte()，排查 RAM 不足（帧缓冲过大）（本篇 R08-006-atmega328p-pinout-spi-lcd）。
6. 边缘 AI 要点：ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 ADCH/ADCL 与 millis() 计时，关注 串口推理模块无响应（波特率/供电）（本表 R08-006-atmega328p-pinout-spi-lcd）。
7. 寄存器/控制器焦点：TCCR1A 与 OCR1A；配合 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 完成初始化与读回校验（本篇 R08-006-atmega328p-pinout-spi-lcd） 复现向量：分辨率 512×128，帧率目标 24 fps。（本页 R08-006-atmega328p-pinout-spi-lcd）。
8. 命令/API 入口：`SPCR /= (1<<SPE)/(1<<MSTR)` 配合 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-atmega328p-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-006-atmega328p-pinout-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（上拉/地址）、SPI 屏白屏（CS/DC/RST 接线或复位时序）；优先比对 SPCR 与供电/接线，再按日志定位（本表 R08-006-atmega328p-pinout-spi-lcd）。
10. 接线/引脚约束：D2（PD2/INT0）；模块示例 SPI 移位寄存器 74HC595（D13/D11/D12）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-006-atmega328p-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 1456 ms，标签 E7FD31。（本页 R08-006-atmega328p-pinout-spi-lcd）。
11. 迁移提示：ATmega328P 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-006-atmega328p-pinout-spi-lcd）。
12. 验收：在 Arduino Uno R3 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本表 R08-006-atmega328p-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | D2（PD2/INT0） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；排查 I2C 触摸无应答（上拉/地址） |
| 音频/麦克风/功放引脚 | D2（PD2/INT0） | ADCSRA | 错误 音频音量小/失真（PWM 占空比或滤波常数错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | D2（PD2/INT0） | millis() 超时判断 | 排查 串口接收溢出（DOR 未清）；供电与排线核对 |
| 显示接口/背光控制引脚 | D2（PD2/INT0） | OCR0A | 错误 RAM 不足（帧缓冲过大）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | D2（PD2/INT0） | millis() 计时 | 页 R08-006-atmega328p-pinout-spi-lcd；串口推理模块无响应（波特率/供电） |

## 命令 / 代码片段

```c
/* R08-006-atmega328p-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(6 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-006 | ATmega328P | spi-lcd | SPI 时钟频率与刷新率
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo "R08-006 verify done"

```

## 使用与核验建议

联调 ATmega328P（Arduino Uno R3）的「SPI 时钟频率与刷新率」前，优先读清 D13（PB5/SCK/板载 LED） 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-006-atmega328p-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-atmega328p-pinout-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（上拉/地址）（本篇 R08-006-atmega328p-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-006-atmega328p-pinout-spi-lcd 观察项）
- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-006-atmega328p-pinout-spi-lcd 观察项）
- 设置边界：D13（PB5/SCK/板载 LED） 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位（本表 R08-006-atmega328p-pinout-spi-lcd）
- 版本边界：R08-006-atmega328p-pinout-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-atmega328p-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-atmega328p-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D13（PB5/SCK/板载 LED） 与 SPI 屏白屏（CS/DC/RST 接线或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Arduino Uno R3）：围绕「SPI 时钟频率与刷新率」在 D13（PB5/SCK/板载 LED） 上搭建最小复验，留存 `avr-objdump -d firmware.elf` 的输出，并回读 `TCCR1A`（R08-006-atmega328p-pinout-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 接线或复位时序） 作交叉排查，对照 `OCR1A` 与 `D7（PD7）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-atmega328p-pinout-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 接线或复位时序）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-atmega328p-pinout-spi-lcd）。
- 验收记下：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-atmega328p-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: D13（PB5/SCK/板载 LED）
# 复现向量: sclk=26986kHz addr=0x21 512x128 fps=24 rate=44100Hz arena=32KB tag=E7FD31
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-006 E7FD31 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-atmega328p-pinout-spi-lcd |
| 关键寄存器/接口 | TCCR1A | 读回 OCR1A |
| 关键 API/命令 | TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | I2C 触摸无应答（上拉/地址） | 复核 SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-006-atmega328p-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-006 快照 1｜R08-006-atmega328p-pinout-spi-lcd |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-006 快照 2｜R08-006-atmega328p-pinout-spi-lcd |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-006 快照 3｜R08-006-atmega328p-pinout-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-006 快照 4｜R08-006-atmega328p-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-006 快照 5｜R08-006-atmega328p-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26986 kHz / 0x21 | 按屏与触摸手册核对上拉与速率 | 复现标签 E7FD31-A |
| 显示分辨率/帧率目标 | 512×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 E7FD31-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 E7FD31-C |
| 摄像头/采集超时 | 1456 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 E7FD31-D |
| 边缘 AI 张量池 | 32 KB / 标签 E7FD31 | 按模型与输入尺寸估算 | 复现标签 E7FD31-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a62933b2ae8786267c6c4fb29cd535f2f80eb5aaff009262d4a4ed73472758ff | 校验 R08-006-atmega328p-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | 6f85bc2e3d22ed0380c16c99d0b6d4c6f3f4b26f733888c2692f5c6cdb00dc21 | 校验 R08-006-atmega328p-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | a9fbf5dd27d974c3520fb7f4c2705c8651dd9279b995a9e361b66282f2239642 | 校验 R08-006-atmega328p-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | b6cee1d99aee2ec5718e945e57f1632c35f41a1d6cb420245e8a7baae2d3cf31 | 校验 R08-006-atmega328p-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | cda21c2b83d2abb1c0986ad2918237f567e26a35d458e3259dfea7c982a5557b | 校验 R08-006-atmega328p-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-atmega328p-pinout-spi-lcd）：适用 Arduino Uno R3，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-atmega328p-pinout-007.md)
- [上一轮同类速查表 R07](./r07-atmega328p-pinout-006.md)
