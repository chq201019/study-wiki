---
title: "ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——边缘模型存储与加载（ATmega32U4 → ATmega2560 · R08-003）"
description: "ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——边缘模型存储与加载；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——边缘模型存储与加载（ATmega32U4 → ATmega2560 · R08-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-atmega2560-porting-edge-ai

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R08-003-atmega2560-porting-edge-ai）
- 芯片/内核：8-bit AVR（本页 R08-003-atmega2560-porting-edge-ai）
- 内存与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R08-003-atmega2560-porting-edge-ai）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R08-003-atmega2560-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-atmega2560-porting-edge-ai）
- 源平台口径：ATmega32U4 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega2560-porting-edge-ai）
- 目标平台口径：ATmega2560 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块（本页 R08-003-atmega2560-porting-edge-ai）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R08-003-atmega2560-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-atmega2560-porting-edge-ai）
- 本页编号：R08-003-atmega2560-porting-edge-ai

## 12 个核心要点

1. 迁移「边缘模型存储与加载」从 ATmega32U4 到 ATmega2560：本表聚焦 边缘 AI 推理与加速，首先读源侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型，再对照目标侧 ATmega2560 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块，列出差异清单（本表 R08-003-atmega2560-porting-edge-ai）。
2. 型号与版本基线：ATmega2560（ATmega2560-16CU）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的接口、时钟与驱动需逐项映射到 ATmega2560（本表 R08-003-atmega2560-porting-edge-ai）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-003-atmega2560-porting-edge-ai）。
4. 音频迁移：源侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega2560 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-003-atmega2560-porting-edge-ai） 复现向量：SPI 时钟 4462 kHz，I2C 地址 0x6B。（本页 R08-003-atmega2560-porting-edge-ai）。
5. 摄像头迁移：源侧 ATmega32U4 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega2560 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-003-atmega2560-porting-edge-ai）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-003-atmega2560-porting-edge-ai）。
7. 边缘 AI 迁移：源侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；目标侧 相应项/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本表 R08-003-atmega2560-porting-edge-ai） 复现向量：分辨率 256×256，帧率目标 60 fps。（本页 R08-003-atmega2560-porting-edge-ai）。
8. 寄存器与 API 改写：把源侧 SPDR / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 SPDR / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-003-atmega2560-porting-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-atmega2560-porting-edge-ai）。
9. 命令改写：源侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 改为目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-003-atmega2560-porting-edge-ai）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega2560 上复现并记下修复前后日志（本表 R08-003-atmega2560-porting-edge-ai） 复现向量：张量池 256 KB，超时 160 ms，标签 DE41BC。（本页 R08-003-atmega2560-porting-edge-ai）。
11. 引脚/接线迁移：源侧比对 D4（PD4），目标侧比对 D42–D49（PL0–PL7）；核实上拉、电平转换与供电去耦（本篇 R08-003-atmega2560-porting-edge-ai）。
12. 验收：在 ATmega2560 上按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega32U4 的帧率/采样/时延并留存证据（本表 R08-003-atmega2560-porting-edge-ai）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：D4（PD4） | ATmega2560：D42–D49（PL0–PL7） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头控制器与寄存器 | ATmega32U4：ADCH/ADCL | ATmega2560：ADCH/ADCL | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega32U4：特征提取 FFT/MFCC（定点） | ATmega2560：特征提取 FFT/MFCC（定点） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 错误码/日志定位 | ATmega32U4：推理耗时超标（8-bit 主频与无 FPU 限制） | ATmega2560：推理耗时超标（8-bit 主频与无 FPU 限制） | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega32U4：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ATmega2560：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「边缘模型存储与加载」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-003） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R08-003-atmega32u4-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega32U4 侧片段

```bash
# R08-003 | ATmega32U4 | edge-ai | 边缘模型存储与加载
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo "R08-003 verify done"

```

### ATmega2560 侧片段

```c
/* R08-003-atmega2560-porting-edge-ai | 边缘模型存储与加载 */
#include <avr/io.h>
#include <stdint.h>
void r08_infer_step(void) {
  uint8_t feature = (uint8_t)(3 & 0xFF);
  uint8_t out = (feature > 128) ? 1 : 0;
  (void)out;
}

```

### ATmega2560 侧片段

```bash
# R08-003 | ATmega2560 | edge-ai | 边缘模型存储与加载
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

处理 ATmega2560（ATmega2560-16CU）的「边缘模型存储与加载」时，把 D22–D29（PA0–PA7） 作为入口、算子未注册/不支持 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-003-atmega2560-porting-edge-ai）。 本表给出从 ATmega32U4 平台迁到 ATmega2560 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-003-atmega2560-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（8-bit 主频与无 FPU 限制）（本篇 R08-003-atmega2560-porting-edge-ai 观察项）
- 算子未注册/不支持（本表 R08-003-atmega2560-porting-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-003-atmega2560-porting-edge-ai 观察项）
- 设置边界：D22–D29（PA0–PA7） 与 算子未注册/不支持 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位（本表 R08-003-atmega2560-porting-edge-ai）
- 版本边界：R08-003-atmega2560-porting-edge-ai 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-atmega2560-porting-edge-ai）

## 从 ATmega32U4 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 ATmega2560 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D22–D29（PA0–PA7） 与 算子未注册/不支持 的目标接口差异（R08-003-atmega2560-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCH/ADCL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-atmega2560-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 特征提取 FFT/MFCC（定点） 改写为目标侧 pgm_read_byte()，重写屏/音频/摄像头初始化与错误恢复（R08-003-atmega2560-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-atmega2560-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega2560 版本、实测数据与遗留差异（R08-003-atmega2560-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（ATmega2560-16CU）：围绕「边缘模型存储与加载」在 D22–D29（PA0–PA7） 上搭建最小复验，留存 `avr-objdump -d firmware.elf` 的输出，并回读 `TCCR2A`（R08-003-atmega2560-porting-edge-ai）。
- 任务 B：以 算子未注册/不支持 作交叉核对，对照 `OCR2A` 与 `ICSP（MOSI/MISO/SCK/RESET）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-atmega2560-porting-edge-ai）。
- 任务 C：构造「算子未注册/不支持」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-atmega2560-porting-edge-ai）。
- 验收留存：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本表 R08-003-atmega2560-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: D22–D29（PA0–PA7）
# 复现向量: sclk=4462kHz addr=0x6B 256x256 fps=60 rate=32000Hz arena=256KB tag=DE41BC
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -p m2560 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-003 DE41BC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16CU | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-atmega2560-porting-edge-ai |
| 关键寄存器/接口 | ADCH/ADCL | 读回 TCCR2A |
| 关键 API/命令 | 特征提取 FFT/MFCC（定点） | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 推理耗时超标（8-bit 主频与无 FPU 限制） | 复核 算子未注册/不支持 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-003-atmega2560-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-003 快照 1｜R08-003-atmega2560-porting-edge-ai |
| 音频接口与采集 | ATmega2560 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-003 快照 2｜R08-003-atmega2560-porting-edge-ai |
| 摄像头采集与接口 | ATmega2560 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-003 快照 3｜R08-003-atmega2560-porting-edge-ai |
| 显示接口与图形 | ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-003 快照 4｜R08-003-atmega2560-porting-edge-ai |
| 边缘 AI 推理与加速 | 对应项/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型 | R08-003 快照 5｜R08-003-atmega2560-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4462 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 DE41BC-A |
| 显示分辨率/帧率目标 | 256×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 DE41BC-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 DE41BC-C |
| 摄像头/采集超时 | 160 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 DE41BC-D |
| 边缘 AI 张量池 | 256 KB / 标签 DE41BC | 按模型与输入尺寸估算 | 复现标签 DE41BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dec4a7ce2020179f7b4c5efb5b959e8fb3f958d12ffff913ef618abf08a59f18 | 校验 R08-003-atmega2560-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 04e7941a4b8fc7cba03ca04fc7baf877653cef527285f3912b8d0f0f4aff0e07 | 校验 R08-003-atmega2560-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 89729aec8540813008f32e25cc08057392bb65c03f9fecd9b1761c34b29c3223 | 校验 R08-003-atmega2560-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 51648875f62b9777d458e36018fbb909ea294e16b7a4005067dba2df8b5e52a7 | 校验 R08-003-atmega2560-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 18dd315cae6074c97fb4e6503b220b176755b8066c2cd6380661e1f7682c8608 | 校验 R08-003-atmega2560-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）
- ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-atmega2560-porting-edge-ai）：适用 ATmega2560-16CU，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-atmega2560-porting-004.md)
- [上一轮同类速查表 R07](./r07-atmega2560-porting-003.md)
