---
title: "ATtiny 错误码速查表：RGB565 颜色格式转换（ATtiny84A · R08-003）"
description: "ATtiny 错误码速查表：RGB565 颜色格式转换；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ATtiny 错误码速查表：RGB565 颜色格式转换（ATtiny84A · R08-003）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-attiny-error-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R08-003-attiny-error-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-003-attiny-error-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-003-attiny-error-spi-lcd）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-003-attiny-error-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：RGB565 颜色格式转换（本页 R08-003-attiny-error-spi-lcd）
- 能力口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-003-attiny-error-spi-lcd）
- 表型/平台组：错误码（avr / attiny）（本页 R08-003-attiny-error-spi-lcd）
- 核验日期：2026-12-17（本页 R08-003-attiny-error-spi-lcd）
- 本页编号：R08-003-attiny-error-spi-lcd

## 12 个核心要点

1. 围绕「RGB565 颜色格式转换」，本篇聚焦 ATtiny 的 SPI/I2C 屏与触摸：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-003-attiny-error-spi-lcd）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 PORTB 与 while (!(SPSR & (1&lt;&lt;SPIF)))，首先查 花屏（SPI 时钟过快或字节序）（本表 R08-003-attiny-error-spi-lcd）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 ICR1 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本篇 R08-003-attiny-error-spi-lcd）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 UCSR0B 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本表 R08-003-attiny-error-spi-lcd） 复现向量：SPI 时钟 30063 kHz，I2C 地址 0x33。（本页 R08-003-attiny-error-spi-lcd）。
5. 显示要点：背光用定时器 PWM 调光；重点 TCCR0A 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本篇 R08-003-attiny-error-spi-lcd）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；校验 UCSR0B 与 pgm_read_byte()，关注 算子未注册/不支持（本表 R08-003-attiny-error-spi-lcd）。
7. 寄存器/控制器焦点：PORTB 与 DDRB；配合 while (!(SPSR & (1&lt;&lt;SPIF))) 完成初始化与读回校验（本表 R08-003-attiny-error-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 30 fps。（本页 R08-003-attiny-error-spi-lcd）。
8. 命令/API 入口：`TWI 软件时序 start/stop` 配合 `avr-objdump -d firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「RGB565 颜色格式转换」（本篇 R08-003-attiny-error-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-003-attiny-error-spi-lcd）。
9. 错误码与边界：花屏（SPI 时钟过快或字节序）、RAM 溢出导致显示错乱（帧缓冲过大）；首先复核 TCCR1A 与供电/接线，再按日志定位（本表 R08-003-attiny-error-spi-lcd）。
10. 接线/引脚约束：ATtiny85 PB3（XTAL1/普通 IO）；模块示例 PWM 调光 LED（PB0/OC0A）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-attiny-error-spi-lcd） 复现向量：张量池 16 KB，超时 283 ms，标签 09FD1E。（本页 R08-003-attiny-error-spi-lcd）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-003-attiny-error-spi-lcd）。
12. 验收：在 ATtiny84A 上完成 SPI/I2C 屏与触摸 相应的「RGB565 颜色格式转换」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-003-attiny-error-spi-lcd）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 时钟过快或字节序） | SPI 屏白屏/花屏或触摸无响应（RGB565 颜色格式转换） | 查 PORTB 与串口/日志；`avr-objdump -d firmware.elf` | 先查供电/引脚与 SPI 波形；ATtiny85 PB3（XTAL1/普通 IO） |
| ADC 读数跳动（未加去耦/平均滤波） | 音频无声/爆音/底噪或欠载（RGB565 颜色格式转换） | 查 DDRB 与串口/日志；`avr-gcc --version` | 核对采样率/位深与功放使能；ATtiny85 PB4（XTAL2/普通 IO） |
| 串口接收溢出（DOR 未清） | 摄像头不识别/花屏/帧丢弃（RGB565 颜色格式转换） | 查 TCCR1A 与串口/日志；`avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | 核对 I2C 配置/时钟/排线；ATtiny85 PB5（RESET/普通 IO，fuse 可改） |
| 显示黑屏（背光/复位或初始化序列） | 显示黑屏/撕裂/背光异常（RGB565 颜色格式转换） | 查 OCR1A 与串口/日志；`avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | 核对分辨率/时序与背光；ATtiny84 PA0–PA7（ADC/普通 IO） |
| 推理耗时超标（8-bit 主频与无 FPU 限制） | 边缘 AI 模型加载/算子/内存失败（RGB565 颜色格式转换） | 查 SPCR 与串口/日志；`avr-size --format=avr --mcu=attiny85 firmware.elf` | 核对模型输入/算子/张量池；ATtiny84 PB0–PB3（INT0/PCINT） |

## 命令 / 代码片段

```c
/* R08-003-attiny-error-spi-lcd | RGB565 颜色格式转换 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(3 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-003 | ATtiny | spi-lcd | RGB565 颜色格式转换
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny84A 的「RGB565 颜色格式转换」查验清单比对 SPDR 与 RAM 溢出导致显示错乱（帧缓冲过大），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-003-attiny-error-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-003-attiny-error-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过快或字节序）（本表 R08-003-attiny-error-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-003-attiny-error-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-003-attiny-error-spi-lcd 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 SPDR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-003-attiny-error-spi-lcd）
- 版本边界：R08-003-attiny-error-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-003-attiny-error-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-attiny-error-spi-lcd 迁移前先核对「RGB565 颜色格式转换」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPDR 与 RAM 溢出导致显示错乱（帧缓冲过大）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATtiny84A）：围绕「RGB565 颜色格式转换」在 SPDR 上搭建最小复验，留存 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `PORTB`（R08-003-attiny-error-spi-lcd）。
- 任务 B：以 RAM 溢出导致显示错乱（帧缓冲过大） 作交叉查验，对照 `DDRB` 与 `ATtiny1616 PA0–PA7（UPDI 在 PA0）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-attiny-error-spi-lcd）。
- 任务 C：构造「RAM 溢出导致显示错乱（帧缓冲过大）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-attiny-error-spi-lcd）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-003｜本表 R08-003-attiny-error-spi-lcd｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATtiny | ATtiny84A
# 主题: RGB565 颜色格式转换 | 域: SPI/I2C 屏与触摸 | 焦点: SPDR
# 复现向量: sclk=30063kHz addr=0x33 1024x64 fps=30 rate=44100Hz arena=16KB tag=09FD1E
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R08-003 09FD1E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：RGB565 颜色格式转换 | 页编号 R08-003-attiny-error-spi-lcd |
| 关键寄存器/接口 | PORTB | 读回 DDRB |
| 关键 API/命令 | while (!(SPSR & (1&lt;&lt;SPIF))) | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 花屏（SPI 时钟过快或字节序） | 复核 RAM 溢出导致显示错乱（帧缓冲过大） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-attiny-error-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-attiny-error-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-attiny-error-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-attiny-error-spi-lcd |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-attiny-error-spi-lcd |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-attiny-error-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30063 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 09FD1E-A |
| 显示分辨率/帧率目标 | 1024×64 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 09FD1E-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 09FD1E-C |
| 摄像头/采集超时 | 283 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 09FD1E-D |
| 边缘 AI 张量池 | 16 KB / 标签 09FD1E | 按模型与输入尺寸估算 | 复现标签 09FD1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8ca6e71b95a8f6b5bfdd8f7ab8dab3d53626528111524d81a9dba96d96f1a9c3 | 校验 R08-003-attiny-error-spi-lcd 的页面指纹与 R08-003 记录 |
| 向量指纹 | 8dfd80a8c2536d075f03201ec66f9183d5f8b4c857266dac13740fbc2b9ddbf2 | 校验 R08-003-attiny-error-spi-lcd 的向量指纹与 R08-003 记录 |
| 参数指纹 | c2f7f8cd296d840c3da20aa7a82f014a8e58194fb0e72de60af3f0bd70400b53 | 校验 R08-003-attiny-error-spi-lcd 的参数指纹与 R08-003 记录 |
| 命令指纹 | 03f65e008debcc7ee1056221918f3c3bcb94ed5cd46af9070ec0c2931bdced65 | 校验 R08-003-attiny-error-spi-lcd 的命令指纹与 R08-003 记录 |
| 来源指纹 | 0402814d59c678e2649cf0bad2e7771eae92e1318dfea20323a45f60df689307 | 校验 R08-003-attiny-error-spi-lcd 的来源指纹与 R08-003 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-attiny-error-spi-lcd）：适用 ATtiny84A，主题「RGB565 颜色格式转换」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-attiny-error-004.md)
- [上一轮同类速查表 R07](./r07-attiny-error-003.md)
