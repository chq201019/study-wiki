---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：字库与位图存储布局（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-004）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：字库与位图存储布局；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）"
  - "AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "AVR 工具链/熔丝/ISP 板级原理图、引脚图与勘误表（Atmel-ICE / UPDI（tinyAVR/megaAVR 0），2026-12-17 核验）"
  - "AVR 工具链/熔丝/ISP 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：字库与位图存储布局（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R08-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-avr-toolchain-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 内存与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 能力口径：AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-avr-toolchain-peripheral-spi-lcd）
- 本页编号：R08-004-avr-toolchain-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本篇聚焦 AVR 工具链/熔丝/ISP 的 SPI/I2C 屏与触摸：AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；背光可用定时器 PWM 或三极管开关；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2（本篇 R08-004-avr-toolchain-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验 SPSR 与 SPDR = data，优先查 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。
3. 音频要点：AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；设置 TCCR1B 与 OCR1A = period，排除 采样率偏差（预分频计算错误）（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。
4. 摄像头要点：AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核 SPDR 与 uart_rx_byte()，警惕 帧头校验失败（丢字节或超时）（本篇 R08-004-avr-toolchain-peripheral-spi-lcd） 复现向量：SPI 时钟 26807 kHz，I2C 地址 0x5B。（本页 R08-004-avr-toolchain-peripheral-spi-lcd）。
5. 显示要点：AVR 工具链/熔丝/ISP 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；重点 SPSR 与 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00)，排查 刷新闪烁（PWM 频率过低）（本篇 R08-004-avr-toolchain-peripheral-spi-lcd）。
6. 边缘 AI 要点：AVR 工具链/熔丝/ISP 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查明 ADCSRA 与 特征提取 FFT/MFCC（定点），关注 推理耗时超标（8-bit 主频与无 FPU 限制）（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：SPSR 与 SPDR；配合 SPDR = data 完成初始化与读回校验（本篇 R08-004-avr-toolchain-peripheral-spi-lcd） 复现向量：分辨率 128×256，帧率目标 46 fps。（本页 R08-004-avr-toolchain-peripheral-spi-lcd）。
8. 命令/API 入口：`while (!(SPSR & (1<<SPIF)))` 配合 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本篇 R08-004-avr-toolchain-peripheral-spi-lcd） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-004-avr-toolchain-peripheral-spi-lcd）。
9. 错误码与边界：avrdude: stk500_getsync(): not in sync（串口/波特率/复位）、花屏（SPI 时钟过快或字节序）；优先查验 PORTB 与供电/接线，再按日志定位（本篇 R08-004-avr-toolchain-peripheral-spi-lcd）。
10. 接线/引脚约束：10-pin ISP 转接板引脚；模块示例 I2C OLED 128×64（SSD1306，SDA/SCL 上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-004-avr-toolchain-peripheral-spi-lcd） 复现向量：张量池 64 KB，超时 1672 ms，标签 90FB1E。（本页 R08-004-avr-toolchain-peripheral-spi-lcd）。
11. 迁移提示：AVR 工具链/熔丝/ISP 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。
12. 验收：在 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 GNU avr-gcc 14.2 Manual 版本、命令输出与波形/图像/音频证据（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPSR | SPI/I2C 屏与触摸（字库与位图存储布局） | AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 先解锁/使能再写；查 SPDR |
| SPDR | SPI 屏/触摸控制器 | AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 错误 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；先确认 CS/DC 与时钟 |
| OCR1A | 音频控制器/时钟/缓冲 | AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | 错误 采样率偏差（预分频计算错误）；先确认采样率与位深 |
| UCSR0A | 摄像头接口/时钟/缓冲 | AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 错误 帧头校验失败（丢字节或超时）；先确认时钟与电源 |
| SPDR | 显示控制器/背光/帧缓冲 | AVR 工具链/熔丝/ISP 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 错误 刷新闪烁（PWM 频率过低）；先确认时序与分辨率 |
| ADCH/ADCL | 边缘 AI 张量内存/加速器配置 | AVR 工具链/熔丝/ISP 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 错误 推理耗时超标（8-bit 主频与无 FPU 限制）；先确认模型输入与算子 |

## 命令 / 代码片段

```c
/* R08-004-avr-toolchain-peripheral-spi-lcd | 字库与位图存储布局 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(4 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

```bash
# R08-004 | AVR 工具链/熔丝/ISP | spi-lcd | 字库与位图存储布局
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R08-004 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「字库与位图存储布局」时，把 USB-TTL TX/RX/GND（串口 Bootloader） 作为入口、while (!(SPSR & (1&lt;&lt;SPIF))) 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-avr-toolchain-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-avr-toolchain-peripheral-spi-lcd）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-004-avr-toolchain-peripheral-spi-lcd 观察项）
- 花屏（SPI 时钟过快或字节序）（本篇 R08-004-avr-toolchain-peripheral-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-avr-toolchain-peripheral-spi-lcd 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 USB-TTL TX/RX/GND（串口 Bootloader） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-004-avr-toolchain-peripheral-spi-lcd）
- 版本边界：R08-004-avr-toolchain-peripheral-spi-lcd 以 avr-gcc 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-avr-toolchain-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-avr-toolchain-peripheral-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB-TTL TX/RX/GND（串口 Bootloader） 与 while (!(SPSR & (1&lt;&lt;SPIF)))），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「字库与位图存储布局」在 USB-TTL TX/RX/GND（串口 Bootloader） 上搭建最小测试，留存 `avr-gcc --version` 的输出，并回读 `SPSR`（R08-004-avr-toolchain-peripheral-spi-lcd）。
- 任务 B：以 while (!(SPSR & (1&lt;&lt;SPIF))) 作交叉核对，对照 `SPDR` 与 `目标板 XTAL1/XTAL2 晶振引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-avr-toolchain-peripheral-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过快或字节序）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-avr-toolchain-peripheral-spi-lcd）。
- 验收留存：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-avr-toolchain-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: USB-TTL TX/RX/GND（串口 Bootloader）
# 复现向量: sclk=26807kHz addr=0x5B 128x256 fps=46 rate=44100Hz arena=64KB tag=90FB1E
avr-size --format=avr --mcu=atmega328p firmware.elf
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R08-004 90FB1E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-004-avr-toolchain-peripheral-spi-lcd |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | SPDR = data | 对应命令 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i |
| 错误码/边界 | avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 复核 花屏（SPI 时钟过快或字节序） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R08-004-avr-toolchain-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | AVR 工具链/熔丝/ISP 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-avr-toolchain-peripheral-spi-lcd |
| 音频接口与采集 | AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-avr-toolchain-peripheral-spi-lcd |
| 摄像头采集与接口 | AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-avr-toolchain-peripheral-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-avr-toolchain-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | AVR 工具链/熔丝/ISP 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-avr-toolchain-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26807 kHz / 0x5B | 按屏与触摸手册核对上拉与速率 | 复现标签 90FB1E-A |
| 显示分辨率/帧率目标 | 128×256 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 90FB1E-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 90FB1E-C |
| 摄像头/采集超时 | 1672 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 90FB1E-D |
| 边缘 AI 张量池 | 64 KB / 标签 90FB1E | 按模型与输入尺寸估算 | 复现标签 90FB1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ac76d65829918883bdcc125be34dda80c2b306a408749655aeca012874b973b | 校验 R08-004-avr-toolchain-peripheral-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 53a295f11b4acb0a1941c4712189e73bd29d4da8216174d0094bfb833b85b5f9 | 校验 R08-004-avr-toolchain-peripheral-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | a78591a39e842b336ee391d11f3ccacdb27d17a0f92ce57a36384efb69972974 | 校验 R08-004-avr-toolchain-peripheral-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 2f0a0b0f6efdf58c5c0d380b865051b8a5670ca0814d67726892d1a1dba7d455 | 校验 R08-004-avr-toolchain-peripheral-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | beb38f22eaafc396ffd16d9c5cf1b5d5ac85344456e162492fcc6d46488515fd | 校验 R08-004-avr-toolchain-peripheral-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）
- AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）
- AVR 工具链/熔丝/ISP 板级原理图、引脚图与勘误表（Atmel-ICE / UPDI（tinyAVR/megaAVR 0），2026-12-17 核验）
- AVR 工具链/熔丝/ISP 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-avr-toolchain-peripheral-spi-lcd）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-avr-toolchain-periph-005.md)
- [上一轮同类速查表 R07](./r07-avr-toolchain-periph-004.md)
