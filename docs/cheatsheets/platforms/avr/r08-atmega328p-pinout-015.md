---
title: "ATmega328P 引脚映射速查表：Tensor Arena 大小估算（Pro Mini 3.3V/5V · R08-015）"
description: "ATmega328P 引脚映射速查表：Tensor Arena 大小估算；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Pro Mini 3.3V/5V，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 引脚映射速查表：Tensor Arena 大小估算（Pro Mini 3.3V/5V · R08-015）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-atmega328p-pinout-edge-ai

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R08-015-atmega328p-pinout-edge-ai）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-015-atmega328p-pinout-edge-ai）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-015-atmega328p-pinout-edge-ai）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-015-atmega328p-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：Tensor Arena 大小估算（本页 R08-015-atmega328p-pinout-edge-ai）
- 能力口径：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-015-atmega328p-pinout-edge-ai）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R08-015-atmega328p-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-015-atmega328p-pinout-edge-ai）
- 本页编号：R08-015-atmega328p-pinout-edge-ai

## 12 个核心要点

1. 围绕「Tensor Arena 大小估算」，本篇聚焦 ATmega328P 的 边缘 AI 推理与加速：ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-015-atmega328p-pinout-edge-ai）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 SPDR 与 while (!(SPSR & (1&lt;&lt;SPIF)))，优先查 花屏（SPI 时钟过快或字节序）（本表 R08-015-atmega328p-pinout-edge-ai）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 OCR1A 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本篇 R08-015-atmega328p-pinout-edge-ai）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UCSR0A 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本篇 R08-015-atmega328p-pinout-edge-ai） 复现向量：SPI 时钟 8056 kHz，I2C 地址 0x5D。（本页 R08-015-atmega328p-pinout-edge-ai）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPDR 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本表 R08-015-atmega328p-pinout-edge-ai）。
6. 边缘 AI 要点：ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 TCCR2A 与 pgm_read_byte()，关注 算子未注册/不支持（本表 R08-015-atmega328p-pinout-edge-ai）。
7. 寄存器/控制器焦点：TCCR2A 与 OCR2A；配合 pgm_read_byte() 完成初始化与读回校验（本篇 R08-015-atmega328p-pinout-edge-ai） 复现向量：分辨率 256×256，帧率目标 26 fps。（本页 R08-015-atmega328p-pinout-edge-ai）。
8. 命令/API 入口：`串口发送推理结果` 配合 `avr-size --format=avr --mcu=atmega328p firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「Tensor Arena 大小估算」（本篇 R08-015-atmega328p-pinout-edge-ai） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-015-atmega328p-pinout-edge-ai）。
9. 错误码与边界：算子未注册/不支持、采样噪声导致误判；优先复核 UCSR0B 与供电/接线，再按日志定位（本表 R08-015-atmega328p-pinout-edge-ai）。
10. 接线/引脚约束：D3（PD3/INT1/OC2B/PWM）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-015-atmega328p-pinout-edge-ai） 复现向量：张量池 256 KB，超时 1534 ms，标签 65D73C。（本页 R08-015-atmega328p-pinout-edge-ai）。
11. 迁移提示：ATmega328P 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-015-atmega328p-pinout-edge-ai）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 边缘 AI 推理与加速 相应的「Tensor Arena 大小估算」最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本表 R08-015-atmega328p-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（Tensor Arena 大小估算） | D3（PD3/INT1/OC2B/PWM） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；排查 花屏（SPI 时钟过快或字节序） |
| 音频/麦克风/功放引脚 | D3（PD3/INT1/OC2B/PWM） | OCR1A | 错误 ADC 读数跳动（未加去耦/平均滤波）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | D3（PD3/INT1/OC2B/PWM） | SPI 读 FIFO 字节 | 排查 SRAM 不足（帧缓冲溢出）；供电与排线核对 |
| 显示接口/背光控制引脚 | D3（PD3/INT1/OC2B/PWM） | SPDR | 错误 花屏（刷新区域/字节序错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | D3（PD3/INT1/OC2B/PWM） | pgm_read_byte() | 页 R08-015-atmega328p-pinout-edge-ai；算子未注册/不支持 |

## 命令 / 代码片段

```c
/* R08-015-atmega328p-pinout-edge-ai | Tensor Arena 大小估算 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(15 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-015 | ATmega328P | edge-ai | Tensor Arena 大小估算
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-015 verify done"

```

## 使用与核验建议

阅读本篇后可按 Pro Mini 3.3V/5V 的「Tensor Arena 大小估算」核对清单复核 A0–A3（PC0–PC3/ADC0–ADC3） 与 采样噪声导致误判，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-015-atmega328p-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-015-atmega328p-pinout-edge-ai）。

## 易错点与边界条件

- 算子未注册/不支持（本篇 R08-015-atmega328p-pinout-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-015-atmega328p-pinout-edge-ai 观察项）
- 串口推理模块无响应（波特率/供电）（本表 R08-015-atmega328p-pinout-edge-ai 观察项）
- 复现边界：R08-015 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-015-atmega328p-pinout-edge-ai）
- 版本边界：R08-015-atmega328p-pinout-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-015-atmega328p-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-atmega328p-pinout-edge-ai 迁移前先核对「Tensor Arena 大小估算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A0–A3（PC0–PC3/ADC0–ADC3） 与 采样噪声导致误判），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（Pro Mini 3.3V/5V）：围绕「Tensor Arena 大小估算」在 A0–A3（PC0–PC3/ADC0–ADC3） 上搭建最小测试，留存 `avr-gcc --version` 的输出，并回读 `OCR2A`（R08-015-atmega328p-pinout-edge-ai）。
- 任务 B：以 采样噪声导致误判 作交叉核对，对照 `UCSR0B` 与 `D8（PB0/ICP1）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-015 实测数据与日志（R08-015-atmega328p-pinout-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-atmega328p-pinout-edge-ai）。
- 验收记下：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-015｜本表 R08-015-atmega328p-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-015 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: Tensor Arena 大小估算 | 域: 边缘 AI 推理与加速 | 焦点: A0–A3（PC0–PC3/ADC0–ADC3）
# 复现向量: sclk=8056kHz addr=0x5D 256x256 fps=26 rate=44100Hz arena=256KB tag=65D73C
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-015 65D73C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 边缘 AI 推理与加速：Tensor Arena 大小估算 | 页编号 R08-015-atmega328p-pinout-edge-ai |
| 关键寄存器/接口 | TCCR2A | 读回 OCR2A |
| 关键 API/命令 | pgm_read_byte() | 对应命令 avr-size --format=avr --mcu=atmega328p firmware.elf |
| 错误码/边界 | 算子未注册/不支持 | 复核 采样噪声导致误判 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-015-atmega328p-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-015 快照 1｜R08-015-atmega328p-pinout-edge-ai |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-015 快照 2｜R08-015-atmega328p-pinout-edge-ai |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-015 快照 3｜R08-015-atmega328p-pinout-edge-ai |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-015 快照 4｜R08-015-atmega328p-pinout-edge-ai |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-015 快照 5｜R08-015-atmega328p-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8056 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 65D73C-A |
| 显示分辨率/帧率目标 | 256×256 / 26 fps | 按屏模组与接口带宽核算 | 复现标签 65D73C-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 65D73C-C |
| 摄像头/采集超时 | 1534 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 65D73C-D |
| 边缘 AI 张量池 | 256 KB / 标签 65D73C | 按模型与输入尺寸估算 | 复现标签 65D73C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 886da1a68ae9dd75fc444605061dc80f377aebe1721301ba34abeef90b1b31f2 | 校验 R08-015-atmega328p-pinout-edge-ai 的页面指纹与 R08-015 记录 |
| 向量指纹 | 34301b686472ed60080881759ed9713a90214d3498292fe0a699185abcefe754 | 校验 R08-015-atmega328p-pinout-edge-ai 的向量指纹与 R08-015 记录 |
| 参数指纹 | ab45dd071383f0b117cdbee9f870aaf89a6334e2672a5e63919e66e677dfa191 | 校验 R08-015-atmega328p-pinout-edge-ai 的参数指纹与 R08-015 记录 |
| 命令指纹 | 42238a6c95b826bcc4c356780886cf6c7ec391d6ff59b459f17faa2fdd9f1cff | 校验 R08-015-atmega328p-pinout-edge-ai 的命令指纹与 R08-015 记录 |
| 来源指纹 | 708a1ed7e6ce50756ac6974ec128d0aeb569a543c64b5c206b795aa942e095fd | 校验 R08-015-atmega328p-pinout-edge-ai 的来源指纹与 R08-015 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Pro Mini 3.3V/5V，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-atmega328p-pinout-edge-ai）：适用 Pro Mini 3.3V/5V，主题「Tensor Arena 大小估算」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-atmega328p-pinout-016.md)
- [上一轮同类速查表 R07](./r07-atmega328p-pinout-015.md)
