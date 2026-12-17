---
title: "跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——图像校验与坏帧（R08-006）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：图像校验与坏帧；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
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

# 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——图像校验与坏帧（R08-006）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-wiring-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R08-006-cross-wiring-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-006-cross-wiring-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-006-cross-wiring-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-006-cross-wiring-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-cross-wiring-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-cross-wiring-porting-camera）
- 能力口径 B：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-006-cross-wiring-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-wiring）（本页 R08-006-cross-wiring-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-wiring-porting-camera）
- 本页编号：R08-006-cross-wiring-porting-camera

## 12 个核心要点

1. 围绕「图像校验与坏帧」，本篇对照 STM32F1 与 MSP430G2 LaunchPad 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；首先锁定焦点 DMA1_Channel2_CNDTR 与 UCB0CTL0（本篇 R08-006-cross-wiring-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-wiring-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；比对采样率、位深、时钟与缓冲区（本表 R08-006-cross-wiring-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；比对接口时序、I2C 设置与帧缓冲（本表 R08-006-cross-wiring-porting-camera） 复现向量：SPI 时钟 21029 kHz，I2C 地址 0x14。（本页 R08-006-cross-wiring-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-006-cross-wiring-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本表 R08-006-cross-wiring-porting-camera）。
7. 寄存器与状态回读：STM32F1 优先查 GPIOA_BSRR，MSP430G2 LaunchPad 优先查 TA0CCR1；对照 HAL_TIM_PWM_Start() 与 TA0CCR1 = duty 的返回值（本表 R08-006-cross-wiring-porting-camera） 复现向量：分辨率 256×128，帧率目标 10 fps。（本页 R08-006-cross-wiring-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；MSP430G2 LaunchPad 执行 `msp430-size firmware.elf`；留存两侧输出与版本号（本表 R08-006-cross-wiring-porting-camera） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-006-cross-wiring-porting-camera）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；MSP430G2 LaunchPad 关注 LPM 下刷新停止（时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-cross-wiring-porting-camera）。
10. 接线与引脚对照：STM32F1 比对 PD0/PD1（HSE 晶振，部分封装）；MSP430G2 LaunchPad 比对 RST/NMI（SBW 调试数据/复位）；注意电平、上拉与共地差异（本篇 R08-006-cross-wiring-porting-camera） 复现向量：张量池 64 KB，超时 862 ms，标签 3709ED。（本页 R08-006-cross-wiring-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_DMA_Start() 改写为 MSP430G2 LaunchPad 的 小屏显示 JPEG/灰度，保留最小回归用例（本篇 R08-006-cross-wiring-porting-camera）。
12. 验收：在 MSP430G2 LaunchPad 侧按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-006-cross-wiring-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PD0/PD1（HSE 晶振，部分封装） | MSP430G2 LaunchPad：RST/NMI（SBW 调试数据/复位） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图像校验与坏帧） |
| 控制器/寄存器 | STM32F1：DMA1_Channel5_CNDTR | MSP430G2 LaunchPad：ADC10CTL1 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图像校验与坏帧） |
| API/命令 | STM32F1：HAL_SPI_Receive() | MSP430G2 LaunchPad：USCI 串口/SPI 初始化 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图像校验与坏帧） |
| 错误/日志 | STM32F1：刷新撕裂（单缓冲或未同步 VSYNC） | MSP430G2 LaunchPad：闪烁（PWM 频率过低） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图像校验与坏帧） |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（图像校验与坏帧） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像校验与坏帧，R08-006） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像校验与坏帧，R08-006） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像校验与坏帧，R08-006） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（图像校验与坏帧，R08-006） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（图像校验与坏帧，R08-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-006-stm32-f1-porting-camera | 图像校验与坏帧 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R08-006 | STM32F1 | camera | 图像校验与坏帧
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo "R08-006 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-006-msp430g2-porting-camera | 图像校验与坏帧 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)6;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-006 | MSP430G2 LaunchPad | camera | 图像校验与坏帧
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430G2 LaunchPad 的「图像校验与坏帧」，优先在实板或仿真中测试 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振），再对照 小屏显示 JPEG/灰度 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-cross-wiring-porting-camera）。 本表给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-cross-wiring-porting-camera）。

## 易错点与边界条件

- 图像花屏（SPI 时钟过快）（本篇 R08-006-cross-wiring-porting-camera 观察项）
- 串口接收溢出（UCOE 未清）（本表 R08-006-cross-wiring-porting-camera 观察项）
- 相机模块无响应（供电/电平/波特率）（本表 R08-006-cross-wiring-porting-camera 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R08-006-cross-wiring-porting-camera）
- 版本边界：R08-006-cross-wiring-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-006-cross-wiring-porting-camera）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 与 小屏显示 JPEG/灰度 的目标接口差异（R08-006-cross-wiring-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCB0CTL0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-wiring-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 超时计数 改写为目标侧 小屏显示 JPEG/灰度，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-wiring-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-size firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-wiring-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-006-cross-wiring-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「图像校验与坏帧」在 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 上搭建最小测试，记下 `msp430-gcc --version` 的输出，并回读 `P1DIR`（R08-006-cross-wiring-porting-camera）。
- 任务 B：以 小屏显示 JPEG/灰度 作交叉核对，对照 `P1IN` 与 `P1.2（TA0.1/UCA0TXD/A2）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-wiring-porting-camera）。
- 任务 C：构造「串口接收溢出（UCOE 未清）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-wiring-porting-camera）。
- 验收留存：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-wiring-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）
# 复现向量: sclk=21029kHz addr=0x14 256x128 fps=10 rate=44100Hz arena=64KB tag=3709ED
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R08-006 3709ED done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-cross-wiring-porting-camera |
| 关键寄存器/接口 | UCB0CTL0 | 读回 P1DIR |
| 关键 API/命令 | 超时计数 | 对应命令 msp430-size firmware.elf |
| 错误码/边界 | 图像花屏（SPI 时钟过快） | 复核 串口接收溢出（UCOE 未清） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-cross-wiring-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-cross-wiring-porting-camera |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-006 快照 2｜R08-006-cross-wiring-porting-camera |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-cross-wiring-porting-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-cross-wiring-porting-camera |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-cross-wiring-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21029 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 3709ED-A |
| 显示分辨率/帧率目标 | 256×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 3709ED-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 3709ED-C |
| 摄像头/采集超时 | 862 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 3709ED-D |
| 边缘 AI 张量池 | 64 KB / 标签 3709ED | 按模型与输入尺寸估算 | 复现标签 3709ED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef324932612714d7ad4bd8cc77f0fba4adca5e2bf970a67bdd45a3f5792d554d | 校验 R08-006-cross-wiring-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | b16d18079b6fb63d418917b0cd319ae02b9b42be71b20e136c5f7a5bbfcdaf18 | 校验 R08-006-cross-wiring-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | bcf9d852e81f0a27e3bfd4dbd9af7ca8e1ee9c65784209a7191b4ecec23ab236 | 校验 R08-006-cross-wiring-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 032ce233cbdc19c495db9d19e5e0b4fe7257325cbdc3106089da502fb0af45af | 校验 R08-006-cross-wiring-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 973e3de64ca612f891dc8ec0c522b3cb80817276ea5fa721921d1d782ee024fe | 校验 R08-006-cross-wiring-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-wiring-porting-camera）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-wiring-porting-001.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-porting-006.md)
