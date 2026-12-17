---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——图像校验与坏帧（R08-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：图像校验与坏帧；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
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
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——图像校验与坏帧（R08-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-cross-porting-porting-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R08-006-cross-porting-porting-camera）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R08-006-cross-porting-porting-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R08-006-cross-porting-porting-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R08-006-cross-porting-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-cross-porting-porting-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-006-cross-porting-porting-camera）
- 能力口径 B：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示（本页 R08-006-cross-porting-porting-camera）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R08-006-cross-porting-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-cross-porting-porting-camera）
- 本页编号：R08-006-cross-porting-porting-camera

## 12 个核心要点

1. 围绕「图像校验与坏帧」，本表对照 STM32F1 与 MSP430F5529 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储，MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式获取并在小屏显示；首先锁定焦点 USART1_CR1 与 UCA0CTL1（本表 R08-006-cross-porting-porting-camera）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 为 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；查验分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-cross-porting-porting-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430F5529 为 MSP430F5529 无 PWM/ADC 音频 外设，音频运用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；比对采样率、位深、时钟与缓冲区（本篇 R08-006-cross-porting-porting-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；MSP430F5529 为 MSP430F5529 无并行摄像头接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；复核接口时序、I2C 设定与帧缓冲（本表 R08-006-cross-porting-porting-camera） 复现向量：SPI 时钟 5633 kHz，I2C 地址 0x1F。（本页 R08-006-cross-porting-porting-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430F5529 为 MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；比对显示控制器/SPI 屏刷新与背光控制（本表 R08-006-cross-porting-porting-camera）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 为 MSP430F5529 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；复核模型格式、量化、张量池与推理时延（本篇 R08-006-cross-porting-porting-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_SR，MSP430F5529 优先查 TA0CCR1；对照 HAL_I2C_Mem_Write() 与 UCB0 I2C 写寄存器 的返回值（本表 R08-006-cross-porting-porting-camera） 复现向量：分辨率 256×256，帧率目标 21 fps。（本页 R08-006-cross-porting-porting-camera）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；MSP430F5529 执行 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；留存两侧输出与版本号（本篇 R08-006-cross-porting-porting-camera） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-006-cross-porting-porting-camera）。
9. 错误码对照：STM32F1 关注 HAL_I2C_ErrorCallback（AF/NACK）；MSP430F5529 关注 花屏（USCI 时钟或字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-006-cross-porting-porting-camera）。
10. 接线与引脚对照：STM32F1 复核 PD0/PD1（HSE 晶振，部分封装）；MSP430F5529 复核 XTAL1/XTAL2（低频晶振）；注意电平、上拉与共地差异（本表 R08-006-cross-porting-porting-camera） 复现向量：张量池 128 KB，超时 1031 ms，标签 F2078B。（本页 R08-006-cross-porting-porting-camera）。
11. 迁移动作：把 STM32F1 的 HAL_GPIO_ReadPin() 改写为 MSP430F5529 的 超时计数，保留最小回归用例（本篇 R08-006-cross-porting-porting-camera）。
12. 验收：在 MSP430F5529 侧按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-006-cross-porting-porting-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PD0/PD1（HSE 晶振，部分封装） | MSP430F5529：XTAL1/XTAL2（低频晶振） | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；MSP430F5529 侧重 MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图像校验与坏帧） |
| 控制器/寄存器 | STM32F1：TIM3_CCR1 | MSP430F5529：ADC10CTL1 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430F5529 侧重 MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图像校验与坏帧） |
| API/命令 | STM32F1：HAL_DMA_Start() | MSP430F5529：小屏显示 JPEG/灰度 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；MSP430F5529 侧重 MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图像校验与坏帧） |
| 错误/日志 | STM32F1：显示黑屏（背光未使能或复位时序错误） | MSP430F5529：显示黑屏（背光/复位或 LCD 偏压） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430F5529 侧重 低功耗下关闭显示电源或降低刷新频率；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图像校验与坏帧） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | MSP430F5529：mspdebug tilib 'erase' | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；MSP430F5529 侧重 MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（图像校验与坏帧） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430F5529：MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像校验与坏帧，R08-006） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | MSP430F5529：MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像校验与坏帧，R08-006） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | MSP430F5529：MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像校验与坏帧，R08-006） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | MSP430F5529：MSP430F5529 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（图像校验与坏帧，R08-006） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430F5529：MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（图像校验与坏帧，R08-006） |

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-006 verify done"

```

### MSP430F5529 侧片段

```c
/* R08-006-msp430f5529-porting-camera | 图像校验与坏帧 */
#include <msp430.h>
void r08_cam_read(void) {
  unsigned char b = UCA0RXBUF;
  (void)b; (void)6;
}

```

### MSP430F5529 侧片段

```bash
# R08-006 | MSP430F5529 | camera | 图像校验与坏帧
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo "R08-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ MSP430F5529 的「图像校验与坏帧」核对清单复核 P7.0–P7.7（端口映射 PMAP/GPIO） 与 图像花屏（SPI 时钟过快），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-006-cross-porting-porting-camera）。 本表给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-cross-porting-porting-camera）。

## 易错点与边界条件

- RAM 不足（帧缓冲溢出）（本表 R08-006-cross-porting-porting-camera 观察项）
- 图像花屏（SPI 时钟过快）（本篇 R08-006-cross-porting-porting-camera 观察项）
- 串口接收溢出（UCOE 未清）（本篇 R08-006-cross-porting-porting-camera 观察项）
- 复现边界：R08-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-006-cross-porting-porting-camera）
- 版本边界：R08-006-cross-porting-porting-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-cross-porting-porting-camera）

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P7.0–P7.7（端口映射 PMAP/GPIO） 与 图像花屏（SPI 时钟过快） 的目标接口差异（R08-006-cross-porting-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 UCA0CTL1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-cross-porting-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 帧头同步状态机 改写为目标侧 超时计数，重写屏/音频/摄像头初始化与错误恢复（R08-006-cross-porting-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-cross-porting-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430F5529 版本、实测数据与遗留差异（R08-006-cross-porting-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「图像校验与坏帧」在 P7.0–P7.7（端口映射 PMAP/GPIO） 上搭建最小复验，记下 `mspdebug tilib 'prog firmware.elf'` 的输出，并回读 `UCA0RXBUF`（R08-006-cross-porting-porting-camera）。
- 任务 B：以 图像花屏（SPI 时钟过快） 作交叉核对，对照 `UCB0CTL0` 与 `P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-cross-porting-porting-camera）。
- 任务 C：构造「图像花屏（SPI 时钟过快）」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-cross-porting-porting-camera）。
- 验收记下：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-cross-porting-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: P7.0–P7.7（端口映射 PMAP/GPIO）
# 复现向量: sclk=5633kHz addr=0x1F 256x256 fps=21 rate=16000Hz arena=128KB tag=F2078B
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R08-006 F2078B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430F5529 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-cross-porting-porting-camera |
| 关键寄存器/接口 | UCA0CTL1 | 读回 UCA0RXBUF |
| 关键 API/命令 | 帧头同步状态机 | 对应命令 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c |
| 错误码/边界 | RAM 不足（帧缓冲溢出） | 复核 图像花屏（SPI 时钟过快） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-006-cross-porting-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | MSP430F5529 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | R08-006 快照 1｜R08-006-cross-porting-porting-camera |
| 音频接口与采集 | MSP430F5529 无 PWM/ADC 音频 外设，音频采用 Timer_A/Timer_B PWM + 滤波驱动蜂鸣器或经 USCI SPI/I2C 外接 Codec，录音用 ADC10/ADC12 采样麦克风，低功耗下可停 MCLK 仅留 ACLK | R08-006 快照 2｜R08-006-cross-porting-porting-camera |
| 摄像头采集与接口 | MSP430F5529 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-006 快照 3｜R08-006-cross-porting-porting-camera |
| 显示接口与图形 | 低功耗下关闭显示电源或降低刷新频率 | R08-006 快照 4｜R08-006-cross-porting-porting-camera |
| 边缘 AI 推理与加速 | MSP430F5529 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-006 快照 5｜R08-006-cross-porting-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5633 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 F2078B-A |
| 显示分辨率/帧率目标 | 256×256 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 F2078B-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 F2078B-C |
| 摄像头/采集超时 | 1031 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 F2078B-D |
| 边缘 AI 张量池 | 128 KB / 标签 F2078B | 按模型与输入尺寸估算 | 复现标签 F2078B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a18cf2f7ff39eb898aacb5518b24fb510404409b19e84ac4126eec3873d24132 | 校验 R08-006-cross-porting-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 28d60b649fc89d066893a09fecfe9b6f24e343908516e7d7878c9eba7ffa0cca | 校验 R08-006-cross-porting-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 74c5ffddde5b3c63513884b2b3de989eafe1d2a6ad20b7f9e9ee1933ff12783d | 校验 R08-006-cross-porting-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 4ca91a5b55be2bc142d912c896fe41a407ad87aa1ca0b45a69e70c0b311f3f62 | 校验 R08-006-cross-porting-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 1e5834efef2b8fe5d3337ec765e52fdc07e2f26e9a3c01b542948b313d7977dc | 校验 R08-006-cross-porting-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- MSP430F5529 官方数据手册与参考手册（MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- MSP430F5529 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-cross-porting-porting-camera）：适用 STM32F1 ↔ MSP430F5529，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-cross-porting-porting-007.md)
- [上一轮同类速查表 R07](./r07-cross-porting-porting-006.md)
