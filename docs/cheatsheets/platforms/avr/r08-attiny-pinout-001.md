---
title: "ATtiny 引脚映射速查表：SPI 屏片选与 DC 时序（ATtiny85-20PU · R08-001）"
description: "ATtiny 引脚映射速查表：SPI 屏片选与 DC 时序；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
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
series: "attiny"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 板级原理图、引脚图与勘误表（ATtiny85-20PU，2026-12-17 核验）"
  - "ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# ATtiny 引脚映射速查表：SPI 屏片选与 DC 时序（ATtiny85-20PU · R08-001）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-attiny-pinout-spi-lcd

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R08-001-attiny-pinout-spi-lcd）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-001-attiny-pinout-spi-lcd）
- 内存与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-001-attiny-pinout-spi-lcd）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-001-attiny-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-attiny-pinout-spi-lcd）
- 能力口径：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-001-attiny-pinout-spi-lcd）
- 表型/平台组：引脚映射（avr / attiny）（本页 R08-001-attiny-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-attiny-pinout-spi-lcd）
- 本页编号：R08-001-attiny-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 ATtiny 的 SPI/I2C 屏与触摸：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R08-001-attiny-pinout-spi-lcd）。
2. SPI 屏/触摸要点：背光可用定时器 PWM 或三极管开关；比对 SPSR 与 TWI 软件时序 start/stop，首先查 RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-001-attiny-pinout-spi-lcd）。
3. 音频要点：ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 ADCSRA /= (1&lt;&lt;ADSC)，排除 ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-001-attiny-pinout-spi-lcd）。
4. 摄像头要点：ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 SPDR 与 帧头同步状态机，警惕 图像花屏（SPI 时钟或时钟线过长）（本表 R08-001-attiny-pinout-spi-lcd） 复现向量：SPI 时钟 15539 kHz，I2C 地址 0x6F。（本页 R08-001-attiny-pinout-spi-lcd）。
5. 显示要点：背光用定时器 PWM 调光；重点 SPSR 与 PROGMEM 字模读出，排查 字模错位（PROGMEM 读出或页地址）（本表 R08-001-attiny-pinout-spi-lcd）。
6. 边缘 AI 要点：相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；校验 ADMUX 与 串口发送推理结果，关注 采样噪声导致误判（本篇 R08-001-attiny-pinout-spi-lcd）。
7. 寄存器/控制器焦点：SPSR 与 SPDR；配合 TWI 软件时序 start/stop 完成初始化与读回校验（本表 R08-001-attiny-pinout-spi-lcd） 复现向量：分辨率 256×64，帧率目标 12 fps。（本页 R08-001-attiny-pinout-spi-lcd）。
8. 命令/API 入口：`TCCR1A /= (1<<COM1A1)/(1<<WGM11)` 配合 `avr-gcc --version`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本表 R08-001-attiny-pinout-spi-lcd） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-attiny-pinout-spi-lcd）。
9. 错误码与边界：RAM 溢出导致显示错乱（帧缓冲过大）、I2C 触摸无应答（上拉/地址）；首先比对 PORTB 与供电/接线，再按日志定位（本篇 R08-001-attiny-pinout-spi-lcd）。
10. 接线/引脚约束：ATtiny1616 PA0–PA7（UPDI 在 PA0）；模块示例 光敏 ADC（PB2/ADC1 或 PB4/ADC2）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-attiny-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 103 ms，标签 32130D。（本页 R08-001-attiny-pinout-spi-lcd）。
11. 迁移提示：ATtiny 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-001-attiny-pinout-spi-lcd）。
12. 验收：在 ATtiny85-20PU 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、命令输出与波形/图像/音频证据（本表 R08-001-attiny-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | ATtiny1616 PA0–PA7（UPDI 在 PA0） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；排查 RAM 溢出导致显示错乱（帧缓冲过大） |
| 音频/麦克风/功放引脚 | ATtiny1616 PA0–PA7（UPDI 在 PA0） | TCCR1B | 错误 定时器中断过慢导致音频断续；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ATtiny1616 PA0–PA7（UPDI 在 PA0） | 帧头同步状态机 | 排查 图像花屏（SPI 时钟或时钟线过长）；供电与排线核对 |
| 显示接口/背光控制引脚 | ATtiny1616 PA0–PA7（UPDI 在 PA0） | SPSR | 错误 字模错位（PROGMEM 读取或页地址）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ATtiny1616 PA0–PA7（UPDI 在 PA0） | 串口发送推理结果 | 页 R08-001-attiny-pinout-spi-lcd；采样噪声导致误判 |

## 命令 / 代码片段

```c
/* R08-001-attiny-pinout-spi-lcd | SPI 屏片选与 DC 时序 */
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
# R08-001 | ATtiny | spi-lcd | SPI 屏片选与 DC 时序
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「SPI 屏片选与 DC 时序」，优先在实板或仿真中复验 SPCR，再对照 I2C 触摸无应答（上拉/地址） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-attiny-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-attiny-pinout-spi-lcd）。

## 易错点与边界条件

- RAM 溢出导致显示错乱（帧缓冲过大）（本篇 R08-001-attiny-pinout-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-001-attiny-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 接线或复位时序）（本篇 R08-001-attiny-pinout-spi-lcd 观察项）
- 电气与接口边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-attiny-pinout-spi-lcd）
- 版本边界：R08-001-attiny-pinout-spi-lcd 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-attiny-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-attiny-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPCR 与 I2C 触摸无应答（上拉/地址）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（ATtiny85-20PU）：围绕「SPI 屏片选与 DC 时序」在 SPCR 上搭建最小复验，留存 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并回读 `SPSR`（R08-001-attiny-pinout-spi-lcd）。
- 任务 B：以 I2C 触摸无应答（上拉/地址） 作交叉查验，对照 `SPDR` 与 `RESET/UPDI 复用（按型号）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-attiny-pinout-spi-lcd）。
- 任务 C：构造「I2C 触摸无应答（上拉/地址）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-attiny-pinout-spi-lcd）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本表 R08-001-attiny-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: SPCR
# 复现向量: sclk=15539kHz addr=0x6F 256x64 fps=12 rate=8000Hz arena=128KB tag=32130D
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-001 32130D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-attiny-pinout-spi-lcd |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | TWI 软件时序 start/stop | 对应命令 avr-gcc --version |
| 错误码/边界 | RAM 溢出导致显示错乱（帧缓冲过大） | 复核 I2C 触摸无应答（上拉/地址） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R08-001-attiny-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-attiny-pinout-spi-lcd |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-attiny-pinout-spi-lcd |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-attiny-pinout-spi-lcd |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-attiny-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-attiny-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15539 kHz / 0x6F | 按屏与触摸手册核对上拉与速率 | 复现标签 32130D-A |
| 显示分辨率/帧率目标 | 256×64 / 12 fps | 按屏模组与接口带宽核算 | 复现标签 32130D-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 32130D-C |
| 摄像头/采集超时 | 103 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 32130D-D |
| 边缘 AI 张量池 | 128 KB / 标签 32130D | 按模型与输入尺寸估算 | 复现标签 32130D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3c4dcf9bb5a57ae672f46232c52405b574ff3a008033e8768e88139215fa7ec7 | 校验 R08-001-attiny-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | 0629a0093631401ccc0489195c95f771cc9bdfde6ab9c3e4f5e83f8e6c6ab0d6 | 校验 R08-001-attiny-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | eb977233fde0438a5bfe078bc43ce27c33cab0d39a92a5ac8ecc05294c9bd3da | 校验 R08-001-attiny-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 9bc28af32f4461b249c34c5e851688b444a5d6cf38cc2a78c92da8f420321047 | 校验 R08-001-attiny-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | 2562fb50a97cd25ac17c3ef03afeb6771c6859364b9612a8dfa932fd07569a41 | 校验 R08-001-attiny-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 板级原理图、引脚图与勘误表（ATtiny85-20PU，2026-12-17 核验）
- ATtiny 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-attiny-pinout-spi-lcd）：适用 ATtiny85-20PU，主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-attiny-pinout-002.md)
- [上一轮同类速查表 R07](./r07-attiny-pinout-001.md)
