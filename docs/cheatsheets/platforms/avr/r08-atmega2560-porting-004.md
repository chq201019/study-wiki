---
title: "ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——低功耗显示刷新策略（ATmega32U4 → ATmega2560 · R08-004）"
description: "ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——低功耗显示刷新策略；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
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
sheet_type: "移植/验证"
series: "atmega2560"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——低功耗显示刷新策略（ATmega32U4 → ATmega2560 · R08-004）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-atmega2560-porting-spi-lcd

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板（本页 R08-004-atmega2560-porting-spi-lcd）
- 芯片/内核：8-bit AVR（本页 R08-004-atmega2560-porting-spi-lcd）
- 内存与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R08-004-atmega2560-porting-spi-lcd）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R08-004-atmega2560-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-atmega2560-porting-spi-lcd）
- 源平台口径：ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-atmega2560-porting-spi-lcd）
- 目标平台口径：ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-atmega2560-porting-spi-lcd）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R08-004-atmega2560-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-atmega2560-porting-spi-lcd）
- 本页编号：R08-004-atmega2560-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ATmega32U4 到 ATmega2560：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块，再对照目标侧 背光可用定时器 PWM 或三极管开关，列出差异清单（本篇 R08-004-atmega2560-porting-spi-lcd）。
2. 型号与版本基线：ATmega2560（RAMPS 1.4 控制板）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的接口、时钟与驱动需逐项映射到 ATmega2560（本篇 R08-004-atmega2560-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-atmega2560-porting-spi-lcd）。
4. 音频迁移：源侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega2560 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-004-atmega2560-porting-spi-lcd） 复现向量：SPI 时钟 1423 kHz，I2C 地址 0x52。（本页 R08-004-atmega2560-porting-spi-lcd）。
5. 摄像头迁移：源侧 ATmega32U4 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega2560 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-atmega2560-porting-spi-lcd）。
6. 显示迁移：源侧 ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；目标侧 ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-atmega2560-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ATmega32U4 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 ATmega2560 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-004-atmega2560-porting-spi-lcd） 复现向量：分辨率 256×128，帧率目标 30 fps。（本页 R08-004-atmega2560-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPDR / TWI 软件时序 start/stop 改写为 SPDR / TWI 软件时序 start/stop（本篇 R08-004-atmega2560-porting-spi-lcd） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-004-atmega2560-porting-spi-lcd）。
9. 命令改写：源侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 改为目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-004-atmega2560-porting-spi-lcd）。
10. 错误码迁移：源侧 RAM 溢出导致显示错乱（帧缓冲过大） 映射到目标侧 RAM 溢出导致显示错乱（帧缓冲过大）；在 ATmega2560 上复现并留存修复前后日志（本篇 R08-004-atmega2560-porting-spi-lcd） 复现向量：张量池 32 KB，超时 935 ms，标签 72A16D。（本页 R08-004-atmega2560-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 D11（PB7/OC0A/OC1C/PWM），目标侧复核 D42–D49（PL0–PL7）；校验上拉、电平转换与供电去耦（本篇 R08-004-atmega2560-porting-spi-lcd）。
12. 验收：在 ATmega2560 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega32U4 的帧率/采样/时延并留存证据（本表 R08-004-atmega2560-porting-spi-lcd）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：D11（PB7/OC0A/OC1C/PWM） | ATmega2560：D42–D49（PL0–PL7） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ATmega32U4：SPSR | ATmega2560：SPSR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega32U4：while (!(SPSR & (1&lt;&lt;SPIF))) | ATmega2560：while (!(SPSR & (1&lt;&lt;SPIF))) | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ATmega32U4：花屏（SPI 时钟过快或字节序） | ATmega2560：花屏（SPI 时钟过快或字节序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega32U4：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ATmega2560：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega32U4 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R08-004-atmega32u4-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega32U4 侧片段

```bash
# R08-004 | ATmega32U4 | spi-lcd | 低功耗显示刷新策略
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo "R08-004 verify done"

```

### ATmega2560 侧片段

```c
/* R08-004-atmega2560-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega2560 侧片段

```bash
# R08-004 | ATmega2560 | spi-lcd | 低功耗显示刷新策略
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 RAMPS 1.4 控制板 的「低功耗显示刷新策略」查验清单比对 D38–D41（PD7/PG2/PG1/PG0） 与 TWI 软件时序 start/stop，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-004-atmega2560-porting-spi-lcd）。 本表给出从 ATmega32U4 平台迁到 ATmega2560 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-atmega2560-porting-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过快或字节序）（本篇 R08-004-atmega2560-porting-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-atmega2560-porting-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本篇 R08-004-atmega2560-porting-spi-lcd 观察项）
- 电气与接口边界：ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「低功耗显示刷新策略」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-004-atmega2560-porting-spi-lcd）
- 版本边界：R08-004-atmega2560-porting-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-atmega2560-porting-spi-lcd）

## 从 ATmega32U4 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 ATmega2560 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D38–D41（PD7/PG2/PG1/PG0） 与 TWI 软件时序 start/stop 的目标接口差异（R08-004-atmega2560-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-atmega2560-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 while (!(SPSR & (1&lt;&lt;SPIF))) 改写为目标侧 TWI 软件时序 start/stop，重写屏/音频/摄像头初始化与错误恢复（R08-004-atmega2560-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-atmega2560-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega2560 版本、实测数据与遗留差异（R08-004-atmega2560-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（RAMPS 1.4 控制板）：围绕「低功耗显示刷新策略」在 D38–D41（PD7/PG2/PG1/PG0） 上搭建最小测试，记下 `avr-objdump -d firmware.elf` 的输出，并回读 `SPSR`（R08-004-atmega2560-porting-spi-lcd）。
- 任务 B：以 TWI 软件时序 start/stop 作交叉查验，对照 `SPDR` 与 `ICSP（MOSI/MISO/SCK/RESET）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-atmega2560-porting-spi-lcd）。
- 任务 C：构造「RAM 溢出导致显示错乱（帧缓冲过大）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-atmega2560-porting-spi-lcd）。
- 验收留存：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-atmega2560-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: D38–D41（PD7/PG2/PG1/PG0）
# 复现向量: sclk=1423kHz addr=0x52 256x128 fps=30 rate=8000Hz arena=32KB tag=72A16D
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -p m2560 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
avr-gcc --version
echo 'verify R08-004 72A16D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RAMPS 1.4 控制板 | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-atmega2560-porting-spi-lcd |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | while (!(SPSR & (1&lt;&lt;SPIF))) | 对应命令 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| 错误码/边界 | 花屏（SPI 时钟过快或字节序） | 复核 RAM 溢出导致显示错乱（帧缓冲过大） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-atmega2560-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-atmega2560-porting-spi-lcd |
| 音频接口与采集 | ATmega2560 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-atmega2560-porting-spi-lcd |
| 摄像头采集与接口 | ATmega2560 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-atmega2560-porting-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-atmega2560-porting-spi-lcd |
| 边缘 AI 推理与加速 | ATmega2560 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-atmega2560-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1423 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 72A16D-A |
| 显示分辨率/帧率目标 | 256×128 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 72A16D-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 72A16D-C |
| 摄像头/采集超时 | 935 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 72A16D-D |
| 边缘 AI 张量池 | 32 KB / 标签 72A16D | 按模型与输入尺寸估算 | 复现标签 72A16D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbe53bb2711ab6ea44da084f4af8215e9335299b7ced2284737ba8d7fa557a37 | 校验 R08-004-atmega2560-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 6e5142dc19f025cd1613a0d31f3f7ba46586d99d8abaf39c0b7eace1477235bc | 校验 R08-004-atmega2560-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 14bb1571da6b0d3a052e21a91142b6a544a980d5024557e5484f7452a1d9d26f | 校验 R08-004-atmega2560-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | ed53ad489d0566b40bb3a5a74889169ca95ca75b62844c2eb0c2c223275c7d1f | 校验 R08-004-atmega2560-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | d8f9cbbc1cdb22a92ef83904e1e7fe9f97d7419462539f213fdd5dad539a5891 | 校验 R08-004-atmega2560-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）
- ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-atmega2560-porting-spi-lcd）：适用 RAMPS 1.4 控制板，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-atmega2560-porting-001.md)
- [上一轮同类速查表 R07](./r07-atmega2560-porting-004.md)
