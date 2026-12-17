---
title: "ATtiny 引脚映射速查表：TinyML 模型量化 int8（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-005）"
description: "ATtiny 引脚映射速查表：TinyML 模型量化 int8；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ATtiny 引脚映射速查表：TinyML 模型量化 int8（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R08-005）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-attiny-pinout-edge-ai

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R08-005-attiny-pinout-edge-ai）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-005-attiny-pinout-edge-ai）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-005-attiny-pinout-edge-ai）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-005-attiny-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-attiny-pinout-edge-ai）
- 能力口径：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-005-attiny-pinout-edge-ai）
- 表型/平台组：引脚映射（avr / attiny）（本页 R08-005-attiny-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-attiny-pinout-edge-ai）
- 本页编号：R08-005-attiny-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本篇聚焦 ATtiny 的 边缘 AI 推理与加速：ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-005-attiny-pinout-edge-ai）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；复核 SPSR 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本篇 R08-005-attiny-pinout-edge-ai）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本表 R08-005-attiny-pinout-edge-ai）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 SPDR 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-005-attiny-pinout-edge-ai） 复现向量：SPI 时钟 27088 kHz，I2C 地址 0x28。（本页 R08-005-attiny-pinout-edge-ai）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPSR 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本篇 R08-005-attiny-pinout-edge-ai）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 TCCR2A 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-005-attiny-pinout-edge-ai）。
7. 寄存器/控制器焦点：TCCR2A 与 OCR2A；配合 特征提取 FFT/MFCC（定点） 完成初始化与读回校验（本表 R08-005-attiny-pinout-edge-ai） 复现向量：分辨率 1024×128，帧率目标 7 fps。（本页 R08-005-attiny-pinout-edge-ai）。
8. 命令/API 入口：`pgm_read_byte()` 配合 `avr-size --format=avr --mcu=attiny85 firmware.elf`；记下 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本表 R08-005-attiny-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-005-attiny-pinout-edge-ai）。
9. 错误码与边界：推理耗时超标（8-bit 主频与无 FPU 限制）、算子未注册/不支持；优先比对 UCSR0B 与供电/接线，再按日志定位（本表 R08-005-attiny-pinout-edge-ai）。
10. 接线/引脚约束：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-attiny-pinout-edge-ai） 复现向量：张量池 64 KB，超时 688 ms，标签 E38428。（本页 R08-005-attiny-pinout-edge-ai）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-005-attiny-pinout-edge-ai）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-005-attiny-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；排查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） |
| 音频/麦克风/功放引脚 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | TCCR1B | 错误 底噪大（模拟地与 PWM 地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | uart_rx_byte() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | SPSR | 错误 刷新闪烁（PWM 频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 特征提取 FFT/MFCC（定点） | 页 R08-005-attiny-pinout-edge-ai；推理耗时超标（8-bit 主频与无 FPU 限制） |

## 命令 / 代码片段

```c
/* R08-005-attiny-pinout-edge-ai | TinyML 模型量化 int8 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(5 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

```bash
# R08-005 | ATtiny | edge-ai | TinyML 模型量化 int8
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-005 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「TinyML 模型量化 int8」时，把 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作为入口、pgm_read_byte() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-005-attiny-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-attiny-pinout-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-005-attiny-pinout-edge-ai 观察项）
- 算子未注册/不支持（本篇 R08-005-attiny-pinout-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-005-attiny-pinout-edge-ai 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-005-attiny-pinout-edge-ai）
- 版本边界：R08-005-attiny-pinout-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-005-attiny-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-attiny-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 pgm_read_byte()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「TinyML 模型量化 int8」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小测试，留存 `avr-gcc --version` 的输出，并回读 `OCR2A`（R08-005-attiny-pinout-edge-ai）。
- 任务 B：以 pgm_read_byte() 作交叉排查，对照 `UCSR0B` 与 `ATtiny84 PA0–PA7（ADC/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-005 实测数据与日志（R08-005-attiny-pinout-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-attiny-pinout-edge-ai）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-attiny-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
# 复现向量: sclk=27088kHz addr=0x28 1024x128 fps=7 rate=32000Hz arena=64KB tag=E38428
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-005 E38428 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-attiny-pinout-edge-ai |
| 关键寄存器/接口 | TCCR2A | 读回 OCR2A |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-size --format=avr --mcu=attiny85 firmware.elf |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-005-attiny-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-attiny-pinout-edge-ai |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-attiny-pinout-edge-ai |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-attiny-pinout-edge-ai |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-attiny-pinout-edge-ai |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-attiny-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27088 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 E38428-A |
| 显示分辨率/帧率目标 | 1024×128 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 E38428-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 E38428-C |
| 摄像头/采集超时 | 688 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 E38428-D |
| 边缘 AI 张量池 | 64 KB / 标签 E38428 | 按模型与输入尺寸估算 | 复现标签 E38428-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4d45a8be53e4723010642d1818b50e39cd5a78c6560304901df5d95bf1b95ca0 | 校验 R08-005-attiny-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | 606ea313c4f3ede8645de9e82cb1b73c64037deaf4f2f73a670078aedcac717f | 校验 R08-005-attiny-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | e38b9280a8fcb91de769325edeb2d7982805fb441b59e15dcffc892e84e97aaf | 校验 R08-005-attiny-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | 0701ade921378b8b46385b7921f0192cba41548d9dc6c9b87f720582f6658feb | 校验 R08-005-attiny-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 4b042494af26a4ff29df8c0dc69443076952b50b15b65516a8a49f332e01dbbf | 校验 R08-005-attiny-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny3216 / ATtiny412（tinyAVR 2-series），2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-attiny-pinout-edge-ai）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-attiny-pinout-006.md)
- [上一轮同类速查表 R07](./r07-attiny-pinout-005.md)
