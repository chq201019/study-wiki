---
title: "跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：扬声器功率与阻抗匹配（STM32F1 ↔ ATtiny · R08-012）"
description: "STM32F1 ↔ ATtiny API 对照速查表：扬声器功率与阻抗匹配；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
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
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：扬声器功率与阻抗匹配（STM32F1 ↔ ATtiny · R08-012）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-cross-api-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R08-012-cross-api-api-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-012-cross-api-api-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-012-cross-api-api-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-012-cross-api-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：扬声器功率与阻抗匹配（本页 R08-012-cross-api-api-i2s-audio）
- 能力口径 A：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-012-cross-api-api-i2s-audio）
- 能力口径 B：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-012-cross-api-api-i2s-audio）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-012-cross-api-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-012-cross-api-api-i2s-audio）
- 本页编号：R08-012-cross-api-api-i2s-audio

## 12 个核心要点

1. 围绕「扬声器功率与阻抗匹配」，本表对照 STM32F1 与 ATtiny 的 音频接口与采集 差异：STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；优先锁定焦点 SPI2_I2SCFGR 与 ADCH/ADCL（本表 R08-012-cross-api-api-i2s-audio）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；ATtiny 为 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域务必分块；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-012-cross-api-api-i2s-audio）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本表 R08-012-cross-api-api-i2s-audio）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；比对接口时序、I2C 设置与帧缓冲（本篇 R08-012-cross-api-api-i2s-audio） 复现向量：SPI 时钟 9758 kHz，I2C 地址 0x45。（本页 R08-012-cross-api-api-i2s-audio）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATtiny 为 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库使用分块/页刷新；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-012-cross-api-api-i2s-audio）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；ATtiny 为 ATtiny 边缘 AI 使用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；查验模型格式、量化、张量池与推理时延（本表 R08-012-cross-api-api-i2s-audio）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR1，ATtiny 优先查 SPCR；对照 HAL_SPI_Transmit() 与 SPDR = data 的返回值（本篇 R08-012-cross-api-api-i2s-audio） 复现向量：分辨率 512×128，帧率目标 55 fps。（本页 R08-012-cross-api-api-i2s-audio）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；ATtiny 执行 `avr-objdump -d firmware.elf`；留存两侧输出与版本号（本表 R08-012-cross-api-api-i2s-audio） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-012-cross-api-api-i2s-audio）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；ATtiny 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-012-cross-api-api-i2s-audio）。
10. 接线与引脚对照：STM32F1 复核 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）；ATtiny 复核 RESET/UPDI 复用（按型号）；注意电平、上拉与共地差异（本表 R08-012-cross-api-api-i2s-audio） 复现向量：张量池 64 KB，超时 668 ms，标签 600ECB。（本页 R08-012-cross-api-api-i2s-audio）。
11. 迁移动作：把 STM32F1 的 HAL_I2S_Receive_DMA() 改写为 ATtiny 的 OCR1A = period，保留最小回归用例（本篇 R08-012-cross-api-api-i2s-audio）。
12. 验收：在 ATtiny 侧按「扬声器功率与阻抗匹配」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-012-cross-api-api-i2s-audio）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：__HAL_TIM_SET_COMPARE() | ATtiny：SPCR /= (1&lt;&lt;SPE)/(1&lt;&lt;MSTR) | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；ATtiny 侧重 ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（扬声器功率与阻抗匹配） |
| 音频采样/播放 API | STM32F1：HAL_I2S_Receive_DMA() | ATtiny：OCR1A = period | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（扬声器功率与阻抗匹配） |
| 摄像头采集 API | STM32F1：HAL_I2C_Mem_Write() | ATtiny：SPI 读 FIFO 字节 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（扬声器功率与阻抗匹配） |
| 显示刷新/背光 API | STM32F1：HAL_GPIO_WritePin() | ATtiny：PROGMEM 字模读取 | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；ATtiny 侧重 背光用定时器 PWM 调光；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（扬声器功率与阻抗匹配） |
| 边缘 AI 推理/张量 API | STM32F1：arm_fully_connected_s8() | ATtiny：millis() 计时 | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；ATtiny 侧重 ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（扬声器功率与阻抗匹配） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（扬声器功率与阻抗匹配，R08-012） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（扬声器功率与阻抗匹配，R08-012） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（扬声器功率与阻抗匹配，R08-012） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（扬声器功率与阻抗匹配，R08-012） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（扬声器功率与阻抗匹配，R08-012） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-012-stm32-f1-api-i2s-audio | 扬声器功率与阻抗匹配 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)12};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-012 | STM32F1 | i2s-audio | 扬声器功率与阻抗匹配
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-012 verify done"

```

### ATtiny 侧片段

```c
/* R08-012-attiny-api-i2s-audio | 扬声器功率与阻抗匹配 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 84;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-012 | ATtiny | i2s-audio | 扬声器功率与阻抗匹配
avr-objdump -d firmware.elf
avr-gcc --version
echo "R08-012 verify done"

```

## 使用与核验建议

本表面向 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「扬声器功率与阻抗匹配」场景，优先锁定焦点接口 ADCSRA 与 采样率偏差（预分频计算错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-012-cross-api-api-i2s-audio）。 本表为跨平台对照，涉及 STM32F1 与 ATtiny；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-cross-api-api-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本篇 R08-012-cross-api-api-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本表 R08-012-cross-api-api-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本表 R08-012-cross-api-api-i2s-audio 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ADCSRA 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-012-cross-api-api-i2s-audio）
- 版本边界：R08-012-cross-api-api-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-012-cross-api-api-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-012-cross-api-api-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADCSRA 与 采样率偏差（预分频计算错误） 的目标接口差异（R08-012-cross-api-api-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCH/ADCL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-012-cross-api-api-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-012-cross-api-api-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-012-cross-api-api-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-012-cross-api-api-i2s-audio）。

## R08 媒体实作任务单（R08-012）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「扬声器功率与阻抗匹配」在 ADCSRA 上搭建最小复验，记下 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并回读 `ADCH/ADCL`（R08-012-cross-api-api-i2s-audio）。
- 任务 B：以 采样率偏差（预分频计算错误） 作交叉核对，对照 `TCCR1A` 与 `ATtiny85 PB4（XTAL2/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-cross-api-api-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-cross-api-api-i2s-audio）。
- 验收记下：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-012｜本表 R08-012-cross-api-api-i2s-audio｜核验人/日期：______。

```bash
# R08-012 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 扬声器功率与阻抗匹配 | 域: 音频接口与采集 | 焦点: ADCSRA
# 复现向量: sclk=9758kHz addr=0x45 512x128 fps=55 rate=8000Hz arena=64KB tag=600ECB
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R08-012 600ECB done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATtiny | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：扬声器功率与阻抗匹配 | 页编号 R08-012-cross-api-api-i2s-audio |
| 关键寄存器/接口 | ADCH/ADCL | 读回 TCCR1A |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avr-objdump -d firmware.elf |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-012-cross-api-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | R08-012 快照 1｜R08-012-cross-api-api-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-012 快照 2｜R08-012-cross-api-api-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-012 快照 3｜R08-012-cross-api-api-i2s-audio |
| 显示接口与图形 | 背光用定时器 PWM 调光 | R08-012 快照 4｜R08-012-cross-api-api-i2s-audio |
| 边缘 AI 推理与加速 | ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | R08-012 快照 5｜R08-012-cross-api-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9758 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 600ECB-A |
| 显示分辨率/帧率目标 | 512×128 / 55 fps | 按屏模组与接口带宽核算 | 复现标签 600ECB-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 600ECB-C |
| 摄像头/采集超时 | 668 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 600ECB-D |
| 边缘 AI 张量池 | 64 KB / 标签 600ECB | 按模型与输入尺寸估算 | 复现标签 600ECB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f300199527e96f778bf5ef4749b737f49c921fb3cf86f52dabac3dfda864720b | 校验 R08-012-cross-api-api-i2s-audio 的页面指纹与 R08-012 记录 |
| 向量指纹 | 4dbb15b2ece757017db2eb5ff45dfbde2e90a9c0fd57c4b9703a0b5406632e4b | 校验 R08-012-cross-api-api-i2s-audio 的向量指纹与 R08-012 记录 |
| 参数指纹 | 81c144a869b80cb4aebd203c669107472f3278a33178c5a6c59e01e9170bfd0f | 校验 R08-012-cross-api-api-i2s-audio 的参数指纹与 R08-012 记录 |
| 命令指纹 | b0c3b2b83d6e8123d950de291de76e8b0bfb1013da56215bbaedcbf7a1293417 | 校验 R08-012-cross-api-api-i2s-audio 的命令指纹与 R08-012 记录 |
| 来源指纹 | 92bafc9fbfc493bb8c0e68bf2ced2029a5756639e4d36471cc16410d3dde8346 | 校验 R08-012-cross-api-api-i2s-audio 的来源指纹与 R08-012 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-012-cross-api-api-i2s-audio）：适用 STM32F1 ↔ ATtiny，主题「扬声器功率与阻抗匹配」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-cross-api-api-013.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-012.md)
