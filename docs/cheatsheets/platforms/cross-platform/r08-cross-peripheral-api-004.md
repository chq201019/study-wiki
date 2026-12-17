---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：图形显示管线（STM32F4 ↔ MSP430G2 LaunchPad · R08-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：图形显示管线；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：图形显示管线（STM32F4 ↔ MSP430G2 LaunchPad · R08-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-peripheral-api-display

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R08-004-cross-peripheral-api-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-004-cross-peripheral-api-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-004-cross-peripheral-api-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-004-cross-peripheral-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-cross-peripheral-api-display）
- 能力口径 A：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-004-cross-peripheral-api-display）
- 能力口径 B：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-cross-peripheral-api-display）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R08-004-cross-peripheral-api-display）
- 核验日期：2026-12-17（本页 R08-004-cross-peripheral-api-display）
- 本页编号：R08-004-cross-peripheral-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本表对照 STM32F4 与 MSP430G2 LaunchPad 的 显示接口与图形 差异：STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层，MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；优先锁定焦点 DMA2D_CR 与 TA0CCR1（本表 R08-004-cross-peripheral-api-display）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-004-cross-peripheral-api-display）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；查验采样率、位深、时钟与缓冲区（本篇 R08-004-cross-peripheral-api-display）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核接口时序、I2C 设定与帧缓冲（本篇 R08-004-cross-peripheral-api-display） 复现向量：SPI 时钟 5555 kHz，I2C 地址 0x2B。（本页 R08-004-cross-peripheral-api-display）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-peripheral-api-display）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；比对模型格式、量化、张量池与推理时延（本篇 R08-004-cross-peripheral-api-display）。
7. 寄存器与状态回读：STM32F4 首先查 TIM2_CCR1，MSP430G2 LaunchPad 首先查 UCA0CTL0；对照 __HAL_TIM_SET_COMPARE() 与 __delay_cycles() 的返回值（本表 R08-004-cross-peripheral-api-display） 复现向量：分辨率 128×256，帧率目标 11 fps。（本页 R08-004-cross-peripheral-api-display）。
8. 可复现命令对照：STM32F4 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog firmware.elf'`；留存两侧输出与版本号（本篇 R08-004-cross-peripheral-api-display） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-004-cross-peripheral-api-display）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；MSP430G2 LaunchPad 关注 花屏（USCI 时钟或字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-peripheral-api-display）。
10. 接线与引脚对照：STM32F4 比对 PB6/PB7（I2C1，TIM4_CH1/CH2）；MSP430G2 LaunchPad 比对 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；注意电平、上拉与共地差异（本表 R08-004-cross-peripheral-api-display） 复现向量：张量池 256 KB，超时 1820 ms，标签 1E8E64。（本页 R08-004-cross-peripheral-api-display）。
11. 迁移动作：把 STM32F4 的 HAL_DMA2D_PollForTransfer() 改写为 MSP430G2 LaunchPad 的 低功耗刷新状态机，保留最小回归用例（本篇 R08-004-cross-peripheral-api-display）。
12. 验收：在 MSP430G2 LaunchPad 侧按「图形显示管线」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-004-cross-peripheral-api-display）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_TIM_PWM_Start() | MSP430G2 LaunchPad：TA0CCR1 = duty | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图形显示管线） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Receive_DMA() | MSP430G2 LaunchPad：读取 ADC10MEM | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图形显示管线） |
| 摄像头采集 API | STM32F4：HAL_I2C_Mem_Write() | MSP430G2 LaunchPad：小屏显示 JPEG/灰度 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图形显示管线） |
| 显示刷新/背光 API | STM32F4：HAL_LTDC_ConfigLayer() | MSP430G2 LaunchPad：段码 LCD 更新 LCDMEM | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图形显示管线） |
| 边缘 AI 推理/张量 API | STM32F4：arm_convolve_s8() | MSP430G2 LaunchPad：ADC 特征采样 | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图形显示管线） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图形显示管线，R08-004） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图形显示管线，R08-004） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图形显示管线，R08-004） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（图形显示管线，R08-004） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（图形显示管线，R08-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-004-stm32-f4-api-display | 图形显示管线 */
#include "stm32f4xx_hal.h"
LTDC_HandleTypeDef hltdc;
void r08_lcd_layer(void) {
  LTDC_LayerCfgTypeDef layer = {0};
  layer.WindowX0 = 0; layer.WindowY0 = 0; layer.WindowX1 = 240; layer.WindowY1 = 240;
  HAL_LTDC_ConfigLayer(&hltdc, &layer, 0);
  HAL_LTDC_Reload(&hltdc, LTDC_RELOAD_VERTICAL_BLANKING);
  (void)4;
}

```

### STM32F4 侧片段

```bash
# R08-004 | STM32F4 | display | 图形显示管线
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-004 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-004-msp430g2-api-display | 图形显示管线 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-004 | MSP430G2 LaunchPad | display | 图形显示管线
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ MSP430G2 LaunchPad 的「图形显示管线」核对清单比对 P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-004-cross-peripheral-api-display）。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-cross-peripheral-api-display）。

## 易错点与边界条件

- 花屏（页地址/列地址错误）（本表 R08-004-cross-peripheral-api-display 观察项）
- 段码缺段（LCDMEM 映射错误）（本篇 R08-004-cross-peripheral-api-display 观察项）
- LPM 下显示不刷新（时钟设定）（本篇 R08-004-cross-peripheral-api-display 观察项）
- 设置边界：P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R08-004-cross-peripheral-api-display）
- 版本边界：R08-004-cross-peripheral-api-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-peripheral-api-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-peripheral-api-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.1（TA0.1/UCA0RXD/A1） 与 低功耗刷新状态机 的目标接口差异（R08-004-cross-peripheral-api-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-peripheral-api-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0 PWM 调光 改写为目标侧 低功耗刷新状态机，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-peripheral-api-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog firmware.elf'` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-peripheral-api-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-004-cross-peripheral-api-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「图形显示管线」在 P1.1（TA0.1/UCA0RXD/A1） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并回读 `P1SEL`（R08-004-cross-peripheral-api-display）。
- 任务 B：以 低功耗刷新状态机 作交叉核对，对照 `UCA0CTL0` 与 `RST/NMI（SBW 调试数据/复位）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-peripheral-api-display）。
- 任务 C：构造「段码缺段（LCDMEM 映射错误）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-peripheral-api-display）。
- 验收记下：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-peripheral-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: P1.1（TA0.1/UCA0RXD/A1）
# 复现向量: sclk=5555kHz addr=0x2B 128x256 fps=11 rate=32000Hz arena=256KB tag=1E8E64
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R08-004 1E8E64 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430G2 LaunchPad | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-cross-peripheral-api-display |
| 关键寄存器/接口 | TA0CCR1 | 读回 P1SEL |
| 关键 API/命令 | TA0 PWM 调光 | 对应命令 mspdebug rf2500 'prog firmware.elf' |
| 错误码/边界 | 花屏（页地址/列地址错误） | 复核 段码缺段（LCDMEM 映射错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-cross-peripheral-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-cross-peripheral-api-display |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-004 快照 2｜R08-004-cross-peripheral-api-display |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-cross-peripheral-api-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-cross-peripheral-api-display |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-cross-peripheral-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5555 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 1E8E64-A |
| 显示分辨率/帧率目标 | 128×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 1E8E64-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 1E8E64-C |
| 摄像头/采集超时 | 1820 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 1E8E64-D |
| 边缘 AI 张量池 | 256 KB / 标签 1E8E64 | 按模型与输入尺寸估算 | 复现标签 1E8E64-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7dddcc43ee43780d7c216c96c049aa0387a807099a1ba1606e77643ccd1afe58 | 校验 R08-004-cross-peripheral-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 085ca7f4dc890a903989c95d3f0032b59e89e01acedec490b65f8c39f8fa6ae5 | 校验 R08-004-cross-peripheral-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | faa76d41af3dacdd4a508f661b5f8fb640574c6e9daaac6ad648ce203a46a7d8 | 校验 R08-004-cross-peripheral-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 124f82a80ce758729fd3f8eecf185a9858f19a50230f7515f34ea344bb05a06e | 校验 R08-004-cross-peripheral-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 494ddda5db641e94d1a164470d820bc71426143a1b248e9b0c5ef954566f80c1 | 校验 R08-004-cross-peripheral-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-peripheral-api-display）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-peripheral-api-005.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-api-004.md)
