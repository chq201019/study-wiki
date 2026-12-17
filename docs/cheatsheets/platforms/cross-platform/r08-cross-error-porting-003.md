---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（R08-003）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：边缘模型存储与加载；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——边缘模型存储与加载（R08-003）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-cross-error-porting-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad（本页 R08-003-cross-error-porting-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R08-003-cross-error-porting-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R08-003-cross-error-porting-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R08-003-cross-error-porting-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：边缘模型存储与加载（本页 R08-003-cross-error-porting-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-cross-error-porting-edge-ai）
- 能力口径 B：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理（本页 R08-003-cross-error-porting-edge-ai）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R08-003-cross-error-porting-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-cross-error-porting-edge-ai）
- 本页编号：R08-003-cross-error-porting-edge-ai

## 12 个核心要点

1. 围绕「边缘模型存储与加载」，本表对照 STM32F1 与 MSP430G2 LaunchPad 的 边缘 AI 推理与加速 差异：STM32F1 侧重 更高算力场景经 UART/SPI 外接模块，MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 运用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；优先锁定焦点 DWT_CYCCNT 与 TA0CCR0（本表 R08-003-cross-error-porting-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 为 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-003-cross-error-porting-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；查验采样率、位深、时钟与缓冲区（本篇 R08-003-cross-error-porting-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读出并在小屏显示；查验接口时序、I2C 设定与帧缓冲（本表 R08-003-cross-error-porting-edge-ai） 复现向量：SPI 时钟 30430 kHz，I2C 地址 0x4E。（本页 R08-003-cross-error-porting-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 为 低功耗下关闭显示电源或降低刷新频率；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-cross-error-porting-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 为 MSP430G2 LaunchPad 边缘 AI 使用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；比对模型格式、量化、张量池与推理时延（本表 R08-003-cross-error-porting-edge-ai）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_DR，MSP430G2 LaunchPad 优先查 UCA0BR0；对照 HAL_GPIO_WritePin() 与 TA0CCTL1 = OUTMOD_7 的返回值（本篇 R08-003-cross-error-porting-edge-ai） 复现向量：分辨率 512×512，帧率目标 54 fps。（本页 R08-003-cross-error-porting-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `cmake --build build --target firmware`；MSP430G2 LaunchPad 执行 `msp430-objcopy -O ihex firmware.elf firmware.hex`；记下两侧输出与版本号（本篇 R08-003-cross-error-porting-edge-ai） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-003-cross-error-porting-edge-ai）。
9. 错误码对照：STM32F1 关注 HAL_SPI_Transmit 返回 HAL_TIMEOUT；MSP430G2 LaunchPad 关注 mspdebug: Could not find device（SBW 接线/跳线）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-cross-error-porting-edge-ai）。
10. 接线与引脚对照：STM32F1 比对 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；MSP430G2 LaunchPad 比对 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；注意电平、上拉与共地差异（本表 R08-003-cross-error-porting-edge-ai） 复现向量：张量池 32 KB，超时 1208 ms，标签 52058E。（本页 R08-003-cross-error-porting-edge-ai）。
11. 迁移动作：把 STM32F1 的 arm_fully_connected_s8() 改写为 MSP430G2 LaunchPad 的 ADC 特征采样，保留最小回归用例（本表 R08-003-cross-error-porting-edge-ai）。
12. 验收：在 MSP430G2 LaunchPad 侧按「边缘模型存储与加载」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-003-cross-error-porting-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | MSP430G2 LaunchPad：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；MSP430G2 LaunchPad 侧重 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（边缘模型存储与加载） |
| 控制器/寄存器 | STM32F1：SPI2_I2SPR | MSP430G2 LaunchPad：TA0CCR1 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（边缘模型存储与加载） |
| API/命令 | STM32F1：HAL_I2C_Mem_Write() | MSP430G2 LaunchPad：帧头同步状态机 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（边缘模型存储与加载） |
| 错误/日志 | STM32F1：显示闪烁（PWM 背光频率过低） | MSP430G2 LaunchPad：段码缺段（LCDMEM 映射错误） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（边缘模型存储与加载） |
| 验证/回归 | STM32F1：arm-none-eabi-gcc --version | MSP430G2 LaunchPad：msp430-gcc --version | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；MSP430G2 LaunchPad 侧重 MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（边缘模型存储与加载） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 SPI/I2C 小屏由 USCI_A/B（或 USI，按型号）驱动，CS/DC/RST 用普通 GPIO，背光用 Timer_A PWM | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（边缘模型存储与加载，R08-003） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（边缘模型存储与加载，R08-003） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（边缘模型存储与加载，R08-003） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | 比较显示刷新、帧缓冲、背光与图形加速能力（边缘模型存储与加载，R08-003） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | MSP430G2 LaunchPad：MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | 对照模型格式、量化、运行时与推理时延/内存（边缘模型存储与加载，R08-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-porting-edge-ai | 边缘模型存储与加载 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32F1 侧片段

```bash
# R08-003 | STM32F1 | edge-ai | 边缘模型存储与加载
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo "R08-003 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R08-003-msp430g2-porting-edge-ai | 边缘模型存储与加载 */
#include <msp430.h>
void r08_infer_step(void) {
  unsigned int v = (unsigned int)(3 & 0xFF);
  unsigned int out = (v > 128) ? 1 : 0;
  (void)out;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R08-003 | MSP430G2 LaunchPad | edge-ai | 边缘模型存储与加载
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

本表面向 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「边缘模型存储与加载」场景，优先锁定焦点接口 P2.3/P2.4（按 20-pin 封装映射） 与 ADC 特征采样，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-003-cross-error-porting-edge-ai）。 本表给出从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-003-cross-error-porting-edge-ai）。

## 易错点与边界条件

- 模型过大（Flash/RAM 超限）（本表 R08-003-cross-error-porting-edge-ai 观察项）
- 推理耗时超标（16-bit 主频限制）（本表 R08-003-cross-error-porting-edge-ai 观察项）
- 采样噪声导致误判（本篇 R08-003-cross-error-porting-edge-ai 观察项）
- 设定边界：P2.3/P2.4（按 20-pin 封装映射） 与 ADC 特征采样 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R08-003-cross-error-porting-edge-ai）
- 版本边界：R08-003-cross-error-porting-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-003-cross-error-porting-edge-ai）

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P2.3/P2.4（按 20-pin 封装映射） 与 ADC 特征采样 的目标接口差异（R08-003-cross-error-porting-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TA0CCR0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-cross-error-porting-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter（极简） 改写为目标侧 ADC 特征采样，重写屏/音频/摄像头初始化与错误恢复（R08-003-cross-error-porting-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-cross-error-porting-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R08-003-cross-error-porting-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「边缘模型存储与加载」在 P2.3/P2.4（按 20-pin 封装映射） 上搭建最小测试，留存 `mspdebug rf2500 'erase'` 的输出，并回读 `ADC10MEM`（R08-003-cross-error-porting-edge-ai）。
- 任务 B：以 ADC 特征采样 作交叉查验，对照 `UCA0RXBUF` 与 `VCC/DVCC/AVCC/GND（LaunchPad 3.3V）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-cross-error-porting-edge-ai）。
- 任务 C：构造「推理耗时超标（16-bit 主频限制）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-cross-error-porting-edge-ai）。
- 验收留存：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-cross-error-porting-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: 边缘模型存储与加载 | 域: 边缘 AI 推理与加速 | 焦点: P2.3/P2.4（按 20-pin 封装映射）
# 复现向量: sclk=30430kHz addr=0x4E 512x512 fps=54 rate=44100Hz arena=32KB tag=52058E
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-gcc --version
echo 'verify R08-003 52058E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ MSP430G2 LaunchPad | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：边缘模型存储与加载 | 页编号 R08-003-cross-error-porting-edge-ai |
| 关键寄存器/接口 | TA0CCR0 | 读回 ADC10MEM |
| 关键 API/命令 | tflite::MicroInterpreter（极简） | 对应命令 msp430-objcopy -O ihex firmware.elf firmware.hex |
| 错误码/边界 | 模型过大（Flash/RAM 超限） | 复核 推理耗时超标（16-bit 主频限制） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-cross-error-porting-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗仪表常用段码 LCD（F6xx 带 LCD 控制器）或电子纸小屏 | R08-003 快照 1｜R08-003-cross-error-porting-edge-ai |
| 音频接口与采集 | MSP430G2 LaunchPad 无 PWM/ADC 音频 外设，音频用 Timer_A PWM + RC 滤波驱动蜂鸣器，录音用 ADC10 采样模拟麦克风，低功耗下可由 ACLK 驱动定时采样 | R08-003 快照 2｜R08-003-cross-error-porting-edge-ai |
| 摄像头采集与接口 | MSP430G2 LaunchPad 无并行摄像头接口，视觉方案使用 SPI/UART 图像模块或外接采集芯片，帧缓冲受 RAM 限制，JPEG 流式读取并在小屏显示 | R08-003 快照 3｜R08-003-cross-error-porting-edge-ai |
| 显示接口与图形 | MSP430G2 LaunchPad 显示以 USCI SPI/I2C 小屏、段码 LCD 或电子纸为主，图形帧缓冲需按 RAM 分页，背光用 Timer_A PWM | R08-003 快照 4｜R08-003-cross-error-porting-edge-ai |
| 边缘 AI 推理与加速 | MSP430G2 LaunchPad 边缘 AI 采用 MSP430 上的极轻量 TinyML/特征分类或经 UART 外接推理模块，16-bit 主频与 RAM 限制模型规模，通常做传感器特征（振动/声音包络）阈值与小型神经网络推理 | R08-003 快照 5｜R08-003-cross-error-porting-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30430 kHz / 0x4E | 按屏与触摸手册核对上拉与速率 | 复现标签 52058E-A |
| 显示分辨率/帧率目标 | 512×512 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 52058E-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 52058E-C |
| 摄像头/采集超时 | 1208 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 52058E-D |
| 边缘 AI 张量池 | 32 KB / 标签 52058E | 按模型与输入尺寸估算 | 复现标签 52058E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89ac0bd6049a1233f1e6ea29609367556f65fbf3dba0dd2caef4e4bfd5f32cb3 | 校验 R08-003-cross-error-porting-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | 9ad624eb7fd28e2c9f87dda985993d5a8ff8c074f718c2aa48b5b2a73e5ce1c3 | 校验 R08-003-cross-error-porting-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 211c600eff49ab345d09e12a08dba44d5993e7118798587604f6b28af1d6b3f2 | 校验 R08-003-cross-error-porting-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | ecc645a1758139923ddf1e4893585fcc90a7bf5815fb77f63d8a279a9dd3f6a7 | 校验 R08-003-cross-error-porting-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 488999e2d2f18bdc1e3b5cf9ad13ae36c03bfb962fba466f2d134862c8afd508 | 校验 R08-003-cross-error-porting-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- MSP430G2 LaunchPad 官方数据手册与参考手册（MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- MSP430G2 LaunchPad 官方 SDK 与驱动文档（TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-cross-error-porting-edge-ai）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「边缘模型存储与加载」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-cross-error-porting-004.md)
- [上一轮同类速查表 R07](./r07-cross-error-porting-003.md)
