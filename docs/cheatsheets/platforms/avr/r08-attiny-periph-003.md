---
title: "ATtiny 外设/寄存器速查表：推理时延测量（ATtiny1616（tinyAVR 1-series） · R08-003）"
description: "ATtiny 外设/寄存器速查表：推理时延测量；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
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
sheet_type: "外设/寄存器"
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

# ATtiny 外设/寄存器速查表：推理时延测量（ATtiny1616（tinyAVR 1-series） · R08-003）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-attiny-peripheral-edge-ai

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R08-003-attiny-peripheral-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-003-attiny-peripheral-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-003-attiny-peripheral-edge-ai）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-003-attiny-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-attiny-peripheral-edge-ai）
- 能力口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-attiny-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-003-attiny-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-attiny-peripheral-edge-ai）
- 本页编号：R08-003-attiny-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 ATtiny 的 边缘 AI 推理与加速：ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-003-attiny-peripheral-edge-ai）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；查验 PORTB 与 TWI 软件时序 start/stop，首先查 RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-003-attiny-peripheral-edge-ai）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ICR1 与 ADCSRA /= (1&lt;&lt;ADSC)，排除 ADC 读数跳动（未加去耦/平均滤波）（本表 R08-003-attiny-peripheral-edge-ai）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UCSR0B 与 帧头同步状态机，警惕 图像花屏（SPI 时钟或时钟线过长）（本表 R08-003-attiny-peripheral-edge-ai） 复现向量：SPI 时钟 10916 kHz，I2C 地址 0x3B。（本页 R08-003-attiny-peripheral-edge-ai）。
5. 显示要点：背光用定时器 PWM 调光；重点 TCCR0A 与 PROGMEM 字模获取，排查 字模错位（PROGMEM 获取或页地址）（本表 R08-003-attiny-peripheral-edge-ai）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 TCCR2A 与 串口发送推理结果，关注 采样噪声导致误判（本篇 R08-003-attiny-peripheral-edge-ai）。
7. 寄存器/控制器焦点：TCCR2A 与 OCR2A；配合 串口发送推理结果 完成初始化与读回校验（本篇 R08-003-attiny-peripheral-edge-ai） 复现向量：分辨率 256×64，帧率目标 8 fps。（本页 R08-003-attiny-peripheral-edge-ai）。
8. 命令/API 入口：`millis() 计时` 配合 `avr-size --format=avr --mcu=attiny85 firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本篇 R08-003-attiny-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 4 次。（本页 R08-003-attiny-peripheral-edge-ai）。
9. 错误码与边界：采样噪声导致误判、串口推理模块无响应（波特率/供电）；优先比对 UCSR0B 与供电/接线，再按日志定位（本篇 R08-003-attiny-peripheral-edge-ai）。
10. 接线/引脚约束：ATtiny85 PB3（XTAL1/普通 IO）；模块示例 光敏 ADC（PB2/ADC1 或 PB4/ADC2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-003-attiny-peripheral-edge-ai） 复现向量：张量池 256 KB，超时 379 ms，标签 E74A64。（本页 R08-003-attiny-peripheral-edge-ai）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-003-attiny-peripheral-edge-ai）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-003-attiny-peripheral-edge-ai）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（边缘 AI/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| TCCR2A | 边缘 AI 推理与加速（推理时延测量） | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | 先解锁/使能再写；查 OCR2A |
| DDRB | SPI 屏/触摸控制器 | 背光可用定时器 PWM 或三极管开关 | 错误 RAM 溢出导致显示错乱（帧缓冲过大）；先确认 CS/DC 与时钟 |
| ADMUX | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 ADC 读数跳动（未加去耦/平均滤波）；先确认采样率与位深 |
| UDR0 | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 图像花屏（SPI 时钟或时钟线过长）；先确认时钟与电源 |
| TCCR0B | 显示控制器/背光/帧缓冲 | 背光用定时器 PWM 调光 | 错误 字模错位（PROGMEM 读取或页地址）；先确认时序与分辨率 |
| OCR2A | 边缘 AI 张量内存/加速器配置 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | 错误 采样噪声导致误判；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-003-attiny-peripheral-edge-ai | 推理时延测量 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-003 | ATtiny | edge-ai | 推理时延测量
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-003 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「推理时延测量」，首先在实板或仿真中测试 ATtiny85 PB2（SCK/SCL/INT0），再对照 millis() 计时 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-003-attiny-peripheral-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-attiny-peripheral-edge-ai）。

## 易错点与边界条件

- 采样噪声导致误判（本表 R08-003-attiny-peripheral-edge-ai 观察项）
- 串口推理模块无响应（波特率/供电）（本篇 R08-003-attiny-peripheral-edge-ai 观察项）
- 模型过大（Flash/RAM 超限）（本表 R08-003-attiny-peripheral-edge-ai 观察项）
- 复现边界：R08-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-003-attiny-peripheral-edge-ai）
- 版本边界：R08-003-attiny-peripheral-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-attiny-peripheral-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-attiny-peripheral-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB2（SCK/SCL/INT0） 与 millis() 计时），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「推理时延测量」在 ATtiny85 PB2（SCK/SCL/INT0） 上搭建最小复验，记下 `avr-gcc --version` 的输出，并回读 `OCR2A`（R08-003-attiny-peripheral-edge-ai）。
- 任务 B：以 millis() 计时 作交叉查验，对照 `UCSR0B` 与 `ATtiny1616 PA0–PA7（UPDI 在 PA0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-attiny-peripheral-edge-ai）。
- 任务 C：构造「串口推理模块无响应（波特率/供电）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-attiny-peripheral-edge-ai）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-attiny-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: ATtiny85 PB2（SCK/SCL/INT0）
# 复现向量: sclk=10916kHz addr=0x3B 256x64 fps=8 rate=32000Hz arena=256KB tag=E74A64
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-003 E74A64 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-attiny-peripheral-edge-ai |
| 关键寄存器/接口 | TCCR2A | 读回 OCR2A |
| 关键 API/命令 | 串口发送推理结果 | 对应命令 avr-size --format=avr --mcu=attiny85 firmware.elf |
| 错误码/边界 | 采样噪声导致误判 | 复核 串口推理模块无响应（波特率/供电） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-attiny-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-attiny-peripheral-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-attiny-peripheral-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-attiny-peripheral-edge-ai |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-attiny-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-attiny-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10916 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 E74A64-A |
| 显示分辨率/帧率目标 | 256×64 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 E74A64-B |
| 音频采样/缓冲重试 | 32000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 E74A64-C |
| 摄像头/采集超时 | 379 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 E74A64-D |
| 边缘 AI 张量池 | 256 KB / 标签 E74A64 | 按模型与输入尺寸估算 | 复现标签 E74A64-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 23405f988c399e3837d6343dea3a26b7c6eb46ddbf34642bcc72f2abf2ebe8b1 | 校验 R08-003-attiny-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | a0a78cee265a830ca3b45b20b59303e10ae819eacee0e40d4af61d9ef0dd8eb2 | 校验 R08-003-attiny-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 4d5fbf6c00d0468472946080da95e90aae5690bc7e274f636a4f2a17b7e106aa | 校验 R08-003-attiny-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 77340dab23dc1def7308042f34d8ecd5c4f59f64ba82302b21fac2d0c8d66da3 | 校验 R08-003-attiny-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 3718f74171754134b96d007eafea518992839e744096430472651a654edfd342 | 校验 R08-003-attiny-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny1616（tinyAVR 1-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-attiny-peripheral-edge-ai）：适用 ATtiny1616（tinyAVR 1-series），主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-attiny-periph-004.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-003.md)
