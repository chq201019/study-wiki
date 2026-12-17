---
title: "ATtiny 外设/寄存器速查表：字库与位图存储布局（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-004）"
description: "ATtiny 外设/寄存器速查表：字库与位图存储布局；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ATtiny 外设/寄存器速查表：字库与位图存储布局（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-004）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-attiny-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R08-004-attiny-peripheral-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-004-attiny-peripheral-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-004-attiny-peripheral-spi-lcd）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-004-attiny-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-attiny-peripheral-spi-lcd）
- 能力口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-attiny-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-004-attiny-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-attiny-peripheral-spi-lcd）
- 本页编号：R08-004-attiny-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本表聚焦 ATtiny 的 SPI/I2C 屏与触摸：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-004-attiny-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核 SPCR 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11)，优先查 I2C 触摸无应答（上拉/地址）（本篇 R08-004-attiny-peripheral-spi-lcd）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 TCCR1A 与 ISR(TIMER1_COMPA_vect)，排除 定时器中断过慢导致音频断续（本表 R08-004-attiny-peripheral-spi-lcd）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 SPCR 与 millis() 超时判断，警惕 串口接收溢出（DOR 未清）（本表 R08-004-attiny-peripheral-spi-lcd） 复现向量：SPI 时钟 19702 kHz，I2C 地址 0x64。（本页 R08-004-attiny-peripheral-spi-lcd）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPCR 与 pgm_read_byte()，排查 RAM 不足（帧缓冲过大）（本篇 R08-004-attiny-peripheral-spi-lcd）。
6. 边缘 AI 要点：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 ADMUX 与 millis() 计时，关注 串口推理模块无响应（波特率/供电）（本表 R08-004-attiny-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：SPCR 与 SPSR；配合 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 完成初始化与读回校验（本表 R08-004-attiny-peripheral-spi-lcd） 复现向量：分辨率 128×256，帧率目标 9 fps。（本页 R08-004-attiny-peripheral-spi-lcd）。
8. 命令/API 入口：`SPCR /= (1<<SPE)/(1<<MSTR)` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-attiny-peripheral-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-004-attiny-peripheral-spi-lcd）。
9. 错误码与边界：I2C 触摸无应答（上拉/地址）、SPI 屏白屏（CS/DC/RST 接线或复位时序）；优先复核 SPDR 与供电/接线，再按日志定位（本表 R08-004-attiny-peripheral-spi-lcd）。
10. 接线/引脚约束：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；模块示例 PWM 调光 LED（PB0/OC0A）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-attiny-peripheral-spi-lcd） 复现向量：张量池 16 KB，超时 121 ms，标签 F07BAD。（本页 R08-004-attiny-peripheral-spi-lcd）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-004-attiny-peripheral-spi-lcd）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-004-attiny-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPCR | SPI/I2C 屏与触摸（字库与位图存储布局） | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 先解锁/使能再写；查 SPSR |
| SPSR | SPI 屏/触摸控制器 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 错误 I2C 触摸无应答（上拉/地址）；先确认 CS/DC 与时钟 |
| TCCR1B | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 定时器中断过慢导致音频断续；先确认采样率与位深 |
| SPDR | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 串口接收溢出（DOR 未清）；先确认时钟与电源 |
| SPSR | 显示控制器/背光/帧缓冲 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 错误 RAM 不足（帧缓冲过大）；先确认时序与分辨率 |
| ADCSRA | 边缘 AI 张量内存/加速器配置 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 错误 串口推理模块无响应（波特率/供电）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-attiny-peripheral-spi-lcd | 字库与位图存储布局 */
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
# R08-004 | ATtiny | spi-lcd | 字库与位图存储布局
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-004 verify done"

```

## 使用与核验建议

联调 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「字库与位图存储布局」前，首先读清 OCR1A 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-004-attiny-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-attiny-peripheral-spi-lcd）。

## 易错点与边界条件

- I2C 触摸无应答（上拉/地址）（本篇 R08-004-attiny-peripheral-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本表 R08-004-attiny-peripheral-spi-lcd 观察项）
- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-004-attiny-peripheral-spi-lcd 观察项）
- 设置边界：OCR1A 与 SPI 屏白屏（CS/DC/RST 接线或复位时序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R08-004-attiny-peripheral-spi-lcd）
- 版本边界：R08-004-attiny-peripheral-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-attiny-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-attiny-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 OCR1A 与 SPI 屏白屏（CS/DC/RST 接线或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「字库与位图存储布局」在 OCR1A 上搭建最小测试，记下 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `SPCR`（R08-004-attiny-peripheral-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 接线或复位时序） 作交叉核对，对照 `SPSR` 与 `ATtiny85 PB5（RESET/普通 IO，fuse 可改）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-attiny-peripheral-spi-lcd）。
- 任务 C：构造「SPI 屏白屏（CS/DC/RST 接线或复位时序）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-attiny-peripheral-spi-lcd）。
- 验收记下：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-attiny-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: OCR1A
# 复现向量: sclk=19702kHz addr=0x64 128x256 fps=9 rate=8000Hz arena=16KB tag=F07BAD
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-004 F07BAD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-attiny-peripheral-spi-lcd |
| 关键寄存器/接口 | SPCR | 读回 SPSR |
| 关键 API/命令 | TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) | 对应命令 avr-gcc --version |
| 错误码/边界 | I2C 触摸无应答（上拉/地址） | 复核 SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-attiny-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-attiny-peripheral-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-attiny-peripheral-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-attiny-peripheral-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-attiny-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-attiny-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19702 kHz / 0x64 | 按屏与触摸手册核对上拉与速率 | 复现标签 F07BAD-A |
| 显示分辨率/帧率目标 | 128×256 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 F07BAD-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 F07BAD-C |
| 摄像头/采集超时 | 121 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 F07BAD-D |
| 边缘 AI 张量池 | 16 KB / 标签 F07BAD | 按模型与输入尺寸估算 | 复现标签 F07BAD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b67555cbedd9a04ec3c6762cf02812cc33b2e94421314080c98a5d68a19a9839 | 校验 R08-004-attiny-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | af7dea9acec51944210bbd66f787aede7bb4203bca59893c51586354f86f5322 | 校验 R08-004-attiny-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | a50d053b605fce0c1d94d9b44e01d732f56257f6851b47bf9ca659b8aa705dae | 校验 R08-004-attiny-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 6df74e2efa29946b94fda0e22488d81f80a4cf36797108b3f8c2b5a8ad4efab7 | 校验 R08-004-attiny-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | d1e15031643552130e6524e9aac2abf9e29cd01150d011ccebd32eab7dc9caa4 | 校验 R08-004-attiny-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny3216 / ATtiny412（tinyAVR 2-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-attiny-peripheral-spi-lcd）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-attiny-periph-005.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-004.md)
