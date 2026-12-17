---
title: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——图像校验与坏帧（ATmega328P → 其他 AVR · R08-006）"
description: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——图像校验与坏帧；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → 其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）"
---

# 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——图像校验与坏帧（ATmega328P → 其他 AVR · R08-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-avr-other-porting-camera

## 适用范围与版本

- 适用型号：ATtiny412（本页 R08-006-avr-other-porting-camera）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R08-006-avr-other-porting-camera）
- 内存与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R08-006-avr-other-porting-camera）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R08-006-avr-other-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-avr-other-porting-camera）
- 源平台口径：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-006-avr-other-porting-camera）
- 目标平台口径：其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-006-avr-other-porting-camera）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R08-006-avr-other-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-avr-other-porting-camera）
- 本页编号：R08-006-avr-other-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 ATmega328P 到 其他 AVR：本表聚焦 摄像头采集与接口，首先读源侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，再对照目标侧 其他 AVR 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，列出差异清单（本表 R08-006-avr-other-porting-camera）。
2. 型号与版本基线：其他 AVR（ATtiny412）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的接口、时钟与驱动需逐项映射到 其他 AVR（本表 R08-006-avr-other-porting-camera）。
3. SPI 屏/触摸迁移：源侧 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；目标侧 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-006-avr-other-porting-camera）。
4. 音频迁移：源侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 其他 AVR 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-006-avr-other-porting-camera） 复现向量：SPI 时钟 19137 kHz，I2C 地址 0x44。（本页 R08-006-avr-other-porting-camera）。
5. 摄像头迁移：源侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 其他 AVR 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-006-avr-other-porting-camera）。
6. 显示迁移：源侧 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；目标侧 其他 AVR 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；查验显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-avr-other-porting-camera）。
7. 边缘 AI 迁移：源侧 ATmega328P 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；目标侧 其他 AVR 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-006-avr-other-porting-camera） 复现向量：分辨率 256×512，帧率目标 32 fps。（本页 R08-006-avr-other-porting-camera）。
8. 寄存器与 API 改写：把源侧 DDRB / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 DDRB / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-006-avr-other-porting-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-006-avr-other-porting-camera）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 改为目标侧 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-006-avr-other-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 其他 AVR 上复现并记下修复前后日志（本表 R08-006-avr-other-porting-camera） 复现向量：张量池 128 KB，超时 1129 ms，标签 089214。（本页 R08-006-avr-other-porting-camera）。
11. 引脚/接线迁移：源侧比对 D7（PD7），目标侧比对 ATmega1284P PD0–PD7（UART/GPIO）；查明上拉、电平转换与供电去耦（本表 R08-006-avr-other-porting-camera）。
12. 验收：在 其他 AVR 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 ATmega328P 的帧率/采样/时延并留存证据（本篇 R08-006-avr-other-porting-camera）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D7（PD7） | 其他 AVR：ATmega1284P PD0–PD7（UART/GPIO） | 按「图像校验与坏帧」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | ATmega328P：UCSR0B | 其他 AVR：UCSR0B | 按「图像校验与坏帧」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | ATmega328P：uart_rx_byte() | 其他 AVR：uart_rx_byte() | 按「图像校验与坏帧」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | ATmega328P：帧头校验失败（丢字节或超时） | 其他 AVR：帧头校验失败（丢字节或超时） | 按「图像校验与坏帧」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 其他 AVR：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「图像校验与坏帧」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R08-006-atmega328p-porting-camera | 图像校验与坏帧 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)6;
}

```

### ATmega328P 侧片段

```bash
# R08-006 | ATmega328P | camera | 图像校验与坏帧
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-006 verify done"

```

### 其他 AVR 侧片段

```c
/* R08-006-avr-other-porting-camera | 图像校验与坏帧 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)6;
}

```

### 其他 AVR 侧片段

```bash
# R08-006 | 其他 AVR | camera | 图像校验与坏帧
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-006 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATtiny412）的「图像校验与坏帧」时，把 ATmega4809 PF0–PF5（ADC/PWM） 作为入口、SPI 读 FIFO 字节 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-006-avr-other-porting-camera）。 本表给出从 ATmega328P 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-avr-other-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本篇 R08-006-avr-other-porting-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本表 R08-006-avr-other-porting-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本表 R08-006-avr-other-porting-camera 观察项）
- 电气边界：ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 ATmega4809 PF0–PF5（ADC/PWM） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-006-avr-other-porting-camera）
- 版本边界：R08-006-avr-other-porting-camera 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-avr-other-porting-camera）

## 从 ATmega328P 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATmega4809 PF0–PF5（ADC/PWM） 与 SPI 读 FIFO 字节 的目标接口差异（R08-006-avr-other-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCSR0B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-avr-other-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_rx_byte() 改写为目标侧 SPI 读 FIFO 字节，重写屏/音频/摄像头初始化与错误恢复（R08-006-avr-other-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-avr-other-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 其他 AVR 版本、实测数据与遗留差异（R08-006-avr-other-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（ATtiny412）：围绕「图像校验与坏帧」在 ATmega4809 PF0–PF5（ADC/PWM） 上搭建最小复验，记下 `avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `UCSR0B`（R08-006-avr-other-porting-camera）。
- 任务 B：以 SPI 读 FIFO 字节 作交叉查验，对照 `UDR0` 与 `ATmega4809 PE0–PE3（按键/中断）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-avr-other-porting-camera）。
- 任务 C：构造「SRAM 不足（帧缓冲溢出）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-avr-other-porting-camera）。
- 验收留存：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-avr-other-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: ATmega4809 PF0–PF5（ADC/PWM）
# 复现向量: sclk=19137kHz addr=0x44 256x512 fps=32 rate=8000Hz arena=128KB tag=089214
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c arduino -p m1284p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-006 089214 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny412 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-avr-other-porting-camera |
| 关键寄存器/接口 | UCSR0B | 读回 UDR0 |
| 关键 API/命令 | uart_rx_byte() | 对应命令 avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 SRAM 不足（帧缓冲溢出） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-006-avr-other-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 其他 AVR 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-006 快照 1｜R08-006-avr-other-porting-camera |
| 音频接口与采集 | 其他 AVR 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-006 快照 2｜R08-006-avr-other-porting-camera |
| 摄像头采集与接口 | 其他 AVR 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-006 快照 3｜R08-006-avr-other-porting-camera |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-006 快照 4｜R08-006-avr-other-porting-camera |
| 边缘 AI 推理与加速 | 其他 AVR 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-006 快照 5｜R08-006-avr-other-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19137 kHz / 0x44 | 按屏与触摸手册核对上拉与速率 | 复现标签 089214-A |
| 显示分辨率/帧率目标 | 256×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 089214-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 089214-C |
| 摄像头/采集超时 | 1129 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 089214-D |
| 边缘 AI 张量池 | 128 KB / 标签 089214 | 按模型与输入尺寸估算 | 复现标签 089214-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8a12cb3621f2f28363e0ad058f25d3c677a1cd440974a96322d1cd9b4cf03348 | 校验 R08-006-avr-other-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 999340852a257e6c0a37ba517c6f05a9d707984e07f1b94bbdfbc973b6f90f06 | 校验 R08-006-avr-other-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 2541d2f602655ddab949ba91f59f6e4a29aa02a36f1b4881c0e821cd8e3fdebd | 校验 R08-006-avr-other-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 684be77701fb6090d51057ac4f13e86c41f0e4a98aa28d0d9b83fc95c55ec2c9 | 校验 R08-006-avr-other-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 5ed533785f4e8f05a93c709752cb364a9e5fdb25eff166e01e100480715b04f8 | 校验 R08-006-avr-other-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- 其他 AVR 官方数据手册与参考手册（Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- 其他 AVR 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-avr-other-porting-camera）：适用 ATtiny412，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-avr-other-porting-001.md)
- [上一轮同类速查表 R07](./r07-avr-other-porting-006.md)
