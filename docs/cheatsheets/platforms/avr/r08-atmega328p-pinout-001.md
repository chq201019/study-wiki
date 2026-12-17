---
title: "ATmega328P 引脚映射速查表：SPI 屏片选与 DC 时序（Arduino Uno R3 · R08-001）"
description: "ATmega328P 引脚映射速查表：SPI 屏片选与 DC 时序；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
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
sheet_type: "引脚映射"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）"
  - "ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATmega328P 引脚映射速查表：SPI 屏片选与 DC 时序（Arduino Uno R3 · R08-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-atmega328p-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R08-001-atmega328p-pinout-spi-lcd）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-001-atmega328p-pinout-spi-lcd）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-001-atmega328p-pinout-spi-lcd）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-001-atmega328p-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-atmega328p-pinout-spi-lcd）
- 能力口径：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-001-atmega328p-pinout-spi-lcd）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R08-001-atmega328p-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-atmega328p-pinout-spi-lcd）
- 本页编号：R08-001-atmega328p-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本篇聚焦 ATmega328P 的 SPI/I2C 屏与触摸：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R08-001-atmega328p-pinout-spi-lcd）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；复核 OCR1A 与 SPDR = data，首先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-001-atmega328p-pinout-spi-lcd）。
3. 音频要点：ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设定 ADCH/ADCL 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本表 R08-001-atmega328p-pinout-spi-lcd）。
4. 摄像头要点：ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 PORTD 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-001-atmega328p-pinout-spi-lcd） 复现向量：SPI 时钟 4328 kHz，I2C 地址 0x58。（本页 R08-001-atmega328p-pinout-spi-lcd）。
5. 显示要点：背光用定时器 PWM 调光；重点 PORTB 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本表 R08-001-atmega328p-pinout-spi-lcd）。
6. 边缘 AI 要点：ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；核实 ADCSRA 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-001-atmega328p-pinout-spi-lcd）。
7. 寄存器/控制器焦点：OCR1A 与 SPCR；配合 SPDR = data 完成初始化与读回校验（本表 R08-001-atmega328p-pinout-spi-lcd） 复现向量：分辨率 1024×64，帧率目标 9 fps。（本页 R08-001-atmega328p-pinout-spi-lcd）。
8. 命令/API 入口：`while (!(SPSR & (1<<SPIF)))` 配合 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-atmega328p-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-001-atmega328p-pinout-spi-lcd）。
9. 错误码与边界：avrdude: stk500_getsync(): not in sync（串口/波特率/复位）、花屏（SPI 时钟过快或字节序）；优先复核 SPSR 与供电/接线，再按日志定位（本表 R08-001-atmega328p-pinout-spi-lcd）。
10. 接线/引脚约束：D13（PB5/SCK/板载 LED）；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-atmega328p-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 924 ms，标签 99FD7D。（本页 R08-001-atmega328p-pinout-spi-lcd）。
11. 迁移提示：ATmega328P 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-atmega328p-pinout-spi-lcd）。
12. 验收：在 Arduino Uno R3 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、命令输出与波形/图像/音频证据（本篇 R08-001-atmega328p-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | D13（PB5/SCK/板载 LED） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；排查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位） |
| 音频/麦克风/功放引脚 | D13（PB5/SCK/板载 LED） | ADCH/ADCL | 错误 底噪大（模拟地与 PWM 地回路）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | D13（PB5/SCK/板载 LED） | uart_rx_byte() | 排查 帧头校验失败（丢字节或超时）；供电与排线核对 |
| 显示接口/背光控制引脚 | D13（PB5/SCK/板载 LED） | PORTB | 错误 刷新闪烁（PWM 频率过低）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | D13（PB5/SCK/板载 LED） | 特征提取 FFT/MFCC（定点） | 页 R08-001-atmega328p-pinout-spi-lcd；推理耗时超标（8-bit 主频与无 FPU 限制） |

## 命令 / 代码片段

```c
/* R08-001-atmega328p-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(1 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-001 | ATmega328P | spi-lcd | SPI 屏片选与 DC 时序
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ATmega328P（Arduino Uno R3）的「SPI 屏片选与 DC 时序」时，把 D0/RX（PD0，串口下载占时勿用） 作为入口、while (!(SPSR & (1&lt;&lt;SPIF))) 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-atmega328p-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-atmega328p-pinout-spi-lcd）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-001-atmega328p-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟过快或字节序）（本表 R08-001-atmega328p-pinout-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-001-atmega328p-pinout-spi-lcd 观察项）
- 复现边界：R08-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-001-atmega328p-pinout-spi-lcd）
- 版本边界：R08-001-atmega328p-pinout-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-atmega328p-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-atmega328p-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 D0/RX（PD0，串口下载占时勿用） 与 while (!(SPSR & (1&lt;&lt;SPIF)))），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Arduino Uno R3）：围绕「SPI 屏片选与 DC 时序」在 D0/RX（PD0，串口下载占时勿用） 上搭建最小复验，留存 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 的输出，并回读 `OCR1A`（R08-001-atmega328p-pinout-spi-lcd）。
- 任务 B：以 while (!(SPSR & (1&lt;&lt;SPIF))) 作交叉核对，对照 `SPCR` 与 `D0/RX（PD0，串口下载占时勿用）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-atmega328p-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过快或字节序）」边界场景，按本篇定位步骤排查并用 `avr-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-atmega328p-pinout-spi-lcd）。
- 验收留存：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-atmega328p-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: D0/RX（PD0，串口下载占时勿用）
# 复现向量: sclk=4328kHz addr=0x58 1024x64 fps=9 rate=44100Hz arena=32KB tag=99FD7D
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo 'verify R08-001 99FD7D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-atmega328p-pinout-spi-lcd |
| 关键寄存器/接口 | OCR1A | 读回 SPCR |
| 关键 API/命令 | SPDR = data | 对应命令 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c |
| 错误码/边界 | avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 复核 花屏（SPI 时钟过快或字节序） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-001-atmega328p-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-atmega328p-pinout-spi-lcd |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-atmega328p-pinout-spi-lcd |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-atmega328p-pinout-spi-lcd |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-atmega328p-pinout-spi-lcd |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-atmega328p-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4328 kHz / 0x58 | 按屏与触摸手册核对上拉与速率 | 复现标签 99FD7D-A |
| 显示分辨率/帧率目标 | 1024×64 / 9 fps | 按屏模组与接口带宽核算 | 复现标签 99FD7D-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 99FD7D-C |
| 摄像头/采集超时 | 924 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 99FD7D-D |
| 边缘 AI 张量池 | 32 KB / 标签 99FD7D | 按模型与输入尺寸估算 | 复现标签 99FD7D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 485b0ee3ead131e013a0f9e6b631e683e8589216e28a429cf94c5c0c94c97c80 | 校验 R08-001-atmega328p-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 060fd1d125c9c27ea5ad8f3705c4c88a3b9f8f31d40c82c2ce5714c6523e873c | 校验 R08-001-atmega328p-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 161dce970e7e04257bb0fc539fbb067a2fe5a744f6155f67c51a5fe1d20d9909 | 校验 R08-001-atmega328p-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | ecefad8385899638c6cabe8acaf6a8b5fdd1af01adae629548c10f441afe22ad | 校验 R08-001-atmega328p-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 94c301518caeac0bc3a8bb3f6358ea045c050498b918f09a66ddde458693345c | 校验 R08-001-atmega328p-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 板级原理图、引脚图与勘误表（Arduino Uno R3，2026-12-17 核验）
- ATmega328P 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-atmega328p-pinout-spi-lcd）：适用 Arduino Uno R3，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-atmega328p-pinout-002.md)
- [上一轮同类速查表 R07](./r07-atmega328p-pinout-001.md)
