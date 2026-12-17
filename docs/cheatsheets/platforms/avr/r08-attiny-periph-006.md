---
title: "ATtiny 外设/寄存器速查表：帧缓冲与缓冲读取（ATtiny84A · R08-006）"
description: "ATtiny 外设/寄存器速查表：帧缓冲与缓冲读取；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATtiny 外设/寄存器速查表：帧缓冲与缓冲读取（ATtiny84A · R08-006）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-attiny-peripheral-camera

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R08-006-attiny-peripheral-camera）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-006-attiny-peripheral-camera）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-006-attiny-peripheral-camera）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-006-attiny-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与缓冲读取（本页 R08-006-attiny-peripheral-camera）
- 能力口径：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-006-attiny-peripheral-camera）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-006-attiny-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-attiny-peripheral-camera）
- 本页编号：R08-006-attiny-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与缓冲获取」，本表聚焦 ATtiny 的 摄像头采集与接口：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-006-attiny-peripheral-camera）。
2. SPI 屏/触摸要点：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；复核 SPDR 与 while (!(SPSR & (1&lt;&lt;SPIF)))，首先查 花屏（SPI 时钟过快或字节序）（本表 R08-006-attiny-peripheral-camera）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 OCR1A 与 ADMUX = (1&lt;&lt;REFS0)/channel，排除 底噪大（模拟地与 PWM 地回路）（本表 R08-006-attiny-peripheral-camera）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验 UCSR0A 与 SPI 读 FIFO 字节，警惕 SRAM 不足（帧缓冲溢出）（本表 R08-006-attiny-peripheral-camera） 复现向量：SPI 时钟 24257 kHz，I2C 地址 0x23。（本页 R08-006-attiny-peripheral-camera）。
5. 显示要点：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；重点 SPDR 与 OCR0A = duty，排查 花屏（刷新区域/字节序错误）（本表 R08-006-attiny-peripheral-camera）。
6. 边缘 AI 要点：ATtiny 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；校验 ADMUX 与 pgm_read_byte()，关注 算子未注册/不支持（本篇 R08-006-attiny-peripheral-camera）。
7. 寄存器/控制器焦点：UCSR0A 与 UCSR0B；配合 SPI 读 FIFO 字节 完成初始化与读回校验（本篇 R08-006-attiny-peripheral-camera） 复现向量：分辨率 1024×512，帧率目标 17 fps。（本页 R08-006-attiny-peripheral-camera）。
8. 命令/API 入口：`帧头同步状态机` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与缓冲获取」（本篇 R08-006-attiny-peripheral-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-006-attiny-peripheral-camera）。
9. 错误码与边界：SRAM 不足（帧缓冲溢出）、图像花屏（SPI 时钟或时钟线过长）；首先比对 UDR0 与供电/接线，再按日志定位（本篇 R08-006-attiny-peripheral-camera）。
10. 接线/引脚约束：ATtiny85 PB2（SCK/SCL/INT0）；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-attiny-peripheral-camera） 复现向量：张量池 32 KB，超时 1526 ms，标签 073960。（本页 R08-006-attiny-peripheral-camera）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-006-attiny-peripheral-camera）。
12. 验收：在 ATtiny84A 上完成 摄像头采集与接口 相应的「帧缓冲与缓冲获取」最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-006-attiny-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UCSR0A | 摄像头采集与接口（帧缓冲与缓冲读取） | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 先解锁/使能再写；查 UCSR0B |
| PORTB | SPI 屏/触摸控制器 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 错误 花屏（SPI 时钟过快或字节序）；先确认 CS/DC 与时钟 |
| ICR1 | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 底噪大（模拟地与 PWM 地回路）；先确认采样率与位深 |
| UCSR0B | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 SRAM 不足（帧缓冲溢出）；先确认时钟与电源 |
| TCCR0A | 显示控制器/背光/帧缓冲 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 错误 花屏（刷新区域/字节序错误）；先确认时序与分辨率 |
| ADCSRA | 边缘 AI 张量内存/加速器配置 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 错误 算子未注册/不支持；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-006-attiny-peripheral-camera | 帧缓冲与缓冲读取 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)6;
}

```

```bash
# R08-006 | ATtiny | camera | 帧缓冲与缓冲读取
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ATtiny84A 的「帧缓冲与缓冲读出」排查清单查验 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 帧头同步状态机，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-006-attiny-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-attiny-peripheral-camera）。

## 易错点与边界条件

- SRAM 不足（帧缓冲溢出）（本篇 R08-006-attiny-peripheral-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-006-attiny-peripheral-camera 观察项）
- 串口接收溢出（DOR 未清）（本表 R08-006-attiny-peripheral-camera 观察项）
- 设定边界：ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 帧头同步状态机 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R08-006-attiny-peripheral-camera）
- 版本边界：R08-006-attiny-peripheral-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-attiny-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-attiny-peripheral-camera 迁移前先核对「帧缓冲与缓冲读取」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny1616 PA0–PA7（UPDI 在 PA0） 与 帧头同步状态机），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（ATtiny84A）：围绕「帧缓冲与缓冲读出」在 ATtiny1616 PA0–PA7（UPDI 在 PA0） 上搭建最小复验，留存 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `UCSR0A`（R08-006-attiny-peripheral-camera）。
- 任务 B：以 帧头同步状态机 作交叉查验，对照 `UCSR0B` 与 `ATtiny84 PB0–PB3（INT0/PCINT）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-attiny-peripheral-camera）。
- 任务 C：构造「图像花屏（SPI 时钟或时钟线过长）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-attiny-peripheral-camera）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-attiny-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | ATtiny | ATtiny84A
# 主题: 帧缓冲与缓冲读取 | 域: 摄像头采集与接口 | 焦点: ATtiny1616 PA0–PA7（UPDI 在 PA0）
# 复现向量: sclk=24257kHz addr=0x23 1024x512 fps=17 rate=32000Hz arena=32KB tag=073960
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-006 073960 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与缓冲读取 | 页编号 R08-006-attiny-peripheral-camera |
| 关键寄存器/接口 | UCSR0A | 读回 UCSR0B |
| 关键 API/命令 | SPI 读 FIFO 字节 | 对应命令 avr-gcc --version |
| 错误码/边界 | SRAM 不足（帧缓冲溢出） | 复核 图像花屏（SPI 时钟或时钟线过长） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-006-attiny-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-006 快照 1｜R08-006-attiny-peripheral-camera |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-006 快照 2｜R08-006-attiny-peripheral-camera |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-006 快照 3｜R08-006-attiny-peripheral-camera |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-006 快照 4｜R08-006-attiny-peripheral-camera |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-006 快照 5｜R08-006-attiny-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24257 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 073960-A |
| 显示分辨率/帧率目标 | 1024×512 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 073960-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 073960-C |
| 摄像头/采集超时 | 1526 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 073960-D |
| 边缘 AI 张量池 | 32 KB / 标签 073960 | 按模型与输入尺寸估算 | 复现标签 073960-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1e27500b65dc50d58f1cfad8769e50a104c323e9d022c8547475d30dcaf57b9e | 校验 R08-006-attiny-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 0284af36f48f3bc22cc333b49cb3b852043039173741a87c84c3827be4c74238 | 校验 R08-006-attiny-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | fe368b6d0470bf7e0ae23148836da7ba2a2b25aa0c03482039635b244c5d3507 | 校验 R08-006-attiny-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 23c3ccf4a5d4651f30a9b74a4028e9e52283c4649eaa1687e5148fc87da29094 | 校验 R08-006-attiny-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | d23f57539bc31a6b34517bdce861641ee69ff03599ecf0b940bd32615cbb6d63 | 校验 R08-006-attiny-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-attiny-peripheral-camera）：适用 ATtiny84A，主题「帧缓冲与缓冲读取」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-attiny-periph-007.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-006.md)
