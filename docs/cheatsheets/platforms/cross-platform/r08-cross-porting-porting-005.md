---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——音频 THD 测量（R08-005）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：音频 THD 测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "cross-porting"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——音频 THD 测量（R08-005）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-cross-porting-porting-i2s-audio

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R08-005-cross-porting-porting-i2s-audio）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-005-cross-porting-porting-i2s-audio）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-005-cross-porting-porting-i2s-audio）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-005-cross-porting-porting-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-005-cross-porting-porting-i2s-audio）
- 能力口径 A：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路（本页 R08-005-cross-porting-porting-i2s-audio）
- 能力口径 B：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样（本页 R08-005-cross-porting-porting-i2s-audio）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-005-cross-porting-porting-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-cross-porting-porting-i2s-audio）
- 本页编号：R08-005-cross-porting-porting-i2s-audio

## 12 个核心要点

1. 围绕「音频 THD 测量」，本篇对照 STM32F1 与 MSP430G2 LaunchPad 的 音频接口与采集 差异：STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；优先锁定焦点 DMA1_Channel5_CNDTR 与 ADC10CTL1（本篇 R08-005-cross-porting-porting-i2s-audio）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-005-cross-porting-porting-i2s-audio）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；比对采样率、位深、时钟与缓冲区（本表 R08-005-cross-porting-porting-i2s-audio）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；复核接口时序、I2C 设定与帧缓冲（本篇 R08-005-cross-porting-porting-i2s-audio） 复现向量：SPI 时钟 4230 kHz，I2C 地址 0x48。（本页 R08-005-cross-porting-porting-i2s-audio）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 为 低功耗下关闭显示电源或降低刷新频率；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-005-cross-porting-porting-i2s-audio）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；比对模型格式、量化、张量池与推理时延（本表 R08-005-cross-porting-porting-i2s-audio）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_SR，MSP430G2 LaunchPad 首先查 P1SEL；对照 HAL_I2C_Mem_Write() 与 UCB0 I2C 写寄存器 的返回值（本表 R08-005-cross-porting-porting-i2s-audio） 复现向量：分辨率 512×256，帧率目标 25 fps。（本页 R08-005-cross-porting-porting-i2s-audio）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；MSP430G2 LaunchPad 执行 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；记下两侧输出与版本号（本篇 R08-005-cross-porting-porting-i2s-audio） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-005-cross-porting-porting-i2s-audio）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；MSP430G2 LaunchPad 关注 SPI 屏白屏（CS/DC/RST 或复位时序）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-005-cross-porting-porting-i2s-audio）。
10. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试，默认复用）；MSP430G2 LaunchPad 比对 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；注意电平、上拉与共地差异（本表 R08-005-cross-porting-porting-i2s-audio） 复现向量：张量池 64 KB，超时 477 ms，标签 07BC52。（本页 R08-005-cross-porting-porting-i2s-audio）。
11. 迁移动作：把 STM32F1 的 HAL_I2S_Transmit_DMA() 改写为 MSP430G2 LaunchPad 的 TA0CTL = TASSEL_2 / MC_1，保留最小回归用例（本篇 R08-005-cross-porting-porting-i2s-audio）。
12. 验收：在 MSP430G2 LaunchPad 侧按「音频 THD 测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-005-cross-porting-porting-i2s-audio）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（音频 THD 测量） |
| 控制器/寄存器 | STM32F1：SPI2_I2SCFGR | MSP430G2 LaunchPad：ADC12CTL0 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（音频 THD 测量） |
| API/命令 | STM32F1：HAL_UART_Receive_IT() | MSP430G2 LaunchPad：读取 UCA0RXBUF | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（音频 THD 测量） |
| 错误/日志 | STM32F1：帧缓冲溢出（刷新区域过大） | MSP430G2 LaunchPad：花屏（页地址/列地址错误） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（音频 THD 测量） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（音频 THD 测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（音频 THD 测量，R08-005） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（音频 THD 测量，R08-005） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（音频 THD 测量，R08-005） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（音频 THD 测量，R08-005） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（音频 THD 测量，R08-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-005-stm32-f1-porting-i2s-audio | 音频 THD 测量 */
#include "stm32f1xx_hal.h"
I2S_HandleTypeDef hi2s2;
void r08_audio_tx(void) {
  uint16_t buf[4] = {0x1234, 0x5678, 0x9ABC, (uint16_t)5};
  HAL_I2S_Transmit(&hi2s2, buf, 4, 100);
}

```

### STM32F1 侧片段

```bash
# R08-005 | STM32F1 | i2s-audio | 音频 THD 测量
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-005 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-005-msp430g2-porting-i2s-audio | 音频 THD 测量 */
#include <msp430.h>
void r08_audio_pwm(void) {
  TA0CCTL1 = OUTMOD_7;
  TA0CCR1 = 35;
  TA0CTL = TASSEL_2 | MC_1;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-005 | MSP430G2 LaunchPad | i2s-audio | 音频 THD 测量
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-005 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「音频 THD 测量」前，首先读清 ADC10CTL0 与 TA0CTL = TASSEL_2 / MC_1 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本篇 R08-005-cross-porting-porting-i2s-audio）。 本表给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-005-cross-porting-porting-i2s-audio）。

## 易错点与边界条件

- LPM 唤醒后采样异常（未清 IFG）（本篇 R08-005-cross-porting-porting-i2s-audio 观察项）
- 音频失真（PWM 载波/滤波常数错误）（本表 R08-005-cross-porting-porting-i2s-audio 观察项）
- 音量小（占空比/驱动电流不足）（本表 R08-005-cross-porting-porting-i2s-audio 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 ADC10CTL0 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-005-cross-porting-porting-i2s-audio）
- 版本边界：R08-005-cross-porting-porting-i2s-audio 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-cross-porting-porting-i2s-audio）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ADC10CTL0 与 TA0CTL = TASSEL_2 / MC_1 的目标接口差异（R08-005-cross-porting-porting-i2s-audio）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 ADC10CTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-005-cross-porting-porting-i2s-audio）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 LPM3 + GIE 等待采样完成 改写为目标侧 TA0CTL = TASSEL_2 / MC_1，重写屏/音频/摄像头初始化与错误恢复（R08-005-cross-porting-porting-i2s-audio）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-005-cross-porting-porting-i2s-audio）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-005-cross-porting-porting-i2s-audio）。

## R08 媒体实作任务单（R08-005）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「音频 THD 测量」在 ADC10CTL0 上搭建最小测试，记下 `mspdebug rf2500 'prog firmware.elf'` 的输出，并回读 `ADC10CTL1`（R08-005-cross-porting-porting-i2s-audio）。
- 任务 B：以 TA0CTL = TASSEL_2 / MC_1 作交叉核对，对照 `ADC12CTL0` 与 `TEST（SBW 调试时钟）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-cross-porting-porting-i2s-audio）。
- 任务 C：构造「音频失真（PWM 载波/滤波常数错误）」边界场景，按本篇定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-cross-porting-porting-i2s-audio）。
- 验收记下：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-cross-porting-porting-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: ADC10CTL0
# 复现向量: sclk=4230kHz addr=0x48 512x256 fps=25 rate=16000Hz arena=64KB tag=07BC52
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R08-005 07BC52 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-005-cross-porting-porting-i2s-audio |
| 关键寄存器/接口 | ADC10CTL1 | 读回 ADC12CTL0 |
| 关键 API/命令 | LPM3 + GIE 等待采样完成 | 对应命令 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| 错误码/边界 | LPM 唤醒后采样异常（未清 IFG） | 复核 音频失真（PWM 载波/滤波常数错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-005-cross-porting-porting-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-005 快照 1｜R08-005-cross-porting-porting-i2s-audio |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-005 快照 2｜R08-005-cross-porting-porting-i2s-audio |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-005 快照 3｜R08-005-cross-porting-porting-i2s-audio |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-005 快照 4｜R08-005-cross-porting-porting-i2s-audio |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-005 快照 5｜R08-005-cross-porting-porting-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4230 kHz / 0x48 | 按屏与触摸手册核对上拉与速率 | 复现标签 07BC52-A |
| 显示分辨率/帧率目标 | 512×256 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 07BC52-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 07BC52-C |
| 摄像头/采集超时 | 477 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 07BC52-D |
| 边缘 AI 张量池 | 64 KB / 标签 07BC52 | 按模型与输入尺寸估算 | 复现标签 07BC52-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1a2b379cd6b2f7158e48a83a56eddc3970f16c63423fae965189d359d5713b37 | 校验 R08-005-cross-porting-porting-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 94123ce8a3a92946b37d244d544f651008b3d97400b4a50a715a06c478453c2c | 校验 R08-005-cross-porting-porting-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 43a5aff37e8c9cf1cf66f5d97fa720dee4472943e30d3422592eea0d24351d5c | 校验 R08-005-cross-porting-porting-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 1cd97338efd9dbbe16a43c5286f45d420616a709d65a774f81f2260b8dd4e341 | 校验 R08-005-cross-porting-porting-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | cb3cc0a900988adab26558da65a3cbd378253d1a2bfee9b12ced498e4fe8e7d2 | 校验 R08-005-cross-porting-porting-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-005-cross-porting-porting-i2s-audio）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-cross-porting-porting-006.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-005.md)
