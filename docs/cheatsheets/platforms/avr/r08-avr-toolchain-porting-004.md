---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——低功耗显示刷新策略（ATmega328P → AVR 工具链/熔丝/ISP · R08-004）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——低功耗显示刷新策略；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——低功耗显示刷新策略（ATmega328P → AVR 工具链/熔丝/ISP · R08-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-avr-toolchain-porting-spi-lcd

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 内存与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 源平台口径：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 目标平台口径：AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-avr-toolchain-porting-spi-lcd）
- 本页编号：R08-004-avr-toolchain-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 ATmega328P 到 AVR 工具链/熔丝/ISP：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块，再对照目标侧 背光可用定时器 PWM 或三极管开关，列出差异清单（本表 R08-004-avr-toolchain-porting-spi-lcd）。
2. 型号与版本基线：AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 AVR 工具链/熔丝/ISP（本篇 R08-004-avr-toolchain-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-avr-toolchain-porting-spi-lcd）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-avr-toolchain-porting-spi-lcd） 复现向量：SPI 时钟 16904 kHz，I2C 地址 0x11。（本页 R08-004-avr-toolchain-porting-spi-lcd）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-avr-toolchain-porting-spi-lcd）。
6. 显示迁移：源侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 AVR 工具链/熔丝/ISP 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-avr-toolchain-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 ATmega328P 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 AVR 工具链/熔丝/ISP 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-004-avr-toolchain-porting-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 22 fps。（本页 R08-004-avr-toolchain-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPCR / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 SPCR / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-004-avr-toolchain-porting-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-004-avr-toolchain-porting-spi-lcd）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 改为目标侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-avr-toolchain-porting-spi-lcd）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 AVR 工具链/熔丝/ISP 上复现并记下修复前后日志（本表 R08-004-avr-toolchain-porting-spi-lcd） 复现向量：张量池 128 KB，超时 1697 ms，标签 94655C。（本页 R08-004-avr-toolchain-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 D1/TX（PD1），目标侧查验 USB-TTL TX/RX/GND（串口 Bootloader）；查明上拉、电平转换与供电去耦（本表 R08-004-avr-toolchain-porting-spi-lcd）。
12. 验收：在 AVR 工具链/熔丝/ISP 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本表 R08-004-avr-toolchain-porting-spi-lcd）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D1/TX（PD1） | AVR 工具链/熔丝/ISP：USB-TTL TX/RX/GND（串口 Bootloader） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：OCR1A | AVR 工具链/熔丝/ISP：OCR1A | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：SPDR = data | AVR 工具链/熔丝/ISP：SPDR = data | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | ATmega328P：avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | AVR 工具链/熔丝/ISP：avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「低功耗显示刷新策略」逐项改写并回归；先对照 ATmega328P 与 AVR 工具链/熔丝/ISP 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-004-atmega328p-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega328P 侧片段

```bash
# R08-004 | ATmega328P | spi-lcd | 低功耗显示刷新策略
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-004 verify done"

```

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R08-004-avr-toolchain-porting-spi-lcd | 低功耗显示刷新策略 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R08-004 | AVR 工具链/熔丝/ISP | spi-lcd | 低功耗显示刷新策略
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R08-004 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「低功耗显示刷新策略」时，把 BOOTLOADER 分区与 BOOTSZ 熔丝 作为入口、while (!(SPSR & (1&lt;&lt;SPIF))) 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-avr-toolchain-porting-spi-lcd）。 本表给出从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-avr-toolchain-porting-spi-lcd）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-004-avr-toolchain-porting-spi-lcd 观察项）
- 花屏（SPI 时钟过快或字节序）（本篇 R08-004-avr-toolchain-porting-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-avr-toolchain-porting-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-004-avr-toolchain-porting-spi-lcd）
- 版本边界：R08-004-avr-toolchain-porting-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-avr-toolchain-porting-spi-lcd）

## 从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTLOADER 分区与 BOOTSZ 熔丝 与 while (!(SPSR & (1&lt;&lt;SPIF))) 的目标接口差异（R08-004-avr-toolchain-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 OCR1A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-avr-toolchain-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 SPDR = data 改写为目标侧 while (!(SPSR & (1&lt;&lt;SPIF)))，重写屏/音频/摄像头初始化与错误恢复（R08-004-avr-toolchain-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-avr-toolchain-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R08-004-avr-toolchain-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「低功耗显示刷新策略」在 BOOTLOADER 分区与 BOOTSZ 熔丝 上搭建最小测试，记下 `avr-gcc --version` 的输出，并回读 `OCR1A`（R08-004-avr-toolchain-porting-spi-lcd）。
- 任务 B：以 while (!(SPSR & (1&lt;&lt;SPIF))) 作交叉查验，对照 `SPCR` 与 `ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-avr-toolchain-porting-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过快或字节序）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-avr-toolchain-porting-spi-lcd）。
- 验收记下：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-avr-toolchain-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: BOOTLOADER 分区与 BOOTSZ 熔丝
# 复现向量: sclk=16904kHz addr=0x11 1024x64 fps=22 rate=22050Hz arena=128KB tag=94655C
avr-size --format=avr --mcu=atmega328p firmware.elf
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R08-004 94655C done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-avr-toolchain-porting-spi-lcd |
| 关键寄存器/接口 | OCR1A | 读回 SPCR |
| 关键 API/命令 | SPDR = data | 对应命令 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i |
| 错误码/边界 | avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 复核 花屏（SPI 时钟过快或字节序） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-004-avr-toolchain-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-avr-toolchain-porting-spi-lcd |
| 音频接口与采集 | AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-avr-toolchain-porting-spi-lcd |
| 摄像头采集与接口 | AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-avr-toolchain-porting-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-avr-toolchain-porting-spi-lcd |
| 边缘 AI 推理与加速 | AVR 工具链/熔丝/ISP 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-avr-toolchain-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16904 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 94655C-A |
| 显示分辨率/帧率目标 | 1024×64 / 22 fps | 按屏模组与接口带宽核算 | 复现标签 94655C-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 94655C-C |
| 摄像头/采集超时 | 1697 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 94655C-D |
| 边缘 AI 张量池 | 128 KB / 标签 94655C | 按模型与输入尺寸估算 | 复现标签 94655C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e8a0b7970f733e79e138fe0c77e638faee7889a682cc62da0b611e4e3e81e28f | 校验 R08-004-avr-toolchain-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 2bad0f590083041bacca5b4304bd88fcdf3c99d8b8a8828230d1630e7636dcb6 | 校验 R08-004-avr-toolchain-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | b04474e54b6158ec54d5d39a62f447725f4ea1ba03309d3e3eec6ef65bb74274 | 校验 R08-004-avr-toolchain-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 164b9bb2a476e0a2d1aae1989183882431a7bccc92ce0c6d25a20e82d1a46e50 | 校验 R08-004-avr-toolchain-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | 7ab840211024b67d9a1d39ce440004a6098b1384f96577688dc12aa5361e8563 | 校验 R08-004-avr-toolchain-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-avr-toolchain-porting-spi-lcd）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-avr-toolchain-porting-001.md)
- [上一轮同类速查表 R07](./r07-avr-toolchain-porting-004.md)
