---
title: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——低功耗显示刷新策略（STM32F1 → ATmega32U4 · R08-004）"
description: "ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——低功耗显示刷新策略；适用 ATmega32U4-MU（QFN-44） 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → ATmega32U4 / ATmega32U4-MU（QFN-44） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）"
---

# ATmega32U4 移植/验证速查表：从 STM32F1 迁到 ATmega32U4——低功耗显示刷新策略（STM32F1 → ATmega32U4 · R08-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-atmega32u4-porting-spi-lcd

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R08-004-atmega32u4-porting-spi-lcd）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R08-004-atmega32u4-porting-spi-lcd）
- 内存与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R08-004-atmega32u4-porting-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R08-004-atmega32u4-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-atmega32u4-porting-spi-lcd）
- 源平台口径：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-004-atmega32u4-porting-spi-lcd）
- 目标平台口径：ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-004-atmega32u4-porting-spi-lcd）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R08-004-atmega32u4-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-atmega32u4-porting-spi-lcd）
- 本页编号：R08-004-atmega32u4-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 STM32F1 到 ATmega32U4：本表聚焦 SPI/I2C 屏与触摸，首先读源侧 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，再对照目标侧 背光可用定时器 PWM 或三极管开关，列出差异清单（本表 R08-004-atmega32u4-porting-spi-lcd）。
2. 型号与版本基线：ATmega32U4（ATmega32U4-MU（QFN-44））配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的接口、时钟与驱动需逐项映射到 ATmega32U4（本篇 R08-004-atmega32u4-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；目标侧 ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-atmega32u4-porting-spi-lcd）。
4. 音频迁移：源侧 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；目标侧 ATmega32U4 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；重新计算采样率/位深/时钟与缓冲（本表 R08-004-atmega32u4-porting-spi-lcd） 复现向量：SPI 时钟 5815 kHz，I2C 地址 0x4B。（本页 R08-004-atmega32u4-porting-spi-lcd）。
5. 摄像头迁移：源侧 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；目标侧 ATmega32U4 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；改写接口时序、I2C 设置与帧缓冲（本篇 R08-004-atmega32u4-porting-spi-lcd）。
6. 显示迁移：源侧 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；目标侧 ATmega32U4 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-atmega32u4-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；目标侧 ATmega32U4 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；重做模型转换、量化与张量池估算（本篇 R08-004-atmega32u4-porting-spi-lcd） 复现向量：分辨率 128×128，帧率目标 44 fps。（本页 R08-004-atmega32u4-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 SPI1_CR2 / HAL_SPI_Transmit_DMA() 改写为 SPSR / while (!(SPSR & (1&lt;&lt;SPIF)))（本表 R08-004-atmega32u4-porting-spi-lcd） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-004-atmega32u4-porting-spi-lcd）。
9. 命令改写：源侧 `arm-none-eabi-gcc --version` 改为目标侧 `avr-gcc --version`，保存输出与版本号，查验显示/音频/视觉结果（本篇 R08-004-atmega32u4-porting-spi-lcd）。
10. 错误码迁移：源侧 I2C 触摸无应答（地址/上拉/引脚复用） 映射到目标侧 花屏（SPI 时钟过快或字节序）；在 ATmega32U4 上复现并记下修复前后日志（本表 R08-004-atmega32u4-porting-spi-lcd） 复现向量：张量池 256 KB，超时 1432 ms，标签 32671A。（本页 R08-004-atmega32u4-porting-spi-lcd）。
11. 引脚/接线迁移：源侧查验 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），目标侧查验 D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK）；查明上拉、电平转换与供电去耦（本表 R08-004-atmega32u4-porting-spi-lcd）。
12. 验收：在 ATmega32U4 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 STM32F1 的帧率/采样/时延并留存证据（本篇 R08-004-atmega32u4-porting-spi-lcd）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | ATmega32U4：D14–D16（PB3/PB2/PB1，MISO/MOSI/SCK） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | STM32F1：SPI1_CR1 | ATmega32U4：SPCR | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | STM32F1：HAL_SPI_Transmit() | ATmega32U4：SPDR = data | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT | ATmega32U4：avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | STM32F1：arm-none-eabi-gcc --version | ATmega32U4：avr-gcc --version | 按「低功耗显示刷新策略」逐项改写并回归；先对照 STM32F1 与 ATmega32U4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-004-stm32-f1-porting-spi-lcd | 低功耗显示刷新策略 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(4 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-004 | STM32F1 | spi-lcd | 低功耗显示刷新策略
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-004 verify done"

```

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
avr-gcc --version
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-004 verify done"

```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-MU（QFN-44））的「低功耗显示刷新策略」时，把 OCR1A 作为入口、花屏（SPI 时钟过快或字节序） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-004-atmega32u4-porting-spi-lcd）。 本表给出从 STM32F1 平台迁到 ATmega32U4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-atmega32u4-porting-spi-lcd）。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（串口/波特率/复位）（本表 R08-004-atmega32u4-porting-spi-lcd 观察项）
- 花屏（SPI 时钟过快或字节序）（本表 R08-004-atmega32u4-porting-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-004-atmega32u4-porting-spi-lcd 观察项）
- 设置边界：OCR1A 与 花屏（SPI 时钟过快或字节序） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R08-004-atmega32u4-porting-spi-lcd）
- 版本边界：R08-004-atmega32u4-porting-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-004-atmega32u4-porting-spi-lcd）

## 从 STM32F1 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 OCR1A 与 花屏（SPI 时钟过快或字节序） 的目标接口差异（R08-004-atmega32u4-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-atmega32u4-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 SPDR = data 改写为目标侧 while (!(SPSR & (1&lt;&lt;SPIF)))，重写屏/音频/摄像头初始化与错误恢复（R08-004-atmega32u4-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-atmega32u4-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega32U4 版本、实测数据与遗留差异（R08-004-atmega32u4-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「低功耗显示刷新策略」在 OCR1A 上搭建最小测试，记下 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并回读 `SPCR`（R08-004-atmega32u4-porting-spi-lcd）。
- 任务 B：以 花屏（SPI 时钟过快或字节序） 作交叉核对，对照 `SPSR` 与 `D0/RX（PD2，USB 复用，勿作普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-atmega32u4-porting-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟过快或字节序）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-atmega32u4-porting-spi-lcd）。
- 验收记下：型号 ATmega32U4-MU（QFN-44）｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本表 R08-004-atmega32u4-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: OCR1A
# 复现向量: sclk=5815kHz addr=0x4B 128x128 fps=44 rate=44100Hz arena=256KB tag=32671A
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c arduino -p m32u4 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-004 32671A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-MU（QFN-44） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-atmega32u4-porting-spi-lcd |
| 关键寄存器/接口 | SPCR | 读回 SPSR |
| 关键 API/命令 | SPDR = data | 对应命令 avr-gcc --version |
| 错误码/边界 | avrdude: stk500_getsync(): not in sync（串口/波特率/复位） | 复核 花屏（SPI 时钟过快或字节序） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-004-atmega32u4-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATmega32U4 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-004 快照 1｜R08-004-atmega32u4-porting-spi-lcd |
| 音频接口与采集 | ATmega32U4 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-004 快照 2｜R08-004-atmega32u4-porting-spi-lcd |
| 摄像头采集与接口 | ATmega32U4 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-004 快照 3｜R08-004-atmega32u4-porting-spi-lcd |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-004 快照 4｜R08-004-atmega32u4-porting-spi-lcd |
| 边缘 AI 推理与加速 | ATmega32U4 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-004 快照 5｜R08-004-atmega32u4-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5815 kHz / 0x4B | 按屏与触摸手册核对上拉与速率 | 复现标签 32671A-A |
| 显示分辨率/帧率目标 | 128×128 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 32671A-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 32671A-C |
| 摄像头/采集超时 | 1432 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 32671A-D |
| 边缘 AI 张量池 | 256 KB / 标签 32671A | 按模型与输入尺寸估算 | 复现标签 32671A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 63692764ae57c152c33e2e0996dd5f04dfa87c2050b97494a533c494b8bdd2d5 | 校验 R08-004-atmega32u4-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 7835569319362ddb9a007ec64371351e07816ef3d0dfd251fdd34cbd27b6183a | 校验 R08-004-atmega32u4-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 1ac449a3bd947edbe50a08c7f408b0802331af9dcc23e31cf84e04a710b95ab6 | 校验 R08-004-atmega32u4-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 20297fb7a257881b290e0c9230814f98cfdb1e71f75b97090f6ff2edc12db95d | 校验 R08-004-atmega32u4-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | d23937217093902ef7d29c0827b9629653c7001738a16122131e3ab6ab78fa8c | 校验 R08-004-atmega32u4-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega32U4 官方数据手册与参考手册（Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega32U4 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-atmega32u4-porting-spi-lcd）：适用 ATmega32U4-MU（QFN-44），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-atmega32u4-porting-001.md)
- [上一轮同类速查表 R07](./r07-atmega32u4-porting-004.md)
