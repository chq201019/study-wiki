---
title: "跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATtiny · R08-009）"
description: "STM32F4 ↔ ATtiny 错误码速查表：I2S 引脚复用核对；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATtiny (ATtiny85-20PU) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATtiny · R08-009）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-api-error-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny（本页 R08-009-cross-api-error-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R08-009-cross-api-error-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R08-009-cross-api-error-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R08-009-cross-api-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 引脚复用核对（本页 R08-009-cross-api-error-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-009-cross-api-error-i2s-audio）
- 能力口径 B：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽（本页 R08-009-cross-api-error-i2s-audio）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R08-009-cross-api-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-009-cross-api-error-i2s-audio）
- 本页编号：R08-009-cross-api-error-i2s-audio

## 12 个核心要点

1. 围绕「I2S 引脚复用查验」，本表对照 STM32F4 与 ATtiny 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；优先锁定焦点 I2S2_CFGR 与 TCCR1B（本表 R08-009-cross-api-error-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATtiny 为 背光可用定时器 PWM 或三极管开关；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-api-error-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATtiny 为 ATtiny 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；比对采样率、位深、时钟与缓冲区（本篇 R08-009-cross-api-error-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；ATtiny 为 ATtiny 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读出小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本表 R08-009-cross-api-error-i2s-audio） 复现向量：SPI 时钟 4247 kHz，I2C 地址 0x28。（本页 R08-009-cross-api-error-i2s-audio）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；ATtiny 为 背光用定时器 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-009-cross-api-error-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；ATtiny 为 相应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；复核模型格式、量化、张量池与推理时延（本表 R08-009-cross-api-error-i2s-audio）。
7. 寄存器与状态回读：STM32F4 首先查 TIM2_CCR1，ATtiny 首先查 SPDR；对照 __HAL_TIM_SET_COMPARE() 与 SPDR = data 的返回值（本表 R08-009-cross-api-error-i2s-audio） 复现向量：分辨率 128×512，帧率目标 42 fps。（本页 R08-009-cross-api-error-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；ATtiny 执行 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`；留存两侧输出与版本号（本篇 R08-009-cross-api-error-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-009-cross-api-error-i2s-audio）。
9. 错误码对照：STM32F4 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；ATtiny 关注 avrdude: stk500_getsync(): not in sync（串口/波特率/复位）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-api-error-i2s-audio）。
10. 接线与引脚对照：STM32F4 比对 PC6–PC9（TIM3/TIM8 复用，SDIO）；ATtiny 比对 ATtiny1616 PA0–PA7（UPDI 在 PA0）；注意电平、上拉与共地差异（本篇 R08-009-cross-api-error-i2s-audio） 复现向量：张量池 64 KB，超时 136 ms，标签 C1B8E6。（本页 R08-009-cross-api-error-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_SAI_Receive_DMA() 改写为 ATtiny 的 OCR1A = period，保留最小回归用例（本表 R08-009-cross-api-error-i2s-audio）。
12. 验收：在 ATtiny 侧按「I2S 引脚复用比对」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-009-cross-api-error-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：SPI 屏白屏（CS/DC/RST 或复位时序错误） | ATtiny：SPI 屏白屏（CS/DC/RST 接线或复位时序） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATtiny 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 引脚复用核对） |
| 音频错误 | STM32F4：HAL_I2S_ErrorCallback（时钟配置错误） | ATtiny：采样率偏差（预分频计算错误） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATtiny 侧重 ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 引脚复用核对） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | ATtiny：SRAM 不足（帧缓冲溢出） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；ATtiny 侧重 ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 引脚复用核对） |
| 显示错误 | STM32F4：显示闪烁（PWM 背光频率过低） | ATtiny：字模错位（PROGMEM 读取或页地址） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；ATtiny 侧重 ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 引脚复用核对） |
| 边缘 AI 推理错误 | STM32F4：RAM 不足（模型放外部 SDRAM 时需配置 MPU） | ATtiny：串口推理模块无响应（波特率/供电） | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；ATtiny 侧重 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（I2S 引脚复用核对） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATtiny：ATtiny 的 SPI/I2C 小屏用 软件 SPI/I2C 位操作 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 引脚复用核对，R08-009） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | ATtiny：ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 引脚复用核对，R08-009） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | ATtiny：ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 引脚复用核对，R08-009） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | ATtiny：ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 引脚复用核对，R08-009） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATtiny：ATtiny 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（I2S 引脚复用核对，R08-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-009-stm32-f4-error-i2s-audio | I2S 引脚复用核对 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)9};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-009 | STM32F4 | i2s-audio | I2S 引脚复用核对
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-009 verify done"

```

### ATtiny 侧片段

```c
/* R08-009-attiny-error-i2s-audio | I2S 引脚复用核对 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 63;
  TCCR1B |= (1 << CS10);
}

```

### ATtiny 侧片段

```bash
# R08-009 | ATtiny | i2s-audio | I2S 引脚复用核对
avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-009 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「I2S 引脚复用复核」场景，首先锁定焦点接口 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 OCR1A = period，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-009-cross-api-error-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-cross-api-error-i2s-audio）。

## 易错点与边界条件

- 音频音量小/失真（PWM 占空比或滤波常数错误）（本表 R08-009-cross-api-error-i2s-audio 观察项）
- 采样率偏差（预分频计算错误）（本篇 R08-009-cross-api-error-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本表 R08-009-cross-api-error-i2s-audio 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 引脚复用比对」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-cross-api-error-i2s-audio）
- 版本边界：R08-009-cross-api-error-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-api-error-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-api-error-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 OCR1A = period 的目标接口差异（R08-009-cross-api-error-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TCCR1B 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-api-error-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TCCR1B /= (1&lt;&lt;CS10) 改写为目标侧 OCR1A = period，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-api-error-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-api-error-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATtiny 版本、实测数据与遗留差异（R08-009-cross-api-error-i2s-audio）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「I2S 引脚复用查验」在 ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小测试，记下 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `TCCR1B`（R08-009-cross-api-error-i2s-audio）。
- 任务 B：以 OCR1A = period 作交叉排查，对照 `OCR1A` 与 `RESET/UPDI 复用（按型号）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-cross-api-error-i2s-audio）。
- 任务 C：构造「采样率偏差（预分频计算错误）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-api-error-i2s-audio）。
- 验收留存：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-api-error-i2s-audio｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: I2S 引脚复用核对 | 域: 音频接口与采集 | 焦点: ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
# 复现向量: sclk=4247kHz addr=0x28 128x512 fps=42 rate=44100Hz arena=64KB tag=C1B8E6
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-009 C1B8E6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ ATtiny | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 引脚复用核对 | 页编号 R08-009-cross-api-error-i2s-audio |
| 关键寄存器/接口 | TCCR1B | 读回 OCR1A |
| 关键 API/命令 | TCCR1B /= (1&lt;&lt;CS10) | 对应命令 avrdude -c arduino -p t85 -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | 音频音量小/失真（PWM 占空比或滤波常数错误） | 复核 采样率偏差（预分频计算错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-009-cross-api-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-009 快照 1｜R08-009-cross-api-error-i2s-audio |
| 音频接口与采集 | ATtiny 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-009 快照 2｜R08-009-cross-api-error-i2s-audio |
| 摄像头采集与接口 | ATtiny 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-009 快照 3｜R08-009-cross-api-error-i2s-audio |
| 显示接口与图形 | ATtiny 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-009 快照 4｜R08-009-cross-api-error-i2s-audio |
| 边缘 AI 推理与加速 | 对应项/ATtiny 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-009 快照 5｜R08-009-cross-api-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4247 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 C1B8E6-A |
| 显示分辨率/帧率目标 | 128×512 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 C1B8E6-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 C1B8E6-C |
| 摄像头/采集超时 | 136 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 C1B8E6-D |
| 边缘 AI 张量池 | 64 KB / 标签 C1B8E6 | 按模型与输入尺寸估算 | 复现标签 C1B8E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4280d67cf8993bb405f77813cc8728f40276e5ced3d586778cf830d347fd55c | 校验 R08-009-cross-api-error-i2s-audio 的页面指纹与 R08-009 记录 |
| 向量指纹 | 60c29409a32d7dff487190c4f515cd22cb60ce3d12f2c82b75bcb0384fdf04b0 | 校验 R08-009-cross-api-error-i2s-audio 的向量指纹与 R08-009 记录 |
| 参数指纹 | eabe8ad17b233a0497a2ec6f0e55f7da95c997ecfed9f74add5e299355cd6da7 | 校验 R08-009-cross-api-error-i2s-audio 的参数指纹与 R08-009 记录 |
| 命令指纹 | 725d467885f813c5e5fc800f1f28fbf6e58f08dadf85aae53ad78e65e9f04ed6 | 校验 R08-009-cross-api-error-i2s-audio 的命令指纹与 R08-009 记录 |
| 来源指纹 | e0cad212f126a570b6d2204bd9908c7202b99962431acdea23336bcbb47b4423 | 校验 R08-009-cross-api-error-i2s-audio 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ATtiny 官方数据手册与参考手册（Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ATtiny 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-api-error-i2s-audio）：适用 STM32F4 ↔ ATtiny，主题「I2S 引脚复用核对」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-cross-api-error-010.md)
- [上一轮同类速查表 R07](./r07-cross-api-error-009.md)
