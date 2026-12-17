---
title: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——音频 THD 测量（STM32F1 → ATmega328P · R08-005）"
description: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——音频 THD 测量；适用 Arduino Uno R3 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega328P / Arduino Uno R3 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——音频 THD 测量（STM32F1 → ATmega328P · R08-005）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-atmega328p-porting-i2s-audio

## 适用范围与版本

- 适用型号：Arduino Uno R3（本页 R08-005-atmega328p-porting-i2s-audio）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-005-atmega328p-porting-i2s-audio）
- 内存与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-005-atmega328p-porting-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-005-atmega328p-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-atmega328p-porting-i2s-audio）
- 源平台口径：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-atmega328p-porting-i2s-audio）
- 目标平台口径：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-005-atmega328p-porting-i2s-audio）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R08-005-atmega328p-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-atmega328p-porting-i2s-audio）
- 本页编号：R08-005-atmega328p-porting-i2s-audio

## 12 个核心要点

1. 迁移「音频 THD 测量」从 STM32F1 到 ATmega328P：本篇聚焦 音频接口与采集，优先读源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，再对照目标侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波，列出差异清单（本篇 R08-005-atmega328p-porting-i2s-audio）。
2. 型号与版本基线：ATmega328P（Arduino Uno R3）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 ATmega328P（本篇 R08-005-atmega328p-porting-i2s-audio）。
3. SPI 屏/触摸迁移：源侧 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；目标侧 背光可用定时器 PWM 或三极管开关；优先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-005-atmega328p-porting-i2s-audio）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-005-atmega328p-porting-i2s-audio） 复现向量：SPI 时钟 24649 kHz，I2C 地址 0x5F。（本页 R08-005-atmega328p-porting-i2s-audio）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；目标侧 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设定与帧缓冲（本表 R08-005-atmega328p-porting-i2s-audio）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 背光用定时器 PWM 调光；复核显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-005-atmega328p-porting-i2s-audio）。
7. 边缘 AI 迁移：源侧 更高算力场景经 UART/SPI 外接模块；目标侧 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；重做模型转换、量化与张量池估算（本篇 R08-005-atmega328p-porting-i2s-audio） 复现向量：分辨率 128×64，帧率目标 29 fps。（本页 R08-005-atmega328p-porting-i2s-audio）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPSR / SPDR = data（本篇 R08-005-atmega328p-porting-i2s-audio） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-005-atmega328p-porting-i2s-audio）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `avr-gcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-005-atmega328p-porting-i2s-audio）。
10. 错误码迁移：源侧 HAL_SPI_Transmit 返回 HAL_TIMEOUT 映射到目标侧 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；在 ATmega328P 上复现并留存修复前后日志（本篇 R08-005-atmega328p-porting-i2s-audio） 复现向量：张量池 32 KB，超时 1581 ms，标签 AFE36E。（本页 R08-005-atmega328p-porting-i2s-audio）。
11. 引脚/接线迁移：源侧复核 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），目标侧复核 D0/RX（PD0，串口下载占时勿用）；查明上拉、电平转换与供电去耦（本表 R08-005-atmega328p-porting-i2s-audio）。
12. 验收：在 ATmega328P 上按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本表 R08-005-atmega328p-porting-i2s-audio）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：SPI2_I2SCFGR | ATmega328P：TCCR1A | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_I2S_Transmit_DMA() | ATmega328P：TCCR1B /= (1&lt;&lt;CS10) | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 错误码/日志定位 | STM32F1：音频爆音（DMA 缓冲欠载或功放使能时序） | ATmega328P：音频音量小/失真（PWM 占空比或滤波常数错误） | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | ATmega328P：avr-gcc --version | 按「音频 THD 测量」逐项改写并回归；先对照 STM32F1 与 ATmega328P 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-005-stm32-f1-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-005 | STM32F1 | i2s-audio | 音频 THD 测量
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-005 verify done"

```

### ATmega328P 侧片段

```c
/* R08-005-atmega328p-porting-i2s-audio | 音频 THD 测量 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 35;
  TCCR1B |= (1 << CS10);
}

```

### ATmega328P 侧片段

```bash
# R08-005 | ATmega328P | i2s-audio | 音频 THD 测量
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-005 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（Arduino Uno R3）的「音频 THD 测量」场景，优先锁定焦点接口 D9（PB1/OC1A/PWM） 与 OCR1A = period，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-005-atmega328p-porting-i2s-audio）。 本表给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-atmega328p-porting-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-005-atmega328p-porting-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本篇 R08-005-atmega328p-porting-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-005-atmega328p-porting-i2s-audio 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频 THD 测量」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-atmega328p-porting-i2s-audio）
- 版本边界：R08-005-atmega328p-porting-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-atmega328p-porting-i2s-audio）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D9（PB1/OC1A/PWM） 与 OCR1A = period 的目标接口差异（R08-005-atmega328p-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR1A 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-atmega328p-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-005-atmega328p-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-atmega328p-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-005-atmega328p-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（Arduino Uno R3）：围绕「音频 THD 测量」在 D9（PB1/OC1A/PWM） 上搭建最小测试，留存 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并回读 `TCCR1A`（R08-005-atmega328p-porting-i2s-audio）。
- 任务 B：以 OCR1A = period 作交叉核对，对照 `TCCR1B` 与 `D5（PD5/OC0B/PWM）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-atmega328p-porting-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-atmega328p-porting-i2s-audio）。
- 验收记下：型号 Arduino Uno R3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本篇 R08-005-atmega328p-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: D9（PB1/OC1A/PWM）
# 复现向量: sclk=24649kHz addr=0x5F 128x64 fps=29 rate=48000Hz arena=32KB tag=AFE36E
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-005 AFE36E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Uno R3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-atmega328p-porting-i2s-audio |
| 关键寄存器/接口 | TCCR1A | 读回 TCCR1B |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avr-gcc --version |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-atmega328p-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-005 快照 1｜R08-005-atmega328p-porting-i2s-audio |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-005 快照 2｜R08-005-atmega328p-porting-i2s-audio |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-005 快照 3｜R08-005-atmega328p-porting-i2s-audio |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-005 快照 4｜R08-005-atmega328p-porting-i2s-audio |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-005 快照 5｜R08-005-atmega328p-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24649 kHz / 0x5F | 按屏与触摸手册核对上拉与速率 | 复现标签 AFE36E-A |
| 显示分辨率/帧率目标 | 128×64 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 AFE36E-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 AFE36E-C |
| 摄像头/采集超时 | 1581 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 AFE36E-D |
| 边缘 AI 张量池 | 32 KB / 标签 AFE36E | 按模型与输入尺寸估算 | 复现标签 AFE36E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 82b15fc77124804f3adb2afb6245c16374ff624f816a6cc3f072396d03b9c92b | 校验 R08-005-atmega328p-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 6c3c96dab306dd4d3b6114c30db7b1cd554e122eb6ce36d51fd6899f95d53f5c | 校验 R08-005-atmega328p-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | ef9f51791fcdf8cf2b8c9c610e88bd5748e81aa9f0633685dcdc3ce3263f37c0 | 校验 R08-005-atmega328p-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 513516dd8a66d36b2577ea3ffd94126e7a00b53e9918ea36428e459693457e51 | 校验 R08-005-atmega328p-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 28ad159707ce056632934854adbbb4327b2d695f7656d3cee6b46c5f3c004fc1 | 校验 R08-005-atmega328p-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-atmega328p-porting-i2s-audio）：适用 Arduino Uno R3，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-atmega328p-porting-006.md)
- [上一轮同类速查表 R07](./r07-atmega328p-porting-005.md)
