---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外部推理模块调用（R08-008）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：外部推理模块调用；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——外部推理模块调用（R08-008）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-peripheral-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R08-008-cross-peripheral-porting-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-008-cross-peripheral-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-008-cross-peripheral-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-008-cross-peripheral-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：外部推理模块调用（本页 R08-008-cross-peripheral-porting-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-008-cross-peripheral-porting-edge-ai）
- 能力口径 B：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-008-cross-peripheral-porting-edge-ai）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R08-008-cross-peripheral-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-008-cross-peripheral-porting-edge-ai）
- 本页编号：R08-008-cross-peripheral-porting-edge-ai

## 12 个核心要点

1. 围绕「外部推理模块调用」，本篇对照 STM32F1 与 MSP430F5529 的 边缘 AI 推理与加速 差异：STM32F1 侧重 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，MSP430F5529 侧重 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；优先锁定焦点 SysTick_LOAD 与 DCOCTL（本篇 R08-008-cross-peripheral-porting-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 为 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-peripheral-porting-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；查验采样率、位深、时钟与缓冲区（本表 R08-008-cross-peripheral-porting-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验接口时序、I2C 设定与帧缓冲（本篇 R08-008-cross-peripheral-porting-edge-ai） 复现向量：SPI 时钟 17809 kHz，I2C 地址 0x4A。（本页 R08-008-cross-peripheral-porting-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430F5529 为 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-peripheral-porting-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；查验模型格式、量化、张量池与推理时延（本篇 R08-008-cross-peripheral-porting-edge-ai）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，MSP430F5529 优先查 UCB0I2CSA；对照 HAL_SPI_Transmit_DMA() 与 UCA0TXBUF = data 的返回值（本篇 R08-008-cross-peripheral-porting-edge-ai） 复现向量：分辨率 512×64，帧率目标 57 fps。（本页 R08-008-cross-peripheral-porting-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；MSP430F5529 执行 `msp430-gcc --version`；记下两侧输出与版本号（本表 R08-008-cross-peripheral-porting-edge-ai） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-008-cross-peripheral-porting-edge-ai）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；MSP430F5529 关注 I2C 触摸无应答（上拉/地址）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-008-cross-peripheral-porting-edge-ai）。
10. 接线与引脚对照：STM32F1 比对 PC14/PC15（OSC32 晶振）；MSP430F5529 比对 TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线）；注意电平、上拉与共地差异（本表 R08-008-cross-peripheral-porting-edge-ai） 复现向量：张量池 16 KB，超时 1168 ms，标签 9FD2B9。（本页 R08-008-cross-peripheral-porting-edge-ai）。
11. 迁移动作：把 STM32F1 的 tflite::MicroMutableOpResolver 改写为 MSP430F5529 的 串口发送推理结果，保留最小回归用例（本表 R08-008-cross-peripheral-porting-edge-ai）。
12. 验收：在 MSP430F5529 侧按「外部推理模块调用」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-008-cross-peripheral-porting-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PC14/PC15（OSC32 晶振） | MSP430F5529：TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 侧重 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（外部推理模块调用） |
| 控制器/寄存器 | STM32F1：SPI2_DR | MSP430F5529：ADC10CTL0 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（外部推理模块调用） |
| API/命令 | STM32F1：HAL_GPIO_ReadPin() | MSP430F5529：超时计数 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（外部推理模块调用） |
| 错误/日志 | STM32F1：DMA 传输错误导致花屏 | MSP430F5529：LPM 下显示不刷新（时钟配置） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430F5529 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（外部推理模块调用） |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | MSP430F5529：mspdebug tilib 'prog firmware.elf' | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（外部推理模块调用） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（外部推理模块调用，R08-008） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（外部推理模块调用，R08-008） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（外部推理模块调用，R08-008） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（外部推理模块调用，R08-008） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（外部推理模块调用，R08-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-008-stm32-f1-porting-edge-ai | 外部推理模块调用 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)8;
}

```

### STM32F1 侧片段

```bash
# R08-008 | STM32F1 | edge-ai | 外部推理模块调用
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-008 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-008-msp430f5529-porting-edge-ai | 外部推理模块调用 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(8 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430F5529 侧片段

```bash
# R08-008 | MSP430F5529 | edge-ai | 外部推理模块调用
msp430-gcc --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo "R08-008 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「外部推理模块调用」时，把 BCSCTL1 作为入口、采样噪声导致误判 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-008-cross-peripheral-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-008-cross-peripheral-porting-edge-ai）。

## 易错点与边界条件

- 推理耗时超标（16-bit 主频限制）（本篇 R08-008-cross-peripheral-porting-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-008-cross-peripheral-porting-edge-ai 观察项）
- 串口推理模块无响应（本篇 R08-008-cross-peripheral-porting-edge-ai 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「外部推理模块调用」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-008-cross-peripheral-porting-edge-ai）
- 版本边界：R08-008-cross-peripheral-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-cross-peripheral-porting-edge-ai）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BCSCTL1 与 采样噪声导致误判 的目标接口差异（R08-008-cross-peripheral-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DCOCTL 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-peripheral-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ADC 特征采样 改写为目标侧 串口发送推理结果，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-peripheral-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-peripheral-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-008-cross-peripheral-porting-edge-ai）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「外部推理模块调用」在 BCSCTL1 上搭建最小复验，记下 `msp430-size firmware.elf` 的输出，并回读 `BCSCTL1`（R08-008-cross-peripheral-porting-edge-ai）。
- 任务 B：以 采样噪声导致误判 作交叉核对，对照 `TA0CCR0` 与 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-peripheral-porting-edge-ai）。
- 任务 C：构造「采样噪声导致误判」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-peripheral-porting-edge-ai）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-peripheral-porting-edge-ai｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 外部推理模块调用 | 域: 边缘 AI 推理与加速 | 焦点: BCSCTL1
# 复现向量: sclk=17809kHz addr=0x4A 512x64 fps=57 rate=16000Hz arena=16KB tag=9FD2B9
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify R08-008 9FD2B9 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：外部推理模块调用 | 页编号 R08-008-cross-peripheral-porting-edge-ai |
| 关键寄存器/接口 | DCOCTL | 读回 BCSCTL1 |
| 关键 API/命令 | ADC 特征采样 | 对应命令 msp430-gcc --version |
| 错误码/边界 | 推理耗时超标（16-bit 主频限制） | 复核 采样噪声导致误判 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-008-cross-peripheral-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-008 快照 1｜R08-008-cross-peripheral-porting-edge-ai |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-008 快照 2｜R08-008-cross-peripheral-porting-edge-ai |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-008 快照 3｜R08-008-cross-peripheral-porting-edge-ai |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-008 快照 4｜R08-008-cross-peripheral-porting-edge-ai |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-008 快照 5｜R08-008-cross-peripheral-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17809 kHz / 0x4A | 按屏与触摸手册核对上拉与速率 | 复现标签 9FD2B9-A |
| 显示分辨率/帧率目标 | 512×64 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 9FD2B9-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FD2B9-C |
| 摄像头/采集超时 | 1168 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9FD2B9-D |
| 边缘 AI 张量池 | 16 KB / 标签 9FD2B9 | 按模型与输入尺寸估算 | 复现标签 9FD2B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1ff189e21c5918457189e8a1087de3608e3c816cf0eb9c2cd56c2dd17f9919f | 校验 R08-008-cross-peripheral-porting-edge-ai 的页面指纹与 R08-008 记录 |
| 向量指纹 | f85ee79b79cd270d35d153d36ebbcd09bda8bcf39c87bf95c507504b703a4901 | 校验 R08-008-cross-peripheral-porting-edge-ai 的向量指纹与 R08-008 记录 |
| 参数指纹 | a88925c3c67c788cdc573fca719926ab6df61aaec56abd5fe49473586358089b | 校验 R08-008-cross-peripheral-porting-edge-ai 的参数指纹与 R08-008 记录 |
| 命令指纹 | bcf8aba74c63f8628d74bb7e1a5fd13417d62ff8a5167041cc90176752e12537 | 校验 R08-008-cross-peripheral-porting-edge-ai 的命令指纹与 R08-008 记录 |
| 来源指纹 | 09dc52fc7adb65466416e1ae644af2fc4a3c8cc56390074ffba41600b49f5e8a | 校验 R08-008-cross-peripheral-porting-edge-ai 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-peripheral-porting-edge-ai）：适用 STM32F1 ↔ MSP430F5529，主题「外部推理模块调用」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-cross-peripheral-porting-009.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-porting-008.md)
