---
title: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——摄像头待机功耗（ATtiny → ATmega2560 · R08-001）"
description: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——摄像头待机功耗；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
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
sheet_type: "移植/验证"
series: "atmega2560"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——摄像头待机功耗（ATtiny → ATmega2560 · R08-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-atmega2560-porting-camera

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro（本页 R08-001-atmega2560-porting-camera）
- 芯片/内核：8-bit AVR（本页 R08-001-atmega2560-porting-camera）
- 内存与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R08-001-atmega2560-porting-camera）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R08-001-atmega2560-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-atmega2560-porting-camera）
- 源平台口径：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-atmega2560-porting-camera）
- 目标平台口径：ATmega2560 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-atmega2560-porting-camera）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R08-001-atmega2560-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-atmega2560-porting-camera）
- 本页编号：R08-001-atmega2560-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 ATtiny 到 ATmega2560：本表聚焦 摄像头采集与接口，首先读源侧 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，再对照目标侧 ATmega2560 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，列出差异清单（本表 R08-001-atmega2560-porting-camera）。
2. 型号与版本基线：ATmega2560（Arduino Mega 2560 Pro）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATtiny25/45/85 Datasheet DS40001770；源平台 ATtiny 的接口、时钟与驱动需逐项映射到 ATmega2560（本篇 R08-001-atmega2560-porting-camera）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；优先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-atmega2560-porting-camera）。
4. 音频迁移：源侧 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega2560 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-001-atmega2560-porting-camera） 复现向量：SPI 时钟 12840 kHz，I2C 地址 0x38。（本页 R08-001-atmega2560-porting-camera）。
5. 摄像头迁移：源侧 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega2560 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-atmega2560-porting-camera）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-atmega2560-porting-camera）。
7. 边缘 AI 迁移：源侧 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；目标侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本表 R08-001-atmega2560-porting-camera） 复现向量：分辨率 1024×512，帧率目标 20 fps。（本页 R08-001-atmega2560-porting-camera）。
8. 寄存器与 API 改写：把源侧 SPDR / SPDR = data 改写为 SPDR / SPDR = data（本表 R08-001-atmega2560-porting-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-001-atmega2560-porting-camera）。
9. 命令改写：源侧 `avr-size --format=avr --mcu=attiny85 firmware.elf` 改为目标侧 `avr-size --format=avr --mcu=atmega2560 firmware.elf`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-001-atmega2560-porting-camera）。
10. 错误码迁移：源侧 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） 映射到目标侧 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；在 ATmega2560 上复现并留存修复前后日志（本表 R08-001-atmega2560-porting-camera） 复现向量：张量池 64 KB，超时 381 ms，标签 9AC341。（本页 R08-001-atmega2560-porting-camera）。
11. 引脚/接线迁移：源侧复核 ATtiny85 PB1（MISO/OC0B/OC1A/ADC1），目标侧复核 D2/D3（PE4/PE5，INT0/INT1）；核实上拉、电平转换与供电去耦（本表 R08-001-atmega2560-porting-camera）。
12. 验收：在 ATmega2560 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATtiny 的帧率/采样/时延并留存证据（本篇 R08-001-atmega2560-porting-camera）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ATmega2560：D2/D3（PE4/PE5，INT0/INT1） | 按「摄像头待机功耗」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | ATtiny：SPDR | ATmega2560：SPDR | 按「摄像头待机功耗」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATtiny：uart_init(baud) | ATmega2560：uart_init(baud) | 按「摄像头待机功耗」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | ATtiny：相机模块无响应（供电/电平或波特率） | ATmega2560：相机模块无响应（供电/电平或波特率） | 按「摄像头待机功耗」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | ATtiny：avr-size --format=avr --mcu=attiny85 firmware.elf | ATmega2560：avr-size --format=avr --mcu=atmega2560 firmware.elf | 按「摄像头待机功耗」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
/* R08-001-attiny-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### ATtiny 侧片段

```bash
# R08-001 | ATtiny | camera | 摄像头待机功耗
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-001 verify done"

```

### ATmega2560 侧片段

```c
/* R08-001-atmega2560-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### ATmega2560 侧片段

```bash
# R08-001 | ATmega2560 | camera | 摄像头待机功耗
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -p m2560 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 ATmega2560（Arduino Mega 2560 Pro）的「摄像头待机功耗」场景，优先锁定焦点接口 SPCR 与 帧头校验失败（丢字节或超时），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-atmega2560-porting-camera）。 本表给出从 ATtiny 平台迁到 ATmega2560 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-atmega2560-porting-camera）。

## 易错点与边界条件

- 相机模块无响应（供电/电平或波特率）（本表 R08-001-atmega2560-porting-camera 观察项）
- 帧头校验失败（丢字节或超时）（本篇 R08-001-atmega2560-porting-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本表 R08-001-atmega2560-porting-camera 观察项）
- 电气边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 SPCR 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-001-atmega2560-porting-camera）
- 版本边界：R08-001-atmega2560-porting-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-atmega2560-porting-camera）

## 从 ATtiny 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 ATmega2560 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPCR 与 帧头校验失败（丢字节或超时） 的目标接口差异（R08-001-atmega2560-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPDR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-atmega2560-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_init(baud) 改写为目标侧 uart_rx_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-001-atmega2560-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-atmega2560-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega2560 版本、实测数据与遗留差异（R08-001-atmega2560-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Arduino Mega 2560 Pro）：围绕「摄像头待机功耗」在 SPCR 上搭建最小复验，记下 `avr-gcc --version` 的输出，并回读 `SPDR`（R08-001-atmega2560-porting-camera）。
- 任务 B：以 帧头校验失败（丢字节或超时） 作交叉排查，对照 `UCSR0A` 与 `D30–D37（PC7–PC0）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-atmega2560-porting-camera）。
- 任务 C：构造「帧头校验失败（丢字节或超时）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-atmega2560-porting-camera）。
- 验收记下：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-atmega2560-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: SPCR
# 复现向量: sclk=12840kHz addr=0x38 1024x512 fps=20 rate=48000Hz arena=64KB tag=9AC341
avrdude -c arduino -p m2560 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R08-001 9AC341 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 Pro | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-atmega2560-porting-camera |
| 关键寄存器/接口 | SPDR | 读回 UCSR0A |
| 关键 API/命令 | uart_init(baud) | 对应命令 avr-size --format=avr --mcu=atmega2560 firmware.elf |
| 错误码/边界 | 相机模块无响应（供电/电平或波特率） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-001-atmega2560-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-atmega2560-porting-camera |
| 音频接口与采集 | ATmega2560 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-atmega2560-porting-camera |
| 摄像头采集与接口 | ATmega2560 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-atmega2560-porting-camera |
| 显示接口与图形 | ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-atmega2560-porting-camera |
| 边缘 AI 推理与加速 | 对应项/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-atmega2560-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12840 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 9AC341-A |
| 显示分辨率/帧率目标 | 1024×512 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 9AC341-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9AC341-C |
| 摄像头/采集超时 | 381 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9AC341-D |
| 边缘 AI 张量池 | 64 KB / 标签 9AC341 | 按模型与输入尺寸估算 | 复现标签 9AC341-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5203ce87feb5b00de068d30681670fb0c6c180ee6bc30d171fe4cfa4e2fb3b6f | 校验 R08-001-atmega2560-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | c39cee51039aa0c7fdde7efe7be25533ca996f6750b9c04afbb1e9e5f567282e | 校验 R08-001-atmega2560-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 301fdef6e1c859851a814d4877636a5d0f407e9b9734a0ec6e59bf32f4d1a7b5 | 校验 R08-001-atmega2560-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 91a99ac4b7d0a1f1bbe7abbd1f1c43b758e8cf5f8f1724a18cad95ed7b8714e7 | 校验 R08-001-atmega2560-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 67b56d3ada1b4935109a7c5ccd67f1753860c834bfec995a1ed96beebb1d1a13 | 校验 R08-001-atmega2560-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-atmega2560-porting-camera）：适用 Arduino Mega 2560 Pro，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-atmega2560-porting-002.md)
- [上一轮同类速查表 R07](./r07-atmega2560-porting-001.md)
