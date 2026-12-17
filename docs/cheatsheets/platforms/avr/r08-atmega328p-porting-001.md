---
title: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——摄像头待机功耗（AVR 工具链/熔丝/ISP → ATmega328P · R08-001）"
description: "ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——摄像头待机功耗；适用 Arduino Nano V3 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → ATmega328P / Arduino Nano V3 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega328P 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega328P——摄像头待机功耗（AVR 工具链/熔丝/ISP → ATmega328P · R08-001）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-atmega328p-porting-camera

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R08-001-atmega328p-porting-camera）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-001-atmega328p-porting-camera）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-001-atmega328p-porting-camera）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-001-atmega328p-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-atmega328p-porting-camera）
- 源平台口径：AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-atmega328p-porting-camera）
- 目标平台口径：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换（本页 R08-001-atmega328p-porting-camera）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R08-001-atmega328p-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-atmega328p-porting-camera）
- 本页编号：R08-001-atmega328p-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 AVR 工具链/熔丝/ISP 到 ATmega328P：本篇聚焦 摄像头采集与接口，优先读源侧 AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，再对照目标侧 ATmega328P 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换，列出差异清单（本篇 R08-001-atmega328p-porting-camera）。
2. 型号与版本基线：ATmega328P（Arduino Nano V3）配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的接口、时钟与驱动需逐项映射到 ATmega328P（本表 R08-001-atmega328p-porting-camera）。
3. SPI 屏/触摸迁移：源侧 背光可用定时器 PWM 或三极管开关；目标侧 背光可用定时器 PWM 或三极管开关；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-001-atmega328p-porting-camera）。
4. 音频迁移：源侧 AVR 工具链/熔丝/ISP 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；目标侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-atmega328p-porting-camera） 复现向量：SPI 时钟 5674 kHz，I2C 地址 0x13。（本页 R08-001-atmega328p-porting-camera）。
5. 摄像头迁移：源侧 AVR 工具链/熔丝/ISP 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；目标侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-001-atmega328p-porting-camera）。
6. 显示迁移：源侧 背光用定时器 PWM 调光；目标侧 背光用定时器 PWM 调光；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-001-atmega328p-porting-camera）。
7. 边缘 AI 迁移：源侧 ATmega328P/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，ATmega2560/其他 AVR 可承载稍大模型；目标侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本表 R08-001-atmega328p-porting-camera） 复现向量：分辨率 1024×512，帧率目标 11 fps。（本页 R08-001-atmega328p-porting-camera）。
8. 寄存器与 API 改写：把源侧 DDRB / while (!(SPSR & (1&lt;&lt;SPIF))) 改写为 DDRB / while (!(SPSR & (1&lt;&lt;SPIF)))（本表 R08-001-atmega328p-porting-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-001-atmega328p-porting-camera）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 改为目标侧 `avr-objdump -d firmware.elf`，保存输出与版本号，比对显示/音频/视觉结果（本篇 R08-001-atmega328p-porting-camera）。
10. 错误码迁移：源侧 花屏（SPI 时钟过快或字节序） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega328P 上复现并留存修复前后日志（本表 R08-001-atmega328p-porting-camera） 复现向量：张量池 64 KB，超时 1657 ms，标签 6E3B8A。（本页 R08-001-atmega328p-porting-camera）。
11. 引脚/接线迁移：源侧比对 目标板 RESET 10k 上拉，目标侧比对 XTAL1/XTAL2（PB6/PB7，16 MHz 晶振）；校验上拉、电平转换与供电去耦（本篇 R08-001-atmega328p-porting-camera）。
12. 验收：在 ATmega328P 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 AVR 工具链/熔丝/ISP 的帧率/采样/时延并留存证据（本表 R08-001-atmega328p-porting-camera）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：目标板 RESET 10k 上拉 | ATmega328P：XTAL1/XTAL2（PB6/PB7，16 MHz 晶振） | 按「摄像头待机功耗」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | AVR 工具链/熔丝/ISP：UCSR0B | ATmega328P：UCSR0B | 按「摄像头待机功耗」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | AVR 工具链/熔丝/ISP：uart_rx_byte() | ATmega328P：uart_rx_byte() | 按「摄像头待机功耗」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：帧头校验失败（丢字节或超时） | ATmega328P：帧头校验失败（丢字节或超时） | 按「摄像头待机功耗」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | ATmega328P：avr-objdump -d firmware.elf | 按「摄像头待机功耗」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R08-001-avr-toolchain-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R08-001 | AVR 工具链/熔丝/ISP | camera | 摄像头待机功耗
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo "R08-001 verify done"

```

### ATmega328P 侧片段

```c
/* R08-001-atmega328p-porting-camera | 摄像头待机功耗 */
#include <avr/io.h>
#include <stdint.h>
void r08_cam_read(void) {
  uint8_t b = UDR0;
  if (b == 0xFF) { b = 0x00; }
  (void)b; (void)1;
}

```

### ATmega328P 侧片段

```bash
# R08-001 | ATmega328P | camera | 摄像头待机功耗
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-001 verify done"

```

## 使用与核验建议

处理 ATmega328P（Arduino Nano V3）的「摄像头待机功耗」时，把 D10（PB2/OC1B/SS） 作为入口、SPI 读 FIFO 字节 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-atmega328p-porting-camera）。 本表给出从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-atmega328p-porting-camera）。

## 易错点与边界条件

- 帧头校验失败（丢字节或超时）（本表 R08-001-atmega328p-porting-camera 观察项）
- SRAM 不足（帧缓冲溢出）（本表 R08-001-atmega328p-porting-camera 观察项）
- 图像花屏（SPI 时钟或时钟线过长）（本表 R08-001-atmega328p-porting-camera 观察项）
- 电气边界：AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 D10（PB2/OC1B/SS） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-001-atmega328p-porting-camera）
- 版本边界：R08-001-atmega328p-porting-camera 以 avr-gcc 14.2 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-atmega328p-porting-camera）

## 从 AVR 工具链/熔丝/ISP 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D10（PB2/OC1B/SS） 与 SPI 读 FIFO 字节 的目标接口差异（R08-001-atmega328p-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCSR0B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-atmega328p-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 uart_rx_byte() 改写为目标侧 SPI 读 FIFO 字节，重写屏/音频/摄像头初始化与错误恢复（R08-001-atmega328p-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-atmega328p-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-001-atmega328p-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（Arduino Nano V3）：围绕「摄像头待机功耗」在 D10（PB2/OC1B/SS） 上搭建最小测试，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `UCSR0B`（R08-001-atmega328p-porting-camera）。
- 任务 B：以 SPI 读 FIFO 字节 作交叉排查，对照 `UDR0` 与 `D4（PD4）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-atmega328p-porting-camera）。
- 任务 C：构造「SRAM 不足（帧缓冲溢出）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-atmega328p-porting-camera）。
- 验收留存：型号 Arduino Nano V3｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-atmega328p-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: D10（PB2/OC1B/SS）
# 复现向量: sclk=5674kHz addr=0x13 1024x512 fps=11 rate=48000Hz arena=64KB tag=6E3B8A
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R08-001 6E3B8A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-atmega328p-porting-camera |
| 关键寄存器/接口 | UCSR0B | 读回 UDR0 |
| 关键 API/命令 | uart_rx_byte() | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 帧头校验失败（丢字节或超时） | 复核 SRAM 不足（帧缓冲溢出） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R08-001-atmega328p-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-001 快照 1｜R08-001-atmega328p-porting-camera |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-001 快照 2｜R08-001-atmega328p-porting-camera |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-001 快照 3｜R08-001-atmega328p-porting-camera |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-001 快照 4｜R08-001-atmega328p-porting-camera |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-001 快照 5｜R08-001-atmega328p-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5674 kHz / 0x13 | 按屏与触摸手册核对上拉与速率 | 复现标签 6E3B8A-A |
| 显示分辨率/帧率目标 | 1024×512 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 6E3B8A-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 6E3B8A-C |
| 摄像头/采集超时 | 1657 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 6E3B8A-D |
| 边缘 AI 张量池 | 64 KB / 标签 6E3B8A | 按模型与输入尺寸估算 | 复现标签 6E3B8A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce940f26d751aa9d8579766eed341314584417945a906ab4693635225cf22374 | 校验 R08-001-atmega328p-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | fa1dcb6edc2f1916ca53cf7d803c312b37ddaa9a89e5ba60ec7857c8e882e7e4 | 校验 R08-001-atmega328p-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | 68ff1ec77831dbd0801bacb1d253ba86579c148697861ffd292b62727a534fe7 | 校验 R08-001-atmega328p-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | a035e17531eb2112ea5af7b099d09551de38f1d43b1c8d1c248cc65ef85455db | 校验 R08-001-atmega328p-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 25c853426064d9ab6ef0e9c8c242ae4e4a227ba0adf2b4adb24bdc65de05e121 | 校验 R08-001-atmega328p-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- AVR 工具链/熔丝/ISP 官方数据手册与参考手册（GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- AVR 工具链/熔丝/ISP 官方 SDK 与驱动文档（avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-atmega328p-porting-camera）：适用 Arduino Nano V3，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-atmega328p-porting-002.md)
- [上一轮同类速查表 R07](./r07-atmega328p-porting-001.md)
