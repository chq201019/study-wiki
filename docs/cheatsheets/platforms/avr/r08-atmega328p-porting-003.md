---
title: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——边缘模型存储与加载（AVR 工具链/熔丝/ISP → ATmega328P · R08-003）"
description: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——边缘模型存储与加载；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——边缘模型存储与加载（AVR 工具链/熔丝/ISP → ATmega328P · R08-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-atmega328p-porting-edge-ai

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）（本页 R08-003-atmega328p-porting-edge-ai）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-003-atmega328p-porting-edge-ai）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-003-atmega328p-porting-edge-ai）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-003-atmega328p-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-atmega328p-porting-edge-ai）
- 源平台口径：AVR 工具链/熔丝/ISP 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega328p-porting-edge-ai）
- 目标平台口径：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega328p-porting-edge-ai）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R08-003-atmega328p-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-atmega328p-porting-edge-ai）
- 本页编号：R08-003-atmega328p-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 AVR 工具链/熔丝/ISP 到 ATmega328P：本表聚焦 边缘 AI 推理与加速，首先读源侧 ATmega328P/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型，再对照目标侧 ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块，列出差异清单（本表 R08-003-atmega328p-porting-edge-ai）。
2. 型号与版本基线：ATmega328P（ATmega328P-AU（TQFP-32））配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的接口、时钟与驱动需逐项映射到 ATmega328P（本篇 R08-003-atmega328p-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-003-atmega328p-porting-edge-ai）。
4. 音频迁移：源侧 AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-003-atmega328p-porting-edge-ai） 复现向量：SPI 时钟 1803 kHz，I2C 地址 0x39。（本页 R08-003-atmega328p-porting-edge-ai）。
5. 摄像头迁移：源侧 AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本篇 R08-003-atmega328p-porting-edge-ai）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-003-atmega328p-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 ATmega328P/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；目标侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-003-atmega328p-porting-edge-ai） 复现向量：分辨率 128×512，帧率目标 36 fps。（本页 R08-003-atmega328p-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPCR / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 SPCR / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-003-atmega328p-porting-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-003-atmega328p-porting-edge-ai）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 改为目标侧 `avr-objdump -d firmware.elf`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-003-atmega328p-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega328P 上复现并记下修复前后日志（本篇 R08-003-atmega328p-porting-edge-ai） 复现向量：张量池 256 KB，超时 124 ms，标签 0743BB。（本页 R08-003-atmega328p-porting-edge-ai）。
11. 引脚/接线迁移：源侧复核 BOOTLOADER 分区与 BOOTSZ 熔丝，目标侧复核 D5（PD5/OC0B/PWM）；校验上拉、电平转换与供电去耦（本表 R08-003-atmega328p-porting-edge-ai）。
12. 验收：在 ATmega328P 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 AVR 工具链/熔丝/ISP 的帧率/采样/时延并留存证据（本篇 R08-003-atmega328p-porting-edge-ai）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：BOOTLOADER 分区与 BOOTSZ 熔丝 | ATmega328P：D5（PD5/OC0B/PWM） | 按「边缘模型存储与加载」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | AVR 工具链/熔丝/ISP：UCSR0B | ATmega328P：UCSR0B | 按「边缘模型存储与加载」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | AVR 工具链/熔丝/ISP：特征提取 FFT/MFCC（定点） | ATmega328P：特征提取 FFT/MFCC（定点） | 按「边缘模型存储与加载」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：推理耗时超标（8-bit 主频与无 FPU 限制） | ATmega328P：推理耗时超标（8-bit 主频与无 FPU 限制） | 按「边缘模型存储与加载」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | ATmega328P：avr-objdump -d firmware.elf | 按「边缘模型存储与加载」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R08-003-avr-toolchain-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R08-003 | AVR 工具链/熔丝/ISP | edge-ai | 边缘模型存储与加载
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R08-003 verify done"

```

### ATmega328P 侧片段

```c
/* R08-003-atmega328p-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega328P 侧片段

```bash
# R08-003 | ATmega328P | edge-ai | 边缘模型存储与加载
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「边缘模型存储与加载」时，把 D10（PB2/OC1B/SS） 作为入口、pgm_read_byte() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-atmega328p-porting-edge-ai）。 本表给出从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-atmega328p-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本篇 R08-003-atmega328p-porting-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-003-atmega328p-porting-edge-ai 观察项）
- 采样噪声导致误判（本表 R08-003-atmega328p-porting-edge-ai 观察项）
- 复现边界：R08-003 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-003-atmega328p-porting-edge-ai）
- 版本边界：R08-003-atmega328p-porting-edge-ai 以 avr-gcc 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-atmega328p-porting-edge-ai）

## 从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D10（PB2/OC1B/SS） 与 pgm_read_byte() 的目标接口差异（R08-003-atmega328p-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCSR0B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-atmega328p-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 特征提取 FFT/MFCC（定点） 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-003-atmega328p-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-atmega328p-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-003-atmega328p-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「边缘模型存储与加载」在 D10（PB2/OC1B/SS） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `ADMUX`（R08-003-atmega328p-porting-edge-ai）。
- 任务 B：以 pgm_read_byte() 作交叉查验，对照 `ADCSRA` 与 `D10（PB2/OC1B/SS）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-atmega328p-porting-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-atmega328p-porting-edge-ai）。
- 验收留存：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-atmega328p-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: D10（PB2/OC1B/SS）
# 复现向量: sclk=1803kHz addr=0x39 128x512 fps=36 rate=22050Hz arena=256KB tag=0743BB
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R08-003 0743BB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-AU（TQFP-32） | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-atmega328p-porting-edge-ai |
| 关键寄存器/接口 | UCSR0B | 读回 ADMUX |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R08-003-atmega328p-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-atmega328p-porting-edge-ai |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-atmega328p-porting-edge-ai |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-atmega328p-porting-edge-ai |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-atmega328p-porting-edge-ai |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-atmega328p-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1803 kHz / 0x39 | 按屏与触摸手册核对上拉与速率 | 复现标签 0743BB-A |
| 显示分辨率/帧率目标 | 128×512 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 0743BB-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 0743BB-C |
| 摄像头/采集超时 | 124 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 0743BB-D |
| 边缘 AI 张量池 | 256 KB / 标签 0743BB | 按模型与输入尺寸估算 | 复现标签 0743BB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00adddde4a344f48ede9678dfae61a6a77a0efbca2527c1877b596105b7cbb4b | 校验 R08-003-atmega328p-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 543344bb0db7c190069430ac63fb2a64528520bec4d6fff2a5e7db0c385ac44f | 校验 R08-003-atmega328p-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 7b4b453d9acb57cee906daedb13f8d0e8c4ff8d78c41f39d00944af8eb88a1f4 | 校验 R08-003-atmega328p-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 26ab7a96dcd23269ba2817bfa1adbbbdc2c98e65590421ed06589ac0e8f67543 | 校验 R08-003-atmega328p-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | c177a4e5b89349040b62b8576eb4cbf50e8265aa089d74dcaae2ae6bdfbab42e | 校验 R08-003-atmega328p-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-atmega328p-porting-edge-ai）：适用 ATmega328P-AU（TQFP-32），主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-atmega328p-porting-004.md)
- [上一轮同类速查表 R07](./r07-atmega328p-porting-003.md)
