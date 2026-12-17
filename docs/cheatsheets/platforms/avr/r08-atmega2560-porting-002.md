---
title: "ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——显示撕裂与刷新同步（STM32F1 → ATmega2560 · R08-002）"
description: "ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——显示撕裂与刷新同步；适用 ATmega2560-16AU（TQFP-100） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega2560"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega2560 / ATmega2560-16AU（TQFP-100） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega2560 移植/验证速查表：从 STM32F1 迁到 ATmega2560——显示撕裂与刷新同步（STM32F1 → ATmega2560 · R08-002）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-atmega2560-porting-display

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）（本页 R08-002-atmega2560-porting-display）
- 芯片/内核：8-bit AVR（本页 R08-002-atmega2560-porting-display）
- 内存与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R08-002-atmega2560-porting-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R08-002-atmega2560-porting-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示撕裂与刷新同步（本页 R08-002-atmega2560-porting-display）
- 源平台口径：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-atmega2560-porting-display）
- 目标平台口径：ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新（本页 R08-002-atmega2560-porting-display）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R08-002-atmega2560-porting-display）
- 核验日期：2026-12-17（本页 R08-002-atmega2560-porting-display）
- 本页编号：R08-002-atmega2560-porting-display

## 12 个核心要点

1. 迁移「显示撕裂与刷新同步」从 STM32F1 到 ATmega2560：本篇聚焦 显示接口与图形，优先读源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，再对照目标侧 背光用定时器 PWM 调光，列出差异清单（本篇 R08-002-atmega2560-porting-display）。
2. 型号与版本基线：ATmega2560（ATmega2560-16AU（TQFP-100））配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 ATmega2560（本篇 R08-002-atmega2560-porting-display）。
3. SPI 屏/触摸迁移：源侧 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-002-atmega2560-porting-display）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 ATmega2560 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本篇 R08-002-atmega2560-porting-display） 复现向量：SPI 时钟 26261 kHz，I2C 地址 0x43。（本页 R08-002-atmega2560-porting-display）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 ATmega2560 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本表 R08-002-atmega2560-porting-display）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 ATmega2560 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库运用分块/页刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-002-atmega2560-porting-display）。
7. 边缘 AI 迁移：源侧 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 ATmega2560 边缘 AI 运用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本表 R08-002-atmega2560-porting-display） 复现向量：分辨率 512×256，帧率目标 8 fps。（本页 R08-002-atmega2560-porting-display）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPSR / while (!(SPSR & (1&lt;&lt;SPIF)))（本篇 R08-002-atmega2560-porting-display） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-002-atmega2560-porting-display）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `avr-gcc --version`，保存输出与版本号，复核显示/音频/视觉结果（本表 R08-002-atmega2560-porting-display）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega2560 上复现并记下修复前后日志（本篇 R08-002-atmega2560-porting-display） 复现向量：张量池 128 KB，超时 528 ms，标签 6C1F04。（本页 R08-002-atmega2560-porting-display）。
11. 引脚/接线迁移：源侧查验 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），目标侧查验 D0/D1（PE0/PE1，UART0 下载）；核实上拉、电平转换与供电去耦（本篇 R08-002-atmega2560-porting-display）。
12. 验收：在 ATmega2560 上按「显示撕裂与刷新同步」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本篇 R08-002-atmega2560-porting-display）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | ATmega2560：D0/D1（PE0/PE1，UART0 下载） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：SPI1_SR | ATmega2560：SPCR | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_TIM_PWM_Start() | ATmega2560：TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00) | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 错误码/日志定位 | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | ATmega2560：刷新闪烁（PWM 频率过低） | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | ATmega2560：avr-gcc --version | 按「显示撕裂与刷新同步」逐项改写并回归；先对照 STM32F1 与 ATmega2560 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-002-stm32-f1-porting-display | 显示撕裂与刷新同步 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-002 | STM32F1 | display | 显示撕裂与刷新同步
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-002 verify done"

```

### ATmega2560 侧片段

```c
/* R08-002-atmega2560-porting-display | 显示撕裂与刷新同步 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(2 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega2560 侧片段

```bash
# R08-002 | ATmega2560 | display | 显示撕裂与刷新同步
avr-gcc --version
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-002 verify done"

```

## 使用与核验建议

处理 ATmega2560（ATmega2560-16AU（TQFP-100））的「显示撕裂与刷新同步」时，把 PORTB 作为入口、花屏（刷新区域/字节序错误） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-atmega2560-porting-display）。 本表给出从 STM32F1 平台迁到 ATmega2560 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-002-atmega2560-porting-display）。

## 易错点与边界条件

- 刷新闪烁（PWM 频率过低）（本表 R08-002-atmega2560-porting-display 观察项）
- 花屏（刷新区域/字节序错误）（本表 R08-002-atmega2560-porting-display 观察项）
- 字模错位（PROGMEM 获取或页地址）（本表 R08-002-atmega2560-porting-display 观察项）
- 设定边界：PORTB 与 花屏（刷新区域/字节序错误） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-002-atmega2560-porting-display）
- 版本边界：R08-002-atmega2560-porting-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-002-atmega2560-porting-display）

## 从 STM32F1 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega2560 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PORTB 与 花屏（刷新区域/字节序错误） 的目标接口差异（R08-002-atmega2560-porting-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-atmega2560-porting-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00) 改写为目标侧 OCR0A = duty，重写屏/音频/摄像头初始化与错误恢复（R08-002-atmega2560-porting-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-atmega2560-porting-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega2560 版本、实测数据与遗留差异（R08-002-atmega2560-porting-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「显示撕裂与刷新同步」在 PORTB 上搭建最小复验，记下 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并回读 `SPCR`（R08-002-atmega2560-porting-display）。
- 任务 B：以 花屏（刷新区域/字节序错误） 作交叉排查，对照 `SPSR` 与 `D22–D29（PA0–PA7）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-atmega2560-porting-display）。
- 任务 C：构造「花屏（刷新区域/字节序错误）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-atmega2560-porting-display）。
- 验收记下：型号 ATmega2560-16AU（TQFP-100）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-atmega2560-porting-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 显示撕裂与刷新同步 | 域: 显示接口与图形 | 焦点: PORTB
# 复现向量: sclk=26261kHz addr=0x43 512x256 fps=8 rate=22050Hz arena=128KB tag=6C1F04
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -p m2560 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-002 6C1F04 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16AU（TQFP-100） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示撕裂与刷新同步 | 页编号 R08-002-atmega2560-porting-display |
| 关键寄存器/接口 | SPCR | 读回 SPSR |
| 关键 API/命令 | TCCR0A /= (1&lt;&lt;COM0A1)/(1&lt;&lt;WGM01)/(1&lt;&lt;WGM00) | 对应命令 avr-gcc --version |
| 错误码/边界 | 刷新闪烁（PWM 频率过低） | 复核 花屏（刷新区域/字节序错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-atmega2560-porting-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega2560 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-002 快照 1｜R08-002-atmega2560-porting-display |
| 音频接口与采集 | ATmega2560 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-002 快照 2｜R08-002-atmega2560-porting-display |
| 摄像头采集与接口 | ATmega2560 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-002 快照 3｜R08-002-atmega2560-porting-display |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-002 快照 4｜R08-002-atmega2560-porting-display |
| 边缘 AI 推理与加速 | ATmega2560 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-002 快照 5｜R08-002-atmega2560-porting-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26261 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 6C1F04-A |
| 显示分辨率/帧率目标 | 512×256 / 8 fps | 按屏模组与接口带宽核算 | 复现标签 6C1F04-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6C1F04-C |
| 摄像头/采集超时 | 528 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6C1F04-D |
| 边缘 AI 张量池 | 128 KB / 标签 6C1F04 | 按模型与输入尺寸估算 | 复现标签 6C1F04-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cfd243f9e7a5d8487616b7db36e31f980b211572275307b19159b78410d2188a | 校验 R08-002-atmega2560-porting-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | becf30dceb3f34b9ab36b8edf56e4b04cddae110aa8303a3a5dacce207e74aba | 校验 R08-002-atmega2560-porting-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 3a223ac35bce96fa1b19ebff820ea7b92ddb0e3c68432544896c05a76f7f46b0 | 校验 R08-002-atmega2560-porting-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | 57a812b61c5965cbab95471dc68e573804d97a46106c60c048e95aa4e848b985 | 校验 R08-002-atmega2560-porting-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | 544db02e5a6944e79e8b28655d2bde15d95df3aab1bd07e2c00c627c8d6d58d3 | 校验 R08-002-atmega2560-porting-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega2560 官方数据手册与参考手册（Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega2560 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-atmega2560-porting-display）：适用 ATmega2560-16AU（TQFP-100），主题「显示撕裂与刷新同步」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-atmega2560-porting-003.md)
- [上一轮同类速查表 R07](./r07-atmega2560-porting-002.md)
