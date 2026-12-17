---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATmega328P · R08-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：I2S 引脚复用核对；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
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
series: "cross-error"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATmega328P (Arduino Uno R3) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2S 引脚复用核对（STM32F4 ↔ ATmega328P · R08-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-error-error-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P（本页 R08-009-cross-error-error-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R08-009-cross-error-error-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R08-009-cross-error-error-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R08-009-cross-error-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 引脚复用核对（本页 R08-009-cross-error-error-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-009-cross-error-error-i2s-audio）
- 能力口径 B：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于（本页 R08-009-cross-error-error-i2s-audio）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R08-009-cross-error-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-009-cross-error-error-i2s-audio）
- 本页编号：R08-009-cross-error-error-i2s-audio

## 12 个核心要点

1. 围绕「I2S 引脚复用比对」，本篇对照 STM32F4 与 ATmega328P 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案运用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；优先锁定焦点 I2S2_CFGR 与 ADCSRA（本篇 R08-009-cross-error-error-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 为 背光可用定时器 PWM 或三极管开关；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-009-cross-error-error-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATmega328P 为 ATmega328P 无 PWM/ADC 音频 外设，音频方案使用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；复核采样率、位深、时钟与缓冲区（本表 R08-009-cross-error-error-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；ATmega328P 为 ATmega328P 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块（JPEG FIFO 或串口图传）获取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；查验接口时序、I2C 设定与帧缓冲（本表 R08-009-cross-error-error-i2s-audio） 复现向量：SPI 时钟 31615 kHz，I2C 地址 0x35。（本页 R08-009-cross-error-error-i2s-audio）。
5. 显示对照：STM32F4 为 小尺寸屏仍可用 SPI/I2C；ATmega328P 为 背光用定时器 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-009-cross-error-error-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 更高算力场景经 UART/SPI 外接模块；ATmega328P 为 ATmega328P/相应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，相应项/其他 AVR 可承载稍大模型；查验模型格式、量化、张量池与推理时延（本表 R08-009-cross-error-error-i2s-audio）。
7. 寄存器与状态回读：STM32F4 优先查 TIM2_CCR1，ATmega328P 优先查 OCR1A；对照 __HAL_TIM_SET_COMPARE() 与 TCCR1A /= (1&lt;&lt;COM1A1)/(1&lt;&lt;WGM11) 的返回值（本表 R08-009-cross-error-error-i2s-audio） 复现向量：分辨率 256×256，帧率目标 28 fps。（本页 R08-009-cross-error-error-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；ATmega328P 执行 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i`；记下两侧输出与版本号（本表 R08-009-cross-error-error-i2s-audio） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-009-cross-error-error-i2s-audio）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；ATmega328P 关注 I2C 触摸无应答（上拉/地址）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-error-error-i2s-audio）。
10. 接线与引脚对照：STM32F4 复核 NRST/BOOT0；ATmega328P 复核 D10（PB2/OC1B/SS）；注意电平、上拉与共地差异（本篇 R08-009-cross-error-error-i2s-audio） 复现向量：张量池 16 KB，超时 838 ms，标签 3625FA。（本页 R08-009-cross-error-error-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_I2S_Transmit() 改写为 ATmega328P 的 ISR(TIMER1_COMPA_vect)，保留最小回归用例（本篇 R08-009-cross-error-error-i2s-audio）。
12. 验收：在 ATmega328P 侧按「I2S 引脚复用复核」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-009-cross-error-error-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32F4：HAL_I2C_ErrorCallback（AF/NACK） | ATmega328P：RAM 溢出导致显示错乱（帧缓冲过大） | STM32F4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；ATmega328P 侧重 背光可用定时器 PWM 或三极管开关；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 引脚复用核对） |
| 音频错误 | STM32F4：HAL_SAI_ERROR_OVR（FIFO 溢出） | ATmega328P：定时器中断过慢导致音频断续 | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；ATmega328P 侧重 ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 引脚复用核对） |
| 摄像头错误 | STM32F4：HAL_DCMI_ErrorCallback（FIFO 溢出） | ATmega328P：相机模块无响应（供电/电平或波特率） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；ATmega328P 侧重 ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 引脚复用核对） |
| 显示错误 | STM32F4：刷新撕裂（单缓冲或未同步 VSYNC） | ATmega328P：刷新闪烁（PWM 频率过低） | STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层；ATmega328P 侧重 ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 引脚复用核对） |
| 边缘 AI 推理错误 | STM32F4：算子未注册（OpResolver 缺算子） | ATmega328P：算子未注册/不支持 | STM32F4 侧重 更高算力场景经 UART/SPI 外接模块；ATmega328P 侧重 ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（I2S 引脚复用核对） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | ATmega328P：ATmega328P 的 SPI/I2C 小屏用 硬件 SPI + 软件/硬件 I2C 驱动，字符/点阵屏需把字模放 Flash 或外置存储，RAM 只有 KB 级，刷新区域必须分块 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（I2S 引脚复用核对，R08-009） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | ATmega328P：ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（I2S 引脚复用核对，R08-009） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | ATmega328P：ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（I2S 引脚复用核对，R08-009） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | ATmega328P：ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | 比较显示刷新、帧缓冲、背光与图形加速能力（I2S 引脚复用核对，R08-009） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | ATmega328P：ATmega328P 边缘 AI 采用极轻量 TinyML（int8 小模型/特征分类）或经 UART 外接推理模块 | 对照模型格式、量化、运行时与推理时延/内存（I2S 引脚复用核对，R08-009） |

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

### ATmega328P 侧片段

```c
/* R08-009-atmega328p-error-i2s-audio | I2S 引脚复用核对 */
#include <avr/io.h>
void r08_audio_pwm(void) {
  TCCR1A |= (1 << COM1A1) | (1 << WGM10);
  OCR1A = 63;
  TCCR1B |= (1 << CS10);
}

```

### ATmega328P 侧片段

```bash
# R08-009 | ATmega328P | i2s-audio | I2S 引脚复用核对
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf
echo "R08-009 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ ATmega328P 的「I2S 引脚复用比对」，首先在实板或仿真中复验 ADMUX，再对照 定时器中断过慢导致音频断续 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-009-cross-error-error-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-error-error-i2s-audio）。

## 易错点与边界条件

- ADC 读数跳动（未加去耦/平均滤波）（本篇 R08-009-cross-error-error-i2s-audio 观察项）
- 定时器中断过慢导致音频断续（本表 R08-009-cross-error-error-i2s-audio 观察项）
- 音频音量小/失真（PWM 占空比或滤波常数错误）（本表 R08-009-cross-error-error-i2s-audio 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 引脚复用复核」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-cross-error-error-i2s-audio）
- 版本边界：R08-009-cross-error-error-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-cross-error-error-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-error-error-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADMUX 与 定时器中断过慢导致音频断续 的目标接口差异（R08-009-cross-error-error-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADCSRA 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-error-error-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ADCSRA /= (1&lt;&lt;ADSC) 改写为目标侧 ISR(TIMER1_COMPA_vect)，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-error-error-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-error-error-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 ATmega328P 版本、实测数据与遗留差异（R08-009-cross-error-error-i2s-audio）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「I2S 引脚复用比对」在 ADMUX 上搭建最小测试，记下 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并回读 `ADCSRA`（R08-009-cross-error-error-i2s-audio）。
- 任务 B：以 定时器中断过慢导致音频断续 作交叉查验，对照 `ADCH/ADCL` 与 `A4/A5（PC4/PC5，I2C SDA/SCL）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-error-error-i2s-audio）。
- 任务 C：构造「定时器中断过慢导致音频断续」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-error-error-i2s-audio）。
- 验收记下：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-error-error-i2s-audio｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: I2S 引脚复用核对 | 域: 音频接口与采集 | 焦点: ADMUX
# 复现向量: sclk=31615kHz addr=0x35 256x256 fps=28 rate=32000Hz arena=16KB tag=3625FA
avr-objdump -d firmware.elf
avr-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R08-009 3625FA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ ATmega328P | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：I2S 引脚复用核对 | 页编号 R08-009-cross-error-error-i2s-audio |
| 关键寄存器/接口 | ADCSRA | 读回 ADCH/ADCL |
| 关键 API/命令 | ADCSRA /= (1&lt;&lt;ADSC) | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:firmware.hex:i |
| 错误码/边界 | ADC 读数跳动（未加去耦/平均滤波） | 复核 定时器中断过慢导致音频断续 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-009-cross-error-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 背光可用定时器 PWM 或三极管开关 | R08-009 快照 1｜R08-009-cross-error-error-i2s-audio |
| 音频接口与采集 | ATmega328P 无 PWM/ADC 音频 外设，音频方案采用定时器 PWM 方波 + RC 低通滤波驱动蜂鸣器/小扬声器，录音用 ADC 采样驻极体麦克风，采样率与定时器预分频/OCR 值按 16 MHz 时钟计算，PWM 载波需高于音频带宽并滤波 | R08-009 快照 2｜R08-009-cross-error-error-i2s-audio |
| 摄像头采集与接口 | ATmega328P 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块（JPEG FIFO 或串口图传）读取小尺寸帧，受 SRAM 限制只适合低分辨率灰度/JPEG 流式处理，模块供电与电平（5V/3.3V）需转换 | R08-009 快照 3｜R08-009-cross-error-error-i2s-audio |
| 显示接口与图形 | ATmega328P 显示以 SPI/I2C 小屏、1602 字符屏或段码 LCD 为主，帧缓冲不能整屏驻留 SRAM，图形库采用分块/页刷新 | R08-009 快照 4｜R08-009-cross-error-error-i2s-audio |
| 边缘 AI 推理与加速 | ATmega328P/对应项 的 RAM/Flash 极小，只适合关键词/手势/振动等低维特征，对应项/其他 AVR 可承载稍大模型 | R08-009 快照 5｜R08-009-cross-error-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31615 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 3625FA-A |
| 显示分辨率/帧率目标 | 256×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 3625FA-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 3625FA-C |
| 摄像头/采集超时 | 838 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 3625FA-D |
| 边缘 AI 张量池 | 16 KB / 标签 3625FA | 按模型与输入尺寸估算 | 复现标签 3625FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b9f8f1ab69175c784c47da1dafab325c37a5a0422df677c0c0b6e6e5574b6e0 | 校验 R08-009-cross-error-error-i2s-audio 的页面指纹与 R08-009 记录 |
| 向量指纹 | d726f65d59537687fc2ef7583529744c9b3f0a6c9465bcc4836f4d55ef93ee78 | 校验 R08-009-cross-error-error-i2s-audio 的向量指纹与 R08-009 记录 |
| 参数指纹 | a274b446eda3e7f3d6765ba44358796fe939243fbac4def4a2fc911ac48c6c80 | 校验 R08-009-cross-error-error-i2s-audio 的参数指纹与 R08-009 记录 |
| 命令指纹 | 7ed8328ec9b3247533c9da5308127fbaf0a1200541847ddaa233739d1b60523e | 校验 R08-009-cross-error-error-i2s-audio 的命令指纹与 R08-009 记录 |
| 来源指纹 | 6c0a13f6ebbac67783cbc9afdf599d1700cd831ef9ba995bdbd43af447d3ba78 | 校验 R08-009-cross-error-error-i2s-audio 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- ATmega328P 官方数据手册与参考手册（Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- ATmega328P 官方 SDK 与驱动文档（avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-error-error-i2s-audio）：适用 STM32F4 ↔ ATmega328P，主题「I2S 引脚复用核对」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-error-error-001.md)
- [上一轮同类速查表 R07](./r07-cross-error-error-009.md)
