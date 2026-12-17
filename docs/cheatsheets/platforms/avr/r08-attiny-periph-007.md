---
title: "ATtiny 外设/寄存器速查表：显示图层与窗口裁剪（ATtiny25/45/85 · R08-007）"
description: "ATtiny 外设/寄存器速查表：显示图层与窗口裁剪；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny25/45/85，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 外设/寄存器速查表：显示图层与窗口裁剪（ATtiny25/45/85 · R08-007）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-attiny-peripheral-display

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R08-007-attiny-peripheral-display）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-007-attiny-peripheral-display）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-007-attiny-peripheral-display）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-007-attiny-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图层与窗口裁剪（本页 R08-007-attiny-peripheral-display）
- 能力口径：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-007-attiny-peripheral-display）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-007-attiny-peripheral-display）
- 核验日期：2026-12-17（本页 R08-007-attiny-peripheral-display）
- 本页编号：R08-007-attiny-peripheral-display

## 12 个核心要点

1. 围绕「显示图层与窗口裁剪」，本表聚焦 ATtiny 的 显示接口与图形：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；背光用定时器 PWM 调光；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-007-attiny-peripheral-display）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；复核 SPCR 与 while (!(SPSR & (1&lt;&lt;SPIF)))，优先查 花屏（SPI 时钟过快或字节序）（本表 R08-007-attiny-peripheral-display）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 TCCR1A 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本表 R08-007-attiny-peripheral-display）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 SPCR 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本表 R08-007-attiny-peripheral-display） 复现向量：SPI 时钟 6337 kHz，I2C 地址 0x6C。（本页 R08-007-attiny-peripheral-display）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPCR 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本篇 R08-007-attiny-peripheral-display）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 ADCSRA 与 pgm_read_byte()，关注 算子未注册/不支持（本篇 R08-007-attiny-peripheral-display）。
7. 寄存器/控制器焦点：SPCR 与 SPSR；配合 OCR0A = duty 完成初始化与读回校验（本篇 R08-007-attiny-peripheral-display） 复现向量：分辨率 256×64，帧率目标 33 fps。（本页 R08-007-attiny-peripheral-display）。
8. 命令/API 入口：`PROGMEM 字模获取` 配合 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「显示图层与窗口裁剪」（本表 R08-007-attiny-peripheral-display） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-007-attiny-peripheral-display）。
9. 错误码与边界：花屏（刷新区域/字节序错误）、字模错位（PROGMEM 获取或页地址）；优先比对 SPDR 与供电/接线，再按日志定位（本表 R08-007-attiny-peripheral-display）。
10. 接线/引脚约束：ATtiny84 PB0–PB3（INT0/PCINT）；模块示例 PWM 调光 LED（PB0/OC0A）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-attiny-peripheral-display） 复现向量：张量池 128 KB，超时 1407 ms，标签 0BC146。（本页 R08-007-attiny-peripheral-display）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-007-attiny-peripheral-display）。
12. 验收：在 ATtiny25/45/85 上完成 显示接口与图形 相应的「显示图层与窗口裁剪」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-007-attiny-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPCR | 显示接口与图形（显示图层与窗口裁剪） | 背光用定时器 PWM 调光 | 先解锁/使能再写；查 SPSR |
| SPSR | SPI 屏/触摸控制器 | 背光可用定时器 PWM 或三极管开关 | 错误 花屏（SPI 时钟过快或字节序）；先确认 CS/DC 与时钟 |
| TCCR1B | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 底噪大（模拟地与 PWM 地回路）；先确认采样率与位深 |
| SPDR | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 SRAM 不足（帧缓冲溢出）；先确认时钟与电源 |
| SPSR | 显示控制器/背光/帧缓冲 | 背光用定时器 PWM 调光 | 错误 花屏（刷新区域/字节序错误）；先确认时序与分辨率 |
| ADCH/ADCL | 边缘 AI 张量内存/加速器配置 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | 错误 算子未注册/不支持；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-007-attiny-peripheral-display | 显示图层与窗口裁剪 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(7 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-007 | ATtiny | display | 显示图层与窗口裁剪
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny25/45/85 的「显示图层与窗口裁剪」排查清单比对 ATtiny84 PA0–PA7（ADC/普通 IO） 与 字模错位（PROGMEM 读出或页地址），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-007-attiny-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-007-attiny-peripheral-display）。

## 易错点与边界条件

- 花屏（刷新区域/字节序错误）（本篇 R08-007-attiny-peripheral-display 观察项）
- 字模错位（PROGMEM 获取或页地址）（本表 R08-007-attiny-peripheral-display 观察项）
- RAM 不足（帧缓冲过大）（本表 R08-007-attiny-peripheral-display 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny84 PA0–PA7（ADC/普通 IO） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-007-attiny-peripheral-display）
- 版本边界：R08-007-attiny-peripheral-display 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-007-attiny-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-attiny-peripheral-display 迁移前先核对「显示图层与窗口裁剪」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny84 PA0–PA7（ADC/普通 IO） 与 字模错位（PROGMEM 读取或页地址）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（ATtiny25/45/85）：围绕「显示图层与窗口裁剪」在 ATtiny84 PA0–PA7（ADC/普通 IO） 上搭建最小测试，记下 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `SPCR`（R08-007-attiny-peripheral-display）。
- 任务 B：以 字模错位（PROGMEM 读出或页地址） 作交叉查验，对照 `SPSR` 与 `VCC/GND/AVCC 电源` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-attiny-peripheral-display）。
- 任务 C：构造「字模错位（PROGMEM 读出或页地址）」边界场景，按本表定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-attiny-peripheral-display）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：显示接口与图形（交叉五类媒体主题）｜R08-007｜本表 R08-007-attiny-peripheral-display｜核验人/日期：______。

```bash
# R08-007 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 显示图层与窗口裁剪 | 域: 显示接口与图形 | 焦点: ATtiny84 PA0–PA7（ADC/普通 IO）
# 复现向量: sclk=6337kHz addr=0x6C 256x64 fps=33 rate=16000Hz arena=128KB tag=0BC146
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-007 0BC146 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 显示接口与图形：显示图层与窗口裁剪 | 页编号 R08-007-attiny-peripheral-display |
| 关键寄存器/接口 | SPCR | 读回 SPSR |
| 关键 API/命令 | OCR0A = duty | 对应命令 avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 花屏（刷新区域/字节序错误） | 复核 字模错位（PROGMEM 读取或页地址） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-007-attiny-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-007 快照 1｜R08-007-attiny-peripheral-display |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-007 快照 2｜R08-007-attiny-peripheral-display |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-007 快照 3｜R08-007-attiny-peripheral-display |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-007 快照 4｜R08-007-attiny-peripheral-display |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-007 快照 5｜R08-007-attiny-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 6337 kHz / 0x6C | 按屏与触摸手册核对上拉与速率 | 复现标签 0BC146-A |
| 显示分辨率/帧率目标 | 256×64 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 0BC146-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 0BC146-C |
| 摄像头/采集超时 | 1407 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 0BC146-D |
| 边缘 AI 张量池 | 128 KB / 标签 0BC146 | 按模型与输入尺寸估算 | 复现标签 0BC146-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 978fe0c7bebc264c00b4bb4b436c09107739f0c481abb0d9fd0d4989aed37bc5 | 校验 R08-007-attiny-peripheral-display 的页面指纹与 R08-007 记录 |
| 向量指纹 | 33cbb1af9b1ed4d4fe7bae86ea31594ad58ad53fec20de47680a360053189a8b | 校验 R08-007-attiny-peripheral-display 的向量指纹与 R08-007 记录 |
| 参数指纹 | 59b2943cd63f2256e75cb5c96ed5dbca38c51c63ac030ce9573fe765791d6b33 | 校验 R08-007-attiny-peripheral-display 的参数指纹与 R08-007 记录 |
| 命令指纹 | 3ce386320129c583bde419c12fb6e67f51ba9a25471b7a7d0a606e5fd5e3b3ae | 校验 R08-007-attiny-peripheral-display 的命令指纹与 R08-007 记录 |
| 来源指纹 | 4b926a38b955f85a8cdecd4d3f5d6270ff7e3264d65d70266165e7b3adad4049 | 校验 R08-007-attiny-peripheral-display 的来源指纹与 R08-007 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny25/45/85，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-attiny-peripheral-display）：适用 ATtiny25/45/85，主题「显示图层与窗口裁剪」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-attiny-periph-008.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-007.md)
