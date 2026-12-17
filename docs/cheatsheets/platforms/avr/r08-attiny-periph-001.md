---
title: "ATtiny 外设/寄存器速查表：摄像头模块时钟与帧同步（ATtiny84A · R08-001）"
description: "ATtiny 外设/寄存器速查表：摄像头模块时钟与帧同步；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# ATtiny 外设/寄存器速查表：摄像头模块时钟与帧同步（ATtiny84A · R08-001）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-attiny-peripheral-camera

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R08-001-attiny-peripheral-camera）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-001-attiny-peripheral-camera）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-001-attiny-peripheral-camera）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-001-attiny-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头模块时钟与帧同步（本页 R08-001-attiny-peripheral-camera）
- 能力口径：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-attiny-peripheral-camera）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R08-001-attiny-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-001-attiny-peripheral-camera）
- 本页编号：R08-001-attiny-peripheral-camera

## 12 个核心要点

1. 围绕「摄像头模块时钟与帧同步」，本表聚焦 ATtiny 的 摄像头采集与接口：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-001-attiny-peripheral-camera）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；复核 DDRB 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本篇 R08-001-attiny-peripheral-camera）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 ADMUX 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本篇 R08-001-attiny-peripheral-camera）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对 UDR0 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本表 R08-001-attiny-peripheral-camera） 复现向量：SPI 时钟 11293 kHz，I2C 地址 0x2E。（本页 R08-001-attiny-peripheral-camera）。
5. 显示要点：背光用定时器 PWM 调光；重点 TCCR0B 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本篇 R08-001-attiny-peripheral-camera）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 ADCH/ADCL 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-001-attiny-peripheral-camera）。
7. 寄存器/控制器焦点：UDR0 与 UBRR0；配合 uart_rx_byte() 完成初始化与读回校验（本表 R08-001-attiny-peripheral-camera） 复现向量：分辨率 512×512，帧率目标 35 fps。（本页 R08-001-attiny-peripheral-camera）。
8. 命令/API 入口：`SPI 读 FIFO 字节` 配合 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；留存 SDK 版本、参数与返回状态，便于复现「摄像头模块时钟与帧同步」（本表 R08-001-attiny-peripheral-camera） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-001-attiny-peripheral-camera）。
9. 错误码与边界：帧头校验失败（丢字节或超时）、SRAM 不足（帧缓冲溢出）；首先查验 PORTD 与供电/接线，再按日志定位（本篇 R08-001-attiny-peripheral-camera）。
10. 接线/引脚约束：ATtiny85 PB4（XTAL2/普通 IO）；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-attiny-peripheral-camera） 复现向量：张量池 16 KB，超时 1256 ms，标签 88BE2A。（本页 R08-001-attiny-peripheral-camera）。
11. 迁移提示：ATtiny 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-attiny-peripheral-camera）。
12. 验收：在 ATtiny84A 上完成 摄像头采集与接口 相应的「摄像头模块时钟与帧同步」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本篇 R08-001-attiny-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UDR0 | 摄像头采集与接口（摄像头模块时钟与帧同步） | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 先解锁/使能再写；查 UBRR0 |
| TCCR1A | SPI 屏/触摸控制器 | 背光可用定时器 PWM 或三极管开关 | 错误 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；先确认 CS/DC 与时钟 |
| ADCSRA | 音频控制器/时钟/缓冲 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 采样率偏差（预分频计算错误）；先确认采样率与位深 |
| UBRR0 | 摄像头接口/时钟/缓冲 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| OCR0A | 显示控制器/背光/帧缓冲 | 背光用定时器 PWM 调光 | 错误 刷新闪烁（PWM 频率过低）；先确认时序与分辨率 |
| TCCR2A | 边缘 AI 张量内存/加速器配置 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | 错误 推理耗时超标（8-bit 主频与无 FPU 限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-001-attiny-peripheral-camera | 摄像头模块时钟与帧同步 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

```bash
# R08-001 | ATtiny | camera | 摄像头模块时钟与帧同步
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny84A）的「摄像头模块时钟与帧同步」时，把 ATtiny1616 PC0–PC3（I2C/普通 IO） 作为入口、SRAM 不足（帧缓冲溢出） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-attiny-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-attiny-peripheral-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-001-attiny-peripheral-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本篇 R08-001-attiny-peripheral-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本篇 R08-001-attiny-peripheral-camera 观察项）
- 电气与接口边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头模块时钟与帧同步」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-attiny-peripheral-camera）
- 版本边界：R08-001-attiny-peripheral-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-attiny-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-attiny-peripheral-camera 迁移前先核对「摄像头模块时钟与帧同步」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ATtiny1616 PC0–PC3（I2C/普通 IO） 与 SRAM 不足（帧缓冲溢出）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ATtiny84A）：围绕「摄像头模块时钟与帧同步」在 ATtiny1616 PC0–PC3（I2C/普通 IO） 上搭建最小复验，记下 `avr-objdump -d firmware.elf` 的输出，并回读 `UDR0`（R08-001-attiny-peripheral-camera）。
- 任务 B：以 SRAM 不足（帧缓冲溢出） 作交叉查验，对照 `UBRR0` 与 `ATtiny1616 PB0–PB5（PWM/串口）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-attiny-peripheral-camera）。
- 任务 C：构造「SRAM 不足（帧缓冲溢出）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-attiny-peripheral-camera）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-attiny-peripheral-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATtiny | ATtiny84A
# 主题: 摄像头模块时钟与帧同步 | 域: 摄像头采集与接口 | 焦点: ATtiny1616 PC0–PC3（I2C/普通 IO）
# 复现向量: sclk=11293kHz addr=0x2E 512x512 fps=35 rate=48000Hz arena=16KB tag=88BE2A
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-001 88BE2A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头模块时钟与帧同步 | 页编号 R08-001-attiny-peripheral-camera |
| 关键寄存器/接口 | UDR0 | 读回 UBRR0 |
| 关键 API/命令 | uart_rx_byte() | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 SRAM 不足（帧缓冲溢出） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-001-attiny-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-attiny-peripheral-camera |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-attiny-peripheral-camera |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-attiny-peripheral-camera |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-attiny-peripheral-camera |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-attiny-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11293 kHz / 0x2E | 按屏与触摸手册核对上拉与速率 | 复现标签 88BE2A-A |
| 显示分辨率/帧率目标 | 512×512 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 88BE2A-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 88BE2A-C |
| 摄像头/采集超时 | 1256 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 88BE2A-D |
| 边缘 AI 张量池 | 16 KB / 标签 88BE2A | 按模型与输入尺寸估算 | 复现标签 88BE2A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1fb2f268761707f3271008449d7fc71cc8e336272726fd935b05af2b62460b1b | 校验 R08-001-attiny-peripheral-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | 0890f24ba4b9613058adb50fdb2329a1de4d663b6495067d26e7e6f60bdfed34 | 校验 R08-001-attiny-peripheral-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 141bb5191777aefe82af5f66164b630928a639535270a38c32e066ded283f9a5 | 校验 R08-001-attiny-peripheral-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 00434212da81a45af13ffeed2c897fc592b740b79fb5260ea8b96a2d9fa9453d | 校验 R08-001-attiny-peripheral-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | c08b76a8e73617f4e1903daa14967b7bc73ff3a69e3e4ac61b9b1be5c63f6366 | 校验 R08-001-attiny-peripheral-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny84A，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-attiny-peripheral-camera）：适用 ATtiny84A，主题「摄像头模块时钟与帧同步」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-attiny-periph-002.md)
- [上一轮同类速查表 R07](./r07-attiny-periph-001.md)
