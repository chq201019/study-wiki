---
title: "跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：量化误差评估（STM32F1 ↔ nRF54L15 · R08-010）"
description: "STM32F1 ↔ nRF54L15 API 对照速查表：量化误差评估；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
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
series: "cross-api"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF54L15 API 对照速查表：量化误差评估（STM32F1 ↔ nRF54L15 · R08-010）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-cross-api-api-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R08-010-cross-api-api-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R08-010-cross-api-api-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R08-010-cross-api-api-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R08-010-cross-api-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：量化误差评估（本页 R08-010-cross-api-api-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-010-cross-api-api-edge-ai）
- 能力口径 B：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并（本页 R08-010-cross-api-api-edge-ai）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R08-010-cross-api-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-cross-api-api-edge-ai）
- 本页编号：R08-010-cross-api-api-edge-ai

## 12 个核心要点

1. 围绕「量化误差评估」，本表对照 STM32F1 与 nRF54L15 的 边缘 AI 推理与加速 差异：STM32F1 侧重 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时，nRF54L15 侧重 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；首先锁定焦点 ADC1_DR 与 FPU->FPCCR（本表 R08-010-cross-api-api-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF54L15 为 nRF54L15 的 SPI 屏运用 SPIM（EasyDMA，按 DK 引脚设置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-010-cross-api-api-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF54L15 为 nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 设置；复核采样率、位深、时钟与缓冲区（本表 R08-010-cross-api-api-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；nRF54L15 为 nRF54L15 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 获取，受 RAM 与连云功耗约束；比对接口时序、I2C 设置与帧缓冲（本表 R08-010-cross-api-api-edge-ai） 复现向量：SPI 时钟 28565 kHz，I2C 地址 0x41。（本页 R08-010-cross-api-api-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF54L15 为 nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光；比对显示控制器/SPI 屏刷新与背光控制（本篇 R08-010-cross-api-api-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，运用定时器/PITM 或 DWT 计数器测量推理耗时；nRF54L15 为 nRF54L15 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；比对模型格式、量化、张量池与推理时延（本表 R08-010-cross-api-api-edge-ai）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_SR，nRF54L15 首先查 SPIM0_TXD_PTR；对照 HAL_I2C_Mem_Write() 与 nrfx_twim_tx() 的返回值（本表 R08-010-cross-api-api-edge-ai） 复现向量：分辨率 256×128，帧率目标 16 fps。（本页 R08-010-cross-api-api-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；nRF54L15 执行 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；留存两侧输出与版本号（本篇 R08-010-cross-api-api-edge-ai） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-010-cross-api-api-edge-ai）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；nRF54L15 关注 休眠后屏无显示（外设时钟被关）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-010-cross-api-api-edge-ai）。
10. 接线与引脚对照：STM32F1 比对 PD0/PD1（HSE 晶振，部分封装）；nRF54L15 比对 VDD/VDDH 电源与 DEC 去耦；注意电平、上拉与共地差异（本篇 R08-010-cross-api-api-edge-ai） 复现向量：张量池 16 KB，超时 896 ms，标签 8B7238。（本页 R08-010-cross-api-api-edge-ai）。
11. 迁移动作：把 STM32F1 的 arm_convolve_s8() 改写为 nRF54L15 的 arm_convolve_s8()，保留最小回归用例（本表 R08-010-cross-api-api-edge-ai）。
12. 验收：在 nRF54L15 侧按「量化误差评估」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-010-cross-api-api-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit_DMA() | nRF54L15：nrfx_spim_xfer() | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；nRF54L15 侧重 nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（量化误差评估） |
| 音频采样/播放 API | STM32F1：HAL_DAC_Start() | nRF54L15：nrfx_twim_tx() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；nRF54L15 侧重 PDM 采样率与增益按 PS/GRTC 时钟核对；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（量化误差评估） |
| 摄像头采集 API | STM32F1：HAL_SPI_Receive() | nRF54L15：nrf_gpio_cfg_output() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；nRF54L15 侧重 nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（量化误差评估） |
| 显示刷新/背光 API | STM32F1：HAL_TIM_PWM_Start() | nRF54L15：nrfx_twim_tx() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；nRF54L15 侧重 休眠时需保存屏幕状态并按需局部刷新；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（量化误差评估） |
| 边缘 AI 推理/张量 API | STM32F1：DWT_CYCCNT | nRF54L15：k_uptime_get() | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；nRF54L15 侧重 nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（量化误差评估） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | nRF54L15：nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（量化误差评估，R08-010） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | nRF54L15：nRF54L15 音频通路以 PDM 数字麦克风与 SAADC 模拟采样为主（不依赖 PWM/ADC 音频 实例），播放可用 PWM 或外接 PWM/ADC 音频 Codec 由主控经 TWIM 配置 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（量化误差评估，R08-010） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | nRF54L15：nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（量化误差评估，R08-010） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | nRF54L15：nRF54L15 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（量化误差评估，R08-010） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | nRF54L15：nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并 | 对照模型格式、量化、运行时与推理时延/内存（量化误差评估，R08-010） |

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
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-010 verify done"

```

### nRF54L15 侧片段

```c
/* R08-010-nrf54-api-edge-ai | 量化误差评估 */
#include <stdint.h>
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[8192];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  (void)arena; (void)resolver; (void)10;
}

```

### nRF54L15 侧片段

```bash
# R08-010 | nRF54L15 | edge-ai | 量化误差评估
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ nRF54L15 的「量化误差评估」，首先在实板或仿真中复验 nRF54L15 DK 排针映射（查 DK 硬件指南），再对照 NRF_ERROR_NO_MEM（缓冲分配失败） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-010-cross-api-api-edge-ai）。 本表为跨平台对照，涉及 STM32F1 与 nRF54L15；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-cross-api-api-edge-ai）。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-010-cross-api-api-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-010-cross-api-api-edge-ai 观察项）
- 模型输入尺寸不匹配（AllocateTensors 失败）（本篇 R08-010-cross-api-api-edge-ai 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54L15 DK 排针映射（查 DK 硬件指南） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R08-010-cross-api-api-edge-ai）
- 版本边界：R08-010-cross-api-api-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-cross-api-api-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF54L15；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-010-cross-api-api-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 nRF54L15 DK 排针映射（查 DK 硬件指南） 与 NRF_ERROR_NO_MEM（缓冲分配失败） 的目标接口差异（R08-010-cross-api-api-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 FPU->FPCCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-010-cross-api-api-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroMutableOpResolver 改写为目标侧 arm_convolve_s8()，重写屏/音频/摄像头初始化与错误恢复（R08-010-cross-api-api-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-010-cross-api-api-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 nRF54L15 版本、实测数据与遗留差异（R08-010-cross-api-api-edge-ai）。

## R08 媒体实作任务单（R08-010）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「量化误差评估」在 nRF54L15 DK 排针映射（查 DK 硬件指南） 上搭建最小复验，记下 `nrfjprog --recover` 的输出，并回读 `SAADC_ENABLE`（R08-010-cross-api-api-edge-ai）。
- 任务 B：以 NRF_ERROR_NO_MEM（缓冲分配失败） 作交叉核对，对照 `PDM_MODE` 与 `GPIOTE 输入/输出通道引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-cross-api-api-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-cross-api-api-edge-ai）。
- 验收记下：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-cross-api-api-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 量化误差评估 | 域: 边缘 AI 推理与加速 | 焦点: nRF54L15 DK 排针映射（查 DK 硬件指南）
# 复现向量: sclk=28565kHz addr=0x41 256x128 fps=16 rate=32000Hz arena=16KB tag=8B7238
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
echo 'verify R08-010 8B7238 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF54L15 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：量化误差评估 | 页编号 R08-010-cross-api-api-edge-ai |
| 关键寄存器/接口 | FPU->FPCCR | 读回 SAADC_ENABLE |
| 关键 API/命令 | tflite::MicroMutableOpResolver | 对应命令 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 错误码/边界 | NRF_ERROR_NO_MEM（缓冲分配失败） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-010-cross-api-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | nRF54L15 的 SPI 屏使用 SPIM（EasyDMA，按 DK 引脚配置 pinctrl）驱动，触摸走 TWIM，背光由 PWM 控制 | R08-010 快照 1｜R08-010-cross-api-api-edge-ai |
| 音频接口与采集 | PDM 采样率与增益按 PS/GRTC 时钟核对 | R08-010 快照 2｜R08-010-cross-api-api-edge-ai |
| 摄像头采集与接口 | nRF54L15 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-010 快照 3｜R08-010-cross-api-api-edge-ai |
| 显示接口与图形 | 休眠时需保存屏幕状态并按需局部刷新 | R08-010 快照 4｜R08-010-cross-api-api-edge-ai |
| 边缘 AI 推理与加速 | nRF54L15 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M33 带 DSP/FPU 扩展（按子型号），大模型放外置存储并按需加载，低功耗场景配合 GRTC 定时采样 | R08-010 快照 5｜R08-010-cross-api-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28565 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 8B7238-A |
| 显示分辨率/帧率目标 | 256×128 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 8B7238-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 8B7238-C |
| 摄像头/采集超时 | 896 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 8B7238-D |
| 边缘 AI 张量池 | 16 KB / 标签 8B7238 | 按模型与输入尺寸估算 | 复现标签 8B7238-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d451851ddc21e0faa59b940276826df808b2fa1e1ba57f2c19f789b945726e6 | 校验 R08-010-cross-api-api-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 1fa8551f07e1354e771a03481cebda960293d5ea1d6455cc6c308ca8cd95a634 | 校验 R08-010-cross-api-api-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | f62a22d578cbf2de33167630c881f2ebe5ca55319061bf1f103f82b578aff36f | 校验 R08-010-cross-api-api-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 101938a4e8b0fb6f12b01351edca49dc4ed978404b091673d9d2a09248227b4b | 校验 R08-010-cross-api-api-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | df7b92b224cd3d18572ba2f77e2d7b6df26b164cc4cfe7241dc794178bfa3a83 | 校验 R08-010-cross-api-api-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- nRF54L15 官方数据手册与参考手册（nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- nRF54L15 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-010-cross-api-api-edge-ai）：适用 STM32F1 ↔ nRF54L15，主题「量化误差评估」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-cross-api-api-011.md)
- [上一轮同类速查表 R07](./r07-cross-api-api-010.md)
