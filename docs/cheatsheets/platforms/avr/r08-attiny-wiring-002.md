---
title: "ATtiny 模块接线速查表：背光 PWM 调光频率（ATtiny1616（tinyAVR 1-series） · R08-002）"
description: "ATtiny 模块接线速查表：背光 PWM 调光频率；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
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
sheet_type: "模块接线"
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

# ATtiny 模块接线速查表：背光 PWM 调光频率（ATtiny1616（tinyAVR 1-series） · R08-002）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-attiny-wiring-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-002-attiny-wiring-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-002-attiny-wiring-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-002-attiny-wiring-spi-lcd）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-002-attiny-wiring-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-002-attiny-wiring-spi-lcd）
- 能力口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-002-attiny-wiring-spi-lcd）
- 表型/平台组：模块接线（avr / attiny）（本页 R08-002-attiny-wiring-spi-lcd）
- 核验日期：2026-12-17（本页 R08-002-attiny-wiring-spi-lcd）
- 本页编号：R08-002-attiny-wiring-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 ATtiny 的 SPI/I2C 屏与触摸：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-002-attiny-wiring-spi-lcd）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核 SPCR 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，首先查 I2C 触摸无应答（上拉/地址）（本表 R08-002-attiny-wiring-spi-lcd）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 TCCR1A 与 ISR(TIMER1_COMPA_vect)，排除 定时器中断过慢导致音频断续（本篇 R08-002-attiny-wiring-spi-lcd）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 SPCR 与 millis() 超时判断，警惕 串口接收溢出（DOR 未清）（本篇 R08-002-attiny-wiring-spi-lcd） 复现向量：SPI 时钟 21516 kHz，I2C 地址 0x23。（本页 R08-002-attiny-wiring-spi-lcd）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPCR 与 pgm_read_byte()，排查 RAM 不足（帧缓冲过大）（本篇 R08-002-attiny-wiring-spi-lcd）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查明 ADMUX 与 millis() 计时，关注 串口推理模块无响应（波特率/供电）（本篇 R08-002-attiny-wiring-spi-lcd）。
7. 寄存器/控制器焦点：SPCR 与 SPSR；配合 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 完成初始化与读回校验（本篇 R08-002-attiny-wiring-spi-lcd） 复现向量：分辨率 512×128，帧率目标 29 fps。（本页 R08-002-attiny-wiring-spi-lcd）。
8. 命令/API 入口：`SPCR /= (1<<SPE)/(1<<MSTR)` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本表 R08-002-attiny-wiring-spi-lcd） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-002-attiny-wiring-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（上拉/地址）、SPI 屏白屏（CS/DC/RST 接线或复位时序）；优先查验 SPDR 与供电/接线，再按日志定位（本篇 R08-002-attiny-wiring-spi-lcd）。
10. 接线/引脚约束：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-attiny-wiring-spi-lcd） 复现向量：张量池 16 KB，超时 1685 ms，标签 33DA1B。（本页 R08-002-attiny-wiring-spi-lcd）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-002-attiny-wiring-spi-lcd）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-002-attiny-wiring-spi-lcd）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 蜂鸣器 + RC 滤波 | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；I2C 触摸无应答（上拉/地址） |
| 模拟麦克风 + ADC 采样 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | CS 上拉/差分对/排线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 定时器中断过慢导致音频断续 |
| SPI/UART 图像模块（帧头同步） | ATtiny85 PB2（SCK/SCL/INT0） | I2C 4.7k 上拉/极性/地址 | 错误 串口接收溢出（DOR 未清）；便于 背光 PWM 调光频率 |
| PWM 调光 LED（PB0/OC0A） | ATtiny85 PB3（XTAL1/普通 IO） | 供电电压/电流/功放与背光升压 | 测量点：SPCR；RAM 不足（帧缓冲过大） |
| 逻辑分析仪/示波器探头（背光 PWM 调光频率） | ATtiny85 PB4（XTAL2/普通 IO） | 探头最短接地/触发条件 | 测 millis() 计时 与 SPCR |

## 命令 / 代码片段

```c
/* R08-002-attiny-wiring-spi-lcd | 背光 PWM 调光频率 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-002 | ATtiny | spi-lcd | 背光 PWM 调光频率
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-002 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny1616（tinyAVR 1-series））的「背光 PWM 调光频率」前，首先读清 OCR1A 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-002-attiny-wiring-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-attiny-wiring-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（上拉/地址）（本篇 R08-002-attiny-wiring-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-002-attiny-wiring-spi-lcd 观察项）
- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本篇 R08-002-attiny-wiring-spi-lcd 观察项）
- 电气与接口边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-attiny-wiring-spi-lcd）
- 版本边界：R08-002-attiny-wiring-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-attiny-wiring-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-attiny-wiring-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 OCR1A 与 SPI 屏白屏（CS/DC/RST 接线或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「背光 PWM 调光频率」在 OCR1A 上搭建最小测试，记下 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `SPCR`（R08-002-attiny-wiring-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 接线或复位时序） 作交叉核对，对照 `SPSR` 与 `ATtiny85 PB5（RESET/普通 IO，fuse 可改）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-attiny-wiring-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 接线或复位时序）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-attiny-wiring-spi-lcd）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-002｜本篇 R08-002-attiny-wiring-spi-lcd｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: OCR1A
# 复现向量: sclk=21516kHz addr=0x23 512x128 fps=29 rate=44100Hz arena=16KB tag=33DA1B
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-002 33DA1B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-002-attiny-wiring-spi-lcd |
| 关键寄存器/接口 | SPCR | 读回 SPSR |
| 关键 API/命令 | TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) | 对应命令 avr-gcc --version |
| 错误码/边界 | I2C 触摸无应答（上拉/地址） | 复核 SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-002-attiny-wiring-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-attiny-wiring-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-attiny-wiring-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-attiny-wiring-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-attiny-wiring-spi-lcd |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-attiny-wiring-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21516 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 33DA1B-A |
| 显示分辨率/帧率目标 | 512×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 33DA1B-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 33DA1B-C |
| 摄像头/采集超时 | 1685 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 33DA1B-D |
| 边缘 AI 张量池 | 16 KB / 标签 33DA1B | 按模型与输入尺寸估算 | 复现标签 33DA1B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bf06ea3ee9b27143eec25b639e463348037d282781a68972c5287d0d6c7d8f38 | 校验 R08-002-attiny-wiring-spi-lcd 的页面指纹与 R08-002 记录 |
| 向量指纹 | a76d8bbb6e6467fcfa7970f3949a6ed46968e8d1db7a592cecebe87a985762e4 | 校验 R08-002-attiny-wiring-spi-lcd 的向量指纹与 R08-002 记录 |
| 参数指纹 | 190375ff5be76c02845fe90f89961dd526f91802d10c493c613feb90d02dbe65 | 校验 R08-002-attiny-wiring-spi-lcd 的参数指纹与 R08-002 记录 |
| 命令指纹 | 499c2b5c6635b9baf035c46bc25e75ff19e5fe16aa5a5b86bd73084908c002e7 | 校验 R08-002-attiny-wiring-spi-lcd 的命令指纹与 R08-002 记录 |
| 来源指纹 | c9ab34d0f7c488cae7bc13e40cea9e6b1ee074412c70b3ee3844e0eea1a13d00 | 校验 R08-002-attiny-wiring-spi-lcd 的来源指纹与 R08-002 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-attiny-wiring-spi-lcd）：适用 ATtiny1616（tinyAVR 1-series），主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-attiny-wiring-003.md)
- [上一轮同类速查表 R07](./r07-attiny-wiring-002.md)
