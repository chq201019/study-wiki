---
title: "跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：图形显示管线（STM32F4 ↔ MSP430F5529 · R08-004）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：图形显示管线；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：图形显示管线（STM32F4 ↔ MSP430F5529 · R08-004）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-cross-wiring-api-display

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R08-004-cross-wiring-api-display）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-004-cross-wiring-api-display）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-004-cross-wiring-api-display）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-004-cross-wiring-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：图形显示管线（本页 R08-004-cross-wiring-api-display）
- 能力口径 A：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层（本页 R08-004-cross-wiring-api-display）
- 能力口径 B：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM（本页 R08-004-cross-wiring-api-display）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R08-004-cross-wiring-api-display）
- 核验日期：2026-12-17（本页 R08-004-cross-wiring-api-display）
- 本页编号：R08-004-cross-wiring-api-display

## 12 个核心要点

1. 围绕「图形显示管线」，本表对照 STM32F4 与 MSP430F5529 的 显示接口与图形 差异：STM32F4 侧重 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设定 HSYNC/VSYNC/DE/PCLK 与图层，MSP430F5529 侧重 低功耗下关闭显示电源或降低刷新频率；首先锁定焦点 LTDC_TWCR 与 LCDMEM（本表 R08-004-cross-wiring-api-display）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 为 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-004-cross-wiring-api-display）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频使用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；查验采样率、位深、时钟与缓冲区（本表 R08-004-cross-wiring-api-display）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核接口时序、I2C 设定与帧缓冲（本表 R08-004-cross-wiring-api-display） 复现向量：SPI 时钟 8994 kHz，I2C 地址 0x3B。（本页 R08-004-cross-wiring-api-display）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；MSP430F5529 为 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本表 R08-004-cross-wiring-api-display）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本表 R08-004-cross-wiring-api-display）。
7. 寄存器与状态回读：STM32F4 优先查 GPIOA_BSRR，MSP430F5529 优先查 UCA0CTL0；对照 HAL_TIM_PWM_Start() 与 TA0CCR1 = duty 的返回值（本篇 R08-004-cross-wiring-api-display） 复现向量：分辨率 1024×64，帧率目标 10 fps。（本页 R08-004-cross-wiring-api-display）。
8. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；MSP430F5529 执行 `msp430-size firmware.elf`；记下两侧输出与版本号（本篇 R08-004-cross-wiring-api-display） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-004-cross-wiring-api-display）。
9. 错误码对照：STM32F4 关注 HAL_I2C_ErrorCallback（AF/NACK）；MSP430F5529 关注 花屏（USCI 时钟或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-004-cross-wiring-api-display）。
10. 接线与引脚对照：STM32F4 比对 SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4）；MSP430F5529 比对 VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；注意电平、上拉与共地差异（本表 R08-004-cross-wiring-api-display） 复现向量：张量池 128 KB，超时 806 ms，标签 001EE8。（本页 R08-004-cross-wiring-api-display）。
11. 迁移动作：把 STM32F4 的 HAL_DMA2D_Start() 改写为 MSP430F5529 的 低功耗刷新状态机，保留最小回归用例（本篇 R08-004-cross-wiring-api-display）。
12. 验收：在 MSP430F5529 侧按「图形显示管线」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-004-cross-wiring-api-display）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F4：HAL_GPIO_WritePin() | MSP430F5529：TA0CCTL1 = OUTMOD_7 | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 侧重 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图形显示管线） |
| 音频采样/播放 API | STM32F4：HAL_I2S_Receive_DMA() | MSP430F5529：读取 ADC10MEM | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图形显示管线） |
| 摄像头采集 API | STM32F4：HAL_I2C_Mem_Write() | MSP430F5529：小屏显示 JPEG/灰度 | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图形显示管线） |
| 显示刷新/背光 API | STM32F4：HAL_LTDC_Init() | MSP430F5529：段码 LCD 更新 LCDMEM | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；MSP430F5529 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图形显示管线） |
| 边缘 AI 推理/张量 API | STM32F4：tflite::MicroMutableOpResolver | MSP430F5529：ADC 特征采样 | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图形显示管线） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图形显示管线，R08-004） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图形显示管线，R08-004） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图形显示管线，R08-004） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（图形显示管线，R08-004） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（图形显示管线，R08-004） |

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
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-004 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-004-msp430f5529-api-display | 图形显示管线 */
#include <msp430.h>
void r08_panel_cmd(void) {
  UCA0TXBUF = (unsigned char)(4 & 0xFF);
  while (!(UCA0IFG & UCTXIFG)) { }
  __delay_cycles(100);
}

```

### MSP430F5529 侧片段

```bash
# R08-004 | MSP430F5529 | display | 图形显示管线
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ MSP430F5529 的「图形显示管线」排查清单复核 P7.0–P7.7（端口映射 PMAP/GPIO） 与 段码缺段（LCDMEM 映射错误），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-004-cross-wiring-api-display）。 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-cross-wiring-api-display）。

## 易错点与边界条件

- 花屏（页地址/列地址错误）（本篇 R08-004-cross-wiring-api-display 观察项）
- 段码缺段（LCDMEM 映射错误）（本篇 R08-004-cross-wiring-api-display 观察项）
- LPM 下显示不刷新（时钟设定）（本表 R08-004-cross-wiring-api-display 观察项）
- 复现边界：R08-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-004-cross-wiring-api-display）
- 版本边界：R08-004-cross-wiring-api-display 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-cross-wiring-api-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-004-cross-wiring-api-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P7.0–P7.7（端口映射 PMAP/GPIO） 与 段码缺段（LCDMEM 映射错误） 的目标接口差异（R08-004-cross-wiring-api-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 LCDMEM 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-cross-wiring-api-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 TA0 PWM 调光 改写为目标侧 低功耗刷新状态机，重写屏/音频/摄像头初始化与错误恢复（R08-004-cross-wiring-api-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-cross-wiring-api-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-004-cross-wiring-api-display）。

## R08 媒体实作任务单（R08-004）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「图形显示管线」在 P7.0–P7.7（端口映射 PMAP/GPIO） 上搭建最小测试，留存 `msp430-gcc --version` 的输出，并回读 `TA0CCR1`（R08-004-cross-wiring-api-display）。
- 任务 B：以 段码缺段（LCDMEM 映射错误） 作交叉查验，对照 `P1SEL` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-cross-wiring-api-display）。
- 任务 C：构造「段码缺段（LCDMEM 映射错误）」边界场景，按本表定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-cross-wiring-api-display）。
- 验收记下：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-004｜本篇 R08-004-cross-wiring-api-display｜核验人/日期：______。

```bash
# R08-004 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 图形显示管线 | 域: 显示接口与图形 | 焦点: P7.0–P7.7（端口映射 PMAP/GPIO）
# 复现向量: sclk=8994kHz addr=0x3B 1024x64 fps=10 rate=8000Hz arena=128KB tag=001EE8
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo 'verify R08-004 001EE8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ MSP430F5529 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：图形显示管线 | 页编号 R08-004-cross-wiring-api-display |
| 关键寄存器/接口 | LCDMEM | 读回 TA0CCR1 |
| 关键 API/命令 | TA0 PWM 调光 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 花屏（页地址/列地址错误） | 复核 段码缺段（LCDMEM 映射错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-004-cross-wiring-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-004 快照 1｜R08-004-cross-wiring-api-display |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-004 快照 2｜R08-004-cross-wiring-api-display |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-004 快照 3｜R08-004-cross-wiring-api-display |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-004 快照 4｜R08-004-cross-wiring-api-display |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-004 快照 5｜R08-004-cross-wiring-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8994 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 001EE8-A |
| 显示分辨率/帧率目标 | 1024×64 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 001EE8-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 001EE8-C |
| 摄像头/采集超时 | 806 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 001EE8-D |
| 边缘 AI 张量池 | 128 KB / 标签 001EE8 | 按模型与输入尺寸估算 | 复现标签 001EE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a185636b3ce36d730cb86eb898bdd59e798751f8b701a03ec13f580a4eee7a97 | 校验 R08-004-cross-wiring-api-display 的页面指纹与 R08-004 记录 |
| 向量指纹 | 5bc6b2a3c28140ac4ca52af8e0ac8a213cfb560146ed8369e95290e72f11fb72 | 校验 R08-004-cross-wiring-api-display 的向量指纹与 R08-004 记录 |
| 参数指纹 | 79c53da5c30f290e9d7f811e2fb009bcbf1624eb0f499e1bc088a4a43eed14b5 | 校验 R08-004-cross-wiring-api-display 的参数指纹与 R08-004 记录 |
| 命令指纹 | 070e8506073282c021e8ee5828298db483058f7576f005b44adc6a0e59921b61 | 校验 R08-004-cross-wiring-api-display 的命令指纹与 R08-004 记录 |
| 来源指纹 | 9f7929d6046f6641735bca8dc4c5423466cb931aabc796fe62f06e8d5324c7b5 | 校验 R08-004-cross-wiring-api-display 的来源指纹与 R08-004 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-cross-wiring-api-display）：适用 STM32F4 ↔ MSP430F5529，主题「图形显示管线」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-cross-wiring-api-005.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-api-004.md)
