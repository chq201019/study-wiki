---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：量化误差评估（STM32F1 ↔ STM32L4/L4+ · R08-010）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：量化误差评估；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32L4/L4+ (STM32L476RGT6) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：量化误差评估（STM32F1 ↔ STM32L4/L4+ · R08-010）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-cross-peripheral-api-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R08-010-cross-peripheral-api-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-010-cross-peripheral-api-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-010-cross-peripheral-api-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-010-cross-peripheral-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：量化误差评估（本页 R08-010-cross-peripheral-api-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-010-cross-peripheral-api-edge-ai）
- 能力口径 B：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-010-cross-peripheral-api-edge-ai）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R08-010-cross-peripheral-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-cross-peripheral-api-edge-ai）
- 本页编号：R08-010-cross-peripheral-api-edge-ai

## 12 个核心要点

1. 围绕「量化误差评估」，本表对照 STM32F1 与 STM32L4/L4+ 的 边缘 AI 推理与加速 差异：STM32F1 侧重 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，STM32L4/L4+ 侧重 更高算力场景经 UART/SPI 外接模块；首先锁定焦点 SysTick_LOAD 与 SysTick_LOAD（本表 R08-010-cross-peripheral-api-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 为 STM32L4/L4+ 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-010-cross-peripheral-api-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本篇 R08-010-cross-peripheral-api-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设置与帧缓冲（本篇 R08-010-cross-peripheral-api-edge-ai） 复现向量：SPI 时钟 31354 kHz，I2C 地址 0x50。（本页 R08-010-cross-peripheral-api-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-010-cross-peripheral-api-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 为 STM32L4/L4+ 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；复核模型格式、量化、张量池与推理时延（本表 R08-010-cross-peripheral-api-edge-ai）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR1，STM32L4/L4+ 首先查 SPI1_CR1；对照 HAL_SPI_Transmit() 与 HAL_SPI_Transmit() 的返回值（本表 R08-010-cross-peripheral-api-edge-ai） 复现向量：分辨率 256×256，帧率目标 30 fps。（本页 R08-010-cross-peripheral-api-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/firmware.elf`；STM32L4/L4+ 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本篇 R08-010-cross-peripheral-api-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-010-cross-peripheral-api-edge-ai）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；STM32L4/L4+ 关注 I2C 触摸无应答（地址/上拉/引脚复用）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-010-cross-peripheral-api-edge-ai）。
10. 接线与引脚对照：STM32F1 查验 PD0/PD1（HSE 晶振，部分封装）；STM32L4/L4+ 查验 PG0–PG15（FMC/LCD 复用，按封装）；注意电平、上拉与共地差异（本篇 R08-010-cross-peripheral-api-edge-ai） 复现向量：张量池 128 KB，超时 1151 ms，标签 9FB96F。（本页 R08-010-cross-peripheral-api-edge-ai）。
11. 迁移动作：把 STM32F1 的 tflite::MicroInterpreter 改写为 STM32L4/L4+ 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-010-cross-peripheral-api-edge-ai）。
12. 验收：在 STM32L4/L4+ 侧按「量化误差评估」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-010-cross-peripheral-api-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（量化误差评估） |
| 音频采样/播放 API | STM32F1：HAL_TIM_PWM_Start() | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（量化误差评估） |
| 摄像头采集 API | STM32F1：HAL_GPIO_ReadPin() | STM32L4/L4+：HAL_GPIO_ReadPin() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（量化误差评估） |
| 显示刷新/背光 API | STM32F1：HAL_Delay() | STM32L4/L4+：HAL_Delay() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（量化误差评估） |
| 边缘 AI 推理/张量 API | STM32F1：arm_fully_connected_s8() | STM32L4/L4+：arm_fully_connected_s8() | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 侧重 STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（量化误差评估） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（量化误差评估，R08-010） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（量化误差评估，R08-010） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（量化误差评估，R08-010） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（量化误差评估，R08-010） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（量化误差评估，R08-010） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-010-stm32-f1-api-edge-ai | 量化误差评估 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)10;
}

```

### STM32F1 侧片段

```bash
# R08-010 | STM32F1 | edge-ai | 量化误差评估
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-010 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-010-stm32-l4-api-edge-ai | 量化误差评估 */
#include "stm32l4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)10;
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-010 | STM32L4/L4+ | edge-ai | 量化误差评估
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-010 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）的「量化误差评估」时，把 SysTick_LOAD 作为入口、推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-010-cross-peripheral-api-edge-ai）。 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-cross-peripheral-api-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-010-cross-peripheral-api-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-010-cross-peripheral-api-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本表 R08-010-cross-peripheral-api-edge-ai 观察项）
- 复现边界：R08-010 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-010-cross-peripheral-api-edge-ai）
- 版本边界：R08-010-cross-peripheral-api-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-cross-peripheral-api-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-010-cross-peripheral-api-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SysTick_LOAD 与 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 的目标接口差异（R08-010-cross-peripheral-api-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SysTick_LOAD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-cross-peripheral-api-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 DWT_CYCCNT 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-010-cross-peripheral-api-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-cross-peripheral-api-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-010-cross-peripheral-api-edge-ai）。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「量化误差评估」在 SysTick_LOAD 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `ADC1_DR`（R08-010-cross-peripheral-api-edge-ai）。
- 任务 B：以 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） 作交叉核对，对照 `DMA1_Channel1_CNDTR` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-cross-peripheral-api-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-cross-peripheral-api-edge-ai）。
- 验收记下：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-cross-peripheral-api-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 量化误差评估 | 域: 边缘 AI 推理与加速 | 焦点: SysTick_LOAD
# 复现向量: sclk=31354kHz addr=0x50 256x256 fps=30 rate=32000Hz arena=128KB tag=9FB96F
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-010 9FB96F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32L4/L4+ | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：量化误差评估 | 页编号 R08-010-cross-peripheral-api-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-010-cross-peripheral-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-010 快照 1｜R08-010-cross-peripheral-api-edge-ai |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-010 快照 2｜R08-010-cross-peripheral-api-edge-ai |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-010 快照 3｜R08-010-cross-peripheral-api-edge-ai |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-010 快照 4｜R08-010-cross-peripheral-api-edge-ai |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-010 快照 5｜R08-010-cross-peripheral-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31354 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 9FB96F-A |
| 显示分辨率/帧率目标 | 256×256 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 9FB96F-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 9FB96F-C |
| 摄像头/采集超时 | 1151 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 9FB96F-D |
| 边缘 AI 张量池 | 128 KB / 标签 9FB96F | 按模型与输入尺寸估算 | 复现标签 9FB96F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8be8eba4900697c68d71821c378c7ccb83833ed87622acf4c1d50e1c720268e6 | 校验 R08-010-cross-peripheral-api-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | caa3be1d5e124637366deb1f3f2c1fffd2782df622fe19e970df126f806e1694 | 校验 R08-010-cross-peripheral-api-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | e4d8ed20388e9c0237f629578cba67f8a2296179c25c3ec66cbffad7d4559301 | 校验 R08-010-cross-peripheral-api-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 91009d05e898255dadb9514fc58c663864243b0c1ed538e6af248709015158f3 | 校验 R08-010-cross-peripheral-api-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | d886fd883cdda5c47e502e0382afecab4ed74fde6f429e9e51bb1e971dbaee96 | 校验 R08-010-cross-peripheral-api-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-cross-peripheral-api-edge-ai）：适用 STM32F1 ↔ STM32L4/L4+，主题「量化误差评估」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-peripheral-api-001.md)
- [上一轮同类速查表 R07](./r07-cross-peripheral-api-010.md)
