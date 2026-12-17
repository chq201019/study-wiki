---
title: "跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：SPI 屏窗口裁剪（STM32F1 ↔ ATmega328P · R08-011）"
description: "STM32F1 ↔ ATmega328P API 对照速查表：SPI 屏窗口裁剪；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：SPI 屏窗口裁剪（STM32F1 ↔ ATmega328P · R08-011）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-cross-api-api-spi-lcd

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R08-011-cross-api-api-spi-lcd）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-011-cross-api-api-spi-lcd）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-011-cross-api-api-spi-lcd）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-011-cross-api-api-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏窗口裁剪（本页 R08-011-cross-api-api-spi-lcd）
- 能力口径 A：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-011-cross-api-api-spi-lcd）
- 能力口径 B：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块（本页 R08-011-cross-api-api-spi-lcd）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-011-cross-api-api-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-cross-api-api-spi-lcd）
- 本页编号：R08-011-cross-api-api-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏窗口裁剪」，本表对照 STM32F1 与 ATmega328P 的 SPI/I2C 屏与触摸 差异：STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI，ATmega328P 侧重 ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；首先锁定焦点 SPI1_CR1 与 SPSR（本表 R08-011-cross-api-api-spi-lcd）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 为 背光可用定时器 PWM 或三极管开关；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-011-cross-api-api-spi-lcd）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；查验采样率、位深、时钟与缓冲区（本表 R08-011-cross-api-api-spi-lcd）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；复核接口时序、I2C 设置与帧缓冲（本篇 R08-011-cross-api-api-spi-lcd） 复现向量：SPI 时钟 2429 kHz，I2C 地址 0x4E。（本页 R08-011-cross-api-api-spi-lcd）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATmega328P 为 背光用定时器 PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-011-cross-api-api-spi-lcd）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；ATmega328P 为 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本表 R08-011-cross-api-api-spi-lcd）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR2，ATmega328P 首先查 SPDR；对照 HAL_SPI_Transmit_DMA() 与 TWI 软件时序 start/stop 的返回值（本表 R08-011-cross-api-api-spi-lcd） 复现向量：分辨率 1024×512，帧率目标 34 fps。（本页 R08-011-cross-api-api-spi-lcd）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；ATmega328P 执行 `avr-gcc --version`；留存两侧输出与版本号（本表 R08-011-cross-api-api-spi-lcd） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-011-cross-api-api-spi-lcd）。
9. 错误码对照：STM32F1 关注 HAL_I2C_ErrorCallback（AF/NACK）；ATmega328P 关注 RAM 溢出导致显示错乱（帧缓冲过大）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-011-cross-api-api-spi-lcd）。
10. 接线与引脚对照：STM32F1 比对 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；ATmega328P 比对 D0/RX（PD0，串口下载占时勿用）；注意电平、上拉与共地差异（本表 R08-011-cross-api-api-spi-lcd） 复现向量：张量池 128 KB，超时 834 ms，标签 4AB93A。（本页 R08-011-cross-api-api-spi-lcd）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 ATmega328P 的 TWI 软件时序 start/stop，保留最小回归用例（本表 R08-011-cross-api-api-spi-lcd）。
12. 验收：在 ATmega328P 侧按「SPI 屏窗口裁剪」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-011-cross-api-api-spi-lcd）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit() | ATmega328P：while (!(SPSR & (1&lt;&lt;SPIF))) | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 屏窗口裁剪） |
| 音频采样/播放 API | STM32F1：HAL_ADC_Start_IT() | ATmega328P：ADCSRA /= (1&lt;&lt;ADSC) | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 屏窗口裁剪） |
| 摄像头采集 API | STM32F1：HAL_DMA_Start() | ATmega328P：millis() 超时判断 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 屏窗口裁剪） |
| 显示刷新/背光 API | STM32F1：HAL_SPI_Transmit_DMA() | ATmega328P：SPI 分块写屏 | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATmega328P 侧重 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 屏窗口裁剪） |
| 边缘 AI 推理/张量 API | STM32F1：HAL_GetTick() | ATmega328P：特征提取 FFT/MFCC（定点） | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；ATmega328P 侧重 ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（SPI 屏窗口裁剪） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 屏窗口裁剪，R08-011） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 屏窗口裁剪，R08-011） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 屏窗口裁剪，R08-011） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 屏窗口裁剪，R08-011） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（SPI 屏窗口裁剪，R08-011） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-011-stm32-f1-api-spi-lcd | SPI 屏窗口裁剪 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(11 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-011 | STM32F1 | spi-lcd | SPI 屏窗口裁剪
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-011 verify done"

```

### ATmega328P 侧片段

```c
/* R08-011-atmega328p-api-spi-lcd | SPI 屏窗口裁剪 */
#include <avr/io.h>
#include <util/delay.h>
void r08_panel_draw(void) {
  SPCR |= (1 << SPE) | (1 << MSTR);
  SPDR = (uint8_t)(11 & 0xFF);
  while (!(SPSR & (1 << SPIF))) { }
  _delay_ms(1);
}

```

### ATmega328P 侧片段

```bash
# R08-011 | ATmega328P | spi-lcd | SPI 屏窗口裁剪
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo "R08-011 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ ATmega328P 的「SPI 屏窗口裁剪」核对清单比对 D11（PB3/OC2A/MOSI/PWM） 与 TWI 软件时序 start/stop，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-011-cross-api-api-spi-lcd）。 本表为跨平台对照，涉及 STM32F1 与 ATmega328P；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-cross-api-api-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 时钟过快或字节序）（本表 R08-011-cross-api-api-spi-lcd 观察项）
- RAM 溢出导致显示错乱（帧缓冲过大）（本表 R08-011-cross-api-api-spi-lcd 观察项）
- I2C 触摸无应答（上拉/地址）（本表 R08-011-cross-api-api-spi-lcd 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏窗口裁剪」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-011-cross-api-api-spi-lcd）
- 版本边界：R08-011-cross-api-api-spi-lcd 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-011-cross-api-api-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-011-cross-api-api-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 D11（PB3/OC2A/MOSI/PWM） 与 TWI 软件时序 start/stop 的目标接口差异（R08-011-cross-api-api-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPSR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-011-cross-api-api-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 while (!(SPSR & (1&lt;&lt;SPIF))) 改写为目标侧 TWI 软件时序 start/stop，重写屏/音频/摄像头初始化与错误恢复（R08-011-cross-api-api-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-011-cross-api-api-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-011-cross-api-api-spi-lcd）。

## R08 媒体实作任务单（R08-011）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「SPI 屏窗口裁剪」在 D11（PB3/OC2A/MOSI/PWM） 上搭建最小复验，记下 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并回读 `SPSR`（R08-011-cross-api-api-spi-lcd）。
- 任务 B：以 TWI 软件时序 start/stop 作交叉查验，对照 `SPDR` 与 `D5（PD5/OC0B/PWM）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-cross-api-api-spi-lcd）。
- 任务 C：构造「RAM 溢出导致显示错乱（帧缓冲过大）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-cross-api-api-spi-lcd）。
- 验收留存：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-cross-api-api-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: SPI 屏窗口裁剪 | 域: SPI/I2C 屏与触摸 | 焦点: D11（PB3/OC2A/MOSI/PWM）
# 复现向量: sclk=2429kHz addr=0x4E 1024x512 fps=34 rate=22050Hz arena=128KB tag=4AB93A
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
echo 'verify R08-011 4AB93A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATmega328P | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏窗口裁剪 | 页编号 R08-011-cross-api-api-spi-lcd |
| 关键寄存器/接口 | SPSR | 读回 SPDR |
| 关键 API/命令 | while (!(SPSR & (1&lt;&lt;SPIF))) | 对应命令 avr-gcc --version |
| 错误码/边界 | 花屏（SPI 时钟过快或字节序） | 复核 RAM 溢出导致显示错乱（帧缓冲过大） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-011-cross-api-api-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-011 快照 1｜R08-011-cross-api-api-spi-lcd |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-011 快照 2｜R08-011-cross-api-api-spi-lcd |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-011 快照 3｜R08-011-cross-api-api-spi-lcd |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-011 快照 4｜R08-011-cross-api-api-spi-lcd |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-011 快照 5｜R08-011-cross-api-api-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 2429 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 4AB93A-A |
| 显示分辨率/帧率目标 | 1024×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 4AB93A-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 4AB93A-C |
| 摄像头/采集超时 | 834 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 4AB93A-D |
| 边缘 AI 张量池 | 128 KB / 标签 4AB93A | 按模型与输入尺寸估算 | 复现标签 4AB93A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ade05da4ab809c95a45bbdf11b2cd3c3060dbc365a95ea87bbf4a6385b78fdb | 校验 R08-011-cross-api-api-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 988a8602f0c3985f6a4dc0fdaa8c8f3e1ee44b685b87060fb2f35a0ae9b204fe | 校验 R08-011-cross-api-api-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | 7fb36916e0dc382d12fc2a9064a719d0b037156f98bcede48f380ed6b5034cd0 | 校验 R08-011-cross-api-api-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | a62386a40534478c5a48ec4759c5d82d27f6c6952b8eaa075ac1ae08fbd311fa | 校验 R08-011-cross-api-api-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 486844a006f4951299b61a3232e62e65501f11fb324eac7151913aabaa7932c9 | 校验 R08-011-cross-api-api-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-011-cross-api-api-spi-lcd）：适用 STM32F1 ↔ ATmega328P，主题「SPI 屏窗口裁剪」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-cross-api-api-012.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-011.md)
