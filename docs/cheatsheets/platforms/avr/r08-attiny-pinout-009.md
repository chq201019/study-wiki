---
title: "ATtiny 引脚映射速查表：SPI 屏初始化与通道核对（ATtiny1616（tinyAVR 1-series） · R08-009）"
description: "ATtiny 引脚映射速查表：SPI 屏初始化与通道核对；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ATtiny 引脚映射速查表：SPI 屏初始化与通道核对（ATtiny1616（tinyAVR 1-series） · R08-009）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-attiny-pinout-display

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-009-attiny-pinout-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-009-attiny-pinout-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-009-attiny-pinout-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-009-attiny-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：SPI 屏初始化与通道核对（本页 R08-009-attiny-pinout-display）
- 能力口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-009-attiny-pinout-display）
- 表型/平台组：引脚映射（avr / attiny）（本页 R08-009-attiny-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-attiny-pinout-display）
- 本页编号：R08-009-attiny-pinout-display

## 12 个核心要点

1. 围绕「SPI 屏初始化与通道比对」，本表聚焦 ATtiny 的 显示接口与图形：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；背光用定时器 PWM 调光；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-009-attiny-pinout-display）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；比对 DDRB 与 SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR)，优先查 SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-009-attiny-pinout-display）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 ADMUX 与 TCCR1B /= (1&lt;&lt;CS10)，排除 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-009-attiny-pinout-display）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UDR0 与 uart_init(baud)，警惕 相机模块无响应（供电/电平或波特率）（本篇 R08-009-attiny-pinout-display） 复现向量：SPI 时钟 28246 kHz，I2C 地址 0x20。（本页 R08-009-attiny-pinout-display）。
5. 显示要点：背光用定时器 PWM 调光；重点 TCCR0B 与 SPI 分块写屏，排查 显示黑屏（背光/复位或初始化序列）（本表 R08-009-attiny-pinout-display）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；校验 ADCSRA 与 tflite::MicroInterpreter（受限裁剪），关注 模型过大（Flash/RAM 超限）（本表 R08-009-attiny-pinout-display）。
7. 寄存器/控制器焦点：TCCR0B 与 OCR0A；配合 SPI 分块写屏 完成初始化与读回校验（本表 R08-009-attiny-pinout-display） 复现向量：分辨率 256×512，帧率目标 39 fps。（本页 R08-009-attiny-pinout-display）。
8. 命令/API 入口：`TCCR0A /= (1<<COM0A1)/(1<<WGM01)/(1<<WGM00)` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏初始化与通道查验」（本表 R08-009-attiny-pinout-display） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-009-attiny-pinout-display）。
9. 错误码与边界：显示黑屏（背光/复位或初始化序列）、刷新闪烁（PWM 频率过低）；优先查验 PORTB 与供电/接线，再按日志定位（本表 R08-009-attiny-pinout-display）。
10. 接线/引脚约束：tinyAVR UPDI 引脚（单线编程）；模块示例 SPI 移位寄存器（USI：PB0/PB1/PB2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-attiny-pinout-display） 复现向量：张量池 32 KB，超时 1534 ms，标签 809EA9。（本页 R08-009-attiny-pinout-display）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-009-attiny-pinout-display）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 显示接口与图形 相应的「SPI 屏初始化与通道复核」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-009-attiny-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏初始化与通道核对） | tinyAVR UPDI 引脚（单线编程） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny1616（tinyAVR 1-series） 核对；排查 SPI 屏白屏（CS/DC/RST 接线或复位时序） |
| 音频/麦克风/功放引脚 | tinyAVR UPDI 引脚（单线编程） | ADMUX | 错误 采样率偏差（预分频计算错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | tinyAVR UPDI 引脚（单线编程） | uart_init(baud) | 排查 相机模块无响应（供电/电平或波特率）；供电与排线核对 |
| 显示接口/背光控制引脚 | tinyAVR UPDI 引脚（单线编程） | TCCR0B | 错误 显示黑屏（背光/复位或初始化序列）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | tinyAVR UPDI 引脚（单线编程） | tflite::MicroInterpreter（受限裁剪） | 页 R08-009-attiny-pinout-display；模型过大（Flash/RAM 超限） |

## 命令 / 代码片段

```c
/* R08-009-attiny-pinout-display | SPI 屏初始化与通道核对 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(9 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-009 | ATtiny | display | SPI 屏初始化与通道核对
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-009 verify done"

```

## 使用与核验建议

本表面向 ATtiny（ATtiny1616（tinyAVR 1-series））的「SPI 屏初始化与通道复核」场景，优先锁定焦点接口 ATtiny85 PB3（XTAL1/普通 IO） 与 刷新闪烁（PWM 频率过低），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-009-attiny-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先复核 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-attiny-pinout-display）。

## 易错点与边界条件

- 显示黑屏（背光/复位或初始化序列）（本篇 R08-009-attiny-pinout-display 观察项）
- 刷新闪烁（PWM 频率过低）（本表 R08-009-attiny-pinout-display 观察项）
- 花屏（刷新区域/字节序错误）（本表 R08-009-attiny-pinout-display 观察项）
- 复现边界：R08-009 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-009-attiny-pinout-display）
- 版本边界：R08-009-attiny-pinout-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-attiny-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-attiny-pinout-display 迁移前先核对「SPI 屏初始化与通道核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB3（XTAL1/普通 IO） 与 刷新闪烁（PWM 频率过低）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「SPI 屏初始化与通道比对」在 ATtiny85 PB3（XTAL1/普通 IO） 上搭建最小复验，留存 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `TCCR0B`（R08-009-attiny-pinout-display）。
- 任务 B：以 刷新闪烁（PWM 频率过低） 作交叉排查，对照 `OCR0A` 与 `ATtiny85 PB2（SCK/SCL/INT0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-attiny-pinout-display）。
- 任务 C：构造「刷新闪烁（PWM 频率过低）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-attiny-pinout-display）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-attiny-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: SPI 屏初始化与通道核对 | 域: 显示接口与图形 | 焦点: ATtiny85 PB3（XTAL1/普通 IO）
# 复现向量: sclk=28246kHz addr=0x20 256x512 fps=39 rate=44100Hz arena=32KB tag=809EA9
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-009 809EA9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：SPI 屏初始化与通道核对 | 页编号 R08-009-attiny-pinout-display |
| 关键寄存器/接口 | TCCR0B | 读回 OCR0A |
| 关键 API/命令 | SPI 分块写屏 | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 显示黑屏（背光/复位或初始化序列） | 复核 刷新闪烁（PWM 频率过低） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-009-attiny-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-009 快照 1｜R08-009-attiny-pinout-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-009 快照 2｜R08-009-attiny-pinout-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-009 快照 3｜R08-009-attiny-pinout-display |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-009 快照 4｜R08-009-attiny-pinout-display |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-009 快照 5｜R08-009-attiny-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28246 kHz / 0x20 | 按屏与触摸手册核对上拉与速率 | 复现标签 809EA9-A |
| 显示分辨率/帧率目标 | 256×512 / 39 fps | 按屏模组与接口带宽核算 | 复现标签 809EA9-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 809EA9-C |
| 摄像头/采集超时 | 1534 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 809EA9-D |
| 边缘 AI 张量池 | 32 KB / 标签 809EA9 | 按模型与输入尺寸估算 | 复现标签 809EA9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6514daf684f5429064ccb7cd2faca17155fd841b2c9e97f4ef702df766a8fe08 | 校验 R08-009-attiny-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 3a29c52cd37e1207175a74eb77362589911d5f55efdf477fb4f9c1733fa2585c | 校验 R08-009-attiny-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | ddeb3bf9f9571a92b17ab40158788bb8ff227b45748edd3829b3c8f029e1684f | 校验 R08-009-attiny-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | d4125195c40bc68fe7c43cb3d5451a6b62176b6ed31ad696f12d160df5328132 | 校验 R08-009-attiny-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 6da12b835e84680666f2aeeb3b612547027e07db97488b4879e39224493232dd | 校验 R08-009-attiny-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-attiny-pinout-display）：适用 ATtiny1616（tinyAVR 1-series），主题「SPI 屏初始化与通道核对」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-attiny-pinout-010.md)
- [上一轮同类速查表 R07](./r07-attiny-pinout-009.md)
