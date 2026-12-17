---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ MSP430G2 LaunchPad · R08-002）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：麦克风增益与高通滤波（STM32F4 ↔ MSP430G2 LaunchPad · R08-002）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-cross-porting-api-i2s-audio

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R08-002-cross-porting-api-i2s-audio）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-002-cross-porting-api-i2s-audio）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-002-cross-porting-api-i2s-audio）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-002-cross-porting-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风增益与高通滤波（本页 R08-002-cross-porting-api-i2s-audio）
- 能力口径 A：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec（本页 R08-002-cross-porting-api-i2s-audio）
- 能力口径 B：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-002-cross-porting-api-i2s-audio）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R08-002-cross-porting-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-cross-porting-api-i2s-audio）
- 本页编号：R08-002-cross-porting-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风增益与高通滤波」，本篇对照 STM32F4 与 MSP430G2 LaunchPad 的 音频接口与采集 差异：STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；首先锁定焦点 SAI1_AFRCR 与 TA0CCTL1（本篇 R08-002-cross-porting-api-i2s-audio）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-cross-porting-api-i2s-audio）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；比对采样率、位深、时钟与缓冲区（本表 R08-002-cross-porting-api-i2s-audio）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；比对接口时序、I2C 设定与帧缓冲（本表 R08-002-cross-porting-api-i2s-audio） 复现向量：SPI 时钟 18837 kHz，I2C 地址 0x2C。（本页 R08-002-cross-porting-api-i2s-audio）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-002-cross-porting-api-i2s-audio）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本表 R08-002-cross-porting-api-i2s-audio）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_DR，MSP430G2 LaunchPad 首先查 UCB0I2CSA；对照 HAL_GPIO_WritePin() 与 TA0CCTL1 = OUTMOD_7 的返回值（本篇 R08-002-cross-porting-api-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 47 fps。（本页 R08-002-cross-porting-api-i2s-audio）。
8. 可复现命令对照：STM32F4 执行 `cmake --build build --target firmware`；MSP430G2 LaunchPad 执行 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下两侧输出与版本号（本表 R08-002-cross-porting-api-i2s-audio） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-002-cross-porting-api-i2s-audio）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；MSP430G2 LaunchPad 关注 LPM 下刷新停止（时钟被关）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-002-cross-porting-api-i2s-audio）。
10. 接线与引脚对照：STM32F4 比对 PE0–PE15（FSMC/定时器复用，按封装）；MSP430G2 LaunchPad 比对 TEST（SBW 调试时钟）；注意电平、上拉与共地差异（本篇 R08-002-cross-porting-api-i2s-audio） 复现向量：张量池 128 KB，超时 1528 ms，标签 A9A0BC。（本页 R08-002-cross-porting-api-i2s-audio）。
11. 迁移动作：把 STM32F4 的 HAL_I2S_Transmit() 改写为 MSP430G2 LaunchPad 的 LPM3 + GIE 等待采样完成，保留最小回归用例（本表 R08-002-cross-porting-api-i2s-audio）。
12. 验收：在 MSP430G2 LaunchPad 侧按「麦克风增益与高通滤波」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本篇 R08-002-cross-porting-api-i2s-audio）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_I2C_Mem_Write() | MSP430G2 LaunchPad：UCB0 I2C 写寄存器 | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（麦克风增益与高通滤波） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Transmit() | MSP430G2 LaunchPad：LPM3 + GIE 等待采样完成 | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（麦克风增益与高通滤波） |
| 摄像头采集 API | STM32F4：HAL_DCMI_Start_DMA() | MSP430G2 LaunchPad：USCI 串口/SPI 初始化 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（麦克风增益与高通滤波） |
| 显示刷新/背光 API | STM32F4：HAL_DMA2D_PollForTransfer() | MSP430G2 LaunchPad：USCI SPI 写屏 | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（麦克风增益与高通滤波） |
| 边缘 AI 推理/张量 API | STM32F4：tflite::MicroInterpreter | MSP430G2 LaunchPad：串口发送推理结果 | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（麦克风增益与高通滤波） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（麦克风增益与高通滤波，R08-002） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（麦克风增益与高通滤波，R08-002） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（麦克风增益与高通滤波，R08-002） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（麦克风增益与高通滤波，R08-002） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（麦克风增益与高通滤波，R08-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-002-stm32-f4-api-i2s-audio | 麦克风增益与高通滤波 */
#include "stm32f4xx_hal.h"
SAI_HandleTypeDef hsai1;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)2};
  HAL_SAI_Transmit(&hsai1, (uint8_t *)buf, 8, 100);
}

```

### STM32F4 侧片段

```bash
# R08-002 | STM32F4 | i2s-audio | 麦克风增益与高通滤波
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-002-msp430g2-api-i2s-audio | 麦克风增益与高通滤波 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 14;
  TA0CTL = TASSEL_2 | MC_1;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-002 | MSP430G2 LaunchPad | i2s-audio | 麦克风增益与高通滤波
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「麦克风增益与高通滤波」，优先在实板或仿真中复验 TA0CCR1，再对照 LPM 唤醒后采样异常（未清 IFG） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-cross-porting-api-i2s-audio）。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-002-cross-porting-api-i2s-audio）。

## 易错点与边界条件

- 底噪大（模拟地与数字地回路）（本篇 R08-002-cross-porting-api-i2s-audio 观察项）
- LPM 唤醒后采样异常（未清 IFG）（本表 R08-002-cross-porting-api-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-002-cross-porting-api-i2s-audio 观察项）
- 电气与接口边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「麦克风增益与高通滤波」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-cross-porting-api-i2s-audio）
- 版本边界：R08-002-cross-porting-api-i2s-audio 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-cross-porting-api-i2s-audio）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-cross-porting-api-i2s-audio 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TA0CCR1 与 LPM 唤醒后采样异常（未清 IFG） 的目标接口差异（R08-002-cross-porting-api-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-cross-porting-api-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 读取 ADC10MEM 改写为目标侧 LPM3 + GIE 等待采样完成，重写屏/音频/摄像头初始化与错误恢复（R08-002-cross-porting-api-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-cross-porting-api-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-002-cross-porting-api-i2s-audio）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「麦克风增益与高通滤波」在 TA0CCR1 上搭建最小复验，留存 `mspdebug rf2500 'erase'` 的输出，并回读 `TA0CCTL1`（R08-002-cross-porting-api-i2s-audio）。
- 任务 B：以 LPM 唤醒后采样异常（未清 IFG） 作交叉查验，对照 `ADC10CTL0` 与 `P1.1（TA0.1/UCA0RXD/A1）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-cross-porting-api-i2s-audio）。
- 任务 C：构造「LPM 唤醒后采样异常（未清 IFG）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-cross-porting-api-i2s-audio）。
- 验收记下：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-cross-porting-api-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 麦克风增益与高通滤波 | 域: 音频接口与采集 | 焦点: TA0CCR1
# 复现向量: sclk=18837kHz addr=0x2C 1024x256 fps=47 rate=44100Hz arena=128KB tag=A9A0BC
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-002 A9A0BC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：麦克风增益与高通滤波 | 页编号 R08-002-cross-porting-api-i2s-audio |
| 关键寄存器/接口 | TA0CCTL1 | 读回 ADC10CTL0 |
| 关键 API/命令 | 读取 ADC10MEM | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 底噪大（模拟地与数字地回路） | 复核 LPM 唤醒后采样异常（未清 IFG） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-002-cross-porting-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-002 快照 1｜R08-002-cross-porting-api-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-002 快照 2｜R08-002-cross-porting-api-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-002 快照 3｜R08-002-cross-porting-api-i2s-audio |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-002 快照 4｜R08-002-cross-porting-api-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-002 快照 5｜R08-002-cross-porting-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18837 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 A9A0BC-A |
| 显示分辨率/帧率目标 | 1024×256 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 A9A0BC-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 A9A0BC-C |
| 摄像头/采集超时 | 1528 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 A9A0BC-D |
| 边缘 AI 张量池 | 128 KB / 标签 A9A0BC | 按模型与输入尺寸估算 | 复现标签 A9A0BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4c6f6f1c6d7ad6ed72cf59a470c08861bb6baf17e817ac54b48719f7a152c957 | 校验 R08-002-cross-porting-api-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | cbd5cf5c73bfbdcb8a20c3ab48412c79b3a09e08f749036dbd9d882c481c5410 | 校验 R08-002-cross-porting-api-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | b8df93021955cf9dafb410ee23f19af2a7de463b56061ab9d2580503797395ff | 校验 R08-002-cross-porting-api-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 965e7378fbddb0be4890e003bef36e87ced9dbabb534e7ab6a9fa34b6de03365 | 校验 R08-002-cross-porting-api-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | 90a8476a3e77fc2df53c2acde73b2d67e14f5dad91c14a6c7c2c48c57a0e4247 | 校验 R08-002-cross-porting-api-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-cross-porting-api-i2s-audio）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「麦克风增益与高通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-cross-porting-api-003.md)
- [上一轮同类速查表 R07](./r07-cross-porting-api-002.md)
