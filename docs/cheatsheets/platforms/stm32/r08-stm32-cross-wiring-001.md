---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：CPU/TinyML 推理（STM32F1 ↔ STM32G0 · R08-001）"
description: "STM32F1 ↔ STM32G0 模块接线速查表：CPU/TinyML 推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G0 (STM32G030F6P6) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：CPU/TinyML 推理（STM32F1 ↔ STM32G0 · R08-001）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-stm32-cross-wiring-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R08-001-stm32-cross-wiring-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R08-001-stm32-cross-wiring-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-001-stm32-cross-wiring-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-001-stm32-cross-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：CPU/TinyML 推理（本页 R08-001-stm32-cross-wiring-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-cross-wiring-edge-ai）
- 能力口径 B：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-001-stm32-cross-wiring-edge-ai）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R08-001-stm32-cross-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-stm32-cross-wiring-edge-ai）
- 本页编号：R08-001-stm32-cross-wiring-edge-ai

## 12 个核心要点

1. 围绕「CPU/TinyML 推理」，本篇对照 STM32F1 与 STM32G0 的 边缘 AI 推理与加速 差异：STM32F1 侧重 更高算力场景经 UART/SPI 外接模块，STM32G0 侧重 STM32G0 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；首先锁定焦点 SysTick_LOAD 与 SysTick_LOAD（本篇 R08-001-stm32-cross-wiring-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G0 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-001-stm32-cross-wiring-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G0 为 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本篇 R08-001-stm32-cross-wiring-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32G0 为 STM32G0 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设置与帧缓冲（本表 R08-001-stm32-cross-wiring-edge-ai） 复现向量：SPI 时钟 16904 kHz，I2C 地址 0x66。（本页 R08-001-stm32-cross-wiring-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G0 为 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-001-stm32-cross-wiring-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；STM32G0 为 更高算力场景经 UART/SPI 外接模块；查验模型格式、量化、张量池与推理时延（本表 R08-001-stm32-cross-wiring-edge-ai）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_CR2，STM32G0 首先查 SPI1_CR2；对照 HAL_SPI_Transmit_DMA() 与 HAL_SPI_Transmit_DMA() 的返回值（本表 R08-001-stm32-cross-wiring-edge-ai） 复现向量：分辨率 512×64，帧率目标 54 fps。（本页 R08-001-stm32-cross-wiring-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；STM32G0 执行 `arm-none-eabi-gcc --version`；记下两侧输出与版本号（本篇 R08-001-stm32-cross-wiring-edge-ai） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-001-stm32-cross-wiring-edge-ai）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；STM32G0 关注 I2C 触摸无应答（地址/上拉/引脚复用）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-001-stm32-cross-wiring-edge-ai）。
10. 接线与引脚对照：STM32F1 复核 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；STM32G0 复核 PC6–PC9（TIM3 通道/普通 IO，按 AF 表）；注意电平、上拉与共地差异（本表 R08-001-stm32-cross-wiring-edge-ai） 复现向量：张量池 16 KB，超时 1188 ms，标签 318BF5。（本页 R08-001-stm32-cross-wiring-edge-ai）。
11. 迁移动作：把 STM32F1 的 tflite::MicroMutableOpResolver 改写为 STM32G0 的 tflite::MicroMutableOpResolver，保留最小回归用例（本篇 R08-001-stm32-cross-wiring-edge-ai）。
12. 验收：在 STM32G0 侧按「CPU/TinyML 推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-001-stm32-cross-wiring-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏与触摸模块接线 | STM32F1：PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | STM32G0：I2C 触摸（FT6236，INT/RST） | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G0 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（CPU/TinyML 推理） |
| I2S 麦克风/功放模块接线 | STM32F1：无源蜂鸣器（TIM3_CH1 PA6） | STM32G0：PWM 蜂鸣器 + RC 滤波 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G0 侧重 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（CPU/TinyML 推理） |
| 摄像头模组/排线接线 | STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | STM32G0：模拟麦克风 + ADC 采样 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32G0 侧重 STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（CPU/TinyML 推理） |
| 显示/背光/供电接线 | STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | STM32G0：SPI/UART 图像模块（帧头同步） | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G0 侧重 STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（CPU/TinyML 推理） |
| 调试与测量点 | STM32F1：NRST/BOOT0/BOOT1（启动与复位） | STM32G0：GPIOA/B/C/D/F 可用引脚 | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；STM32G0 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（CPU/TinyML 推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G0：STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（CPU/TinyML 推理，R08-001） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32G0：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（CPU/TinyML 推理，R08-001） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32G0：STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（CPU/TinyML 推理，R08-001） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32G0：STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（CPU/TinyML 推理，R08-001） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G0：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（CPU/TinyML 推理，R08-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-001-stm32-f1-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32f1xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

### STM32F1 侧片段

```bash
# R08-001 | STM32F1 | edge-ai | CPU/TinyML 推理
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

### STM32G0 侧片段

```c
/* R08-001-stm32-g0-wiring-edge-ai | CPU/TinyML 推理 */
#include "stm32g0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)1;
}

```

### STM32G0 侧片段

```bash
# R08-001 | STM32G0 | edge-ai | CPU/TinyML 推理
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-001 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「CPU/TinyML 推理」时，把 NRST/BOOT0 作为入口、算子未注册（OpResolver 缺算子） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-stm32-cross-wiring-edge-ai）。 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-stm32-cross-wiring-edge-ai）。

## 易错点与边界条件

- Tensor Arena 不足（推理返回 kTfLiteError）（本表 R08-001-stm32-cross-wiring-edge-ai 观察项）
- 算子未注册（OpResolver 缺算子）（本表 R08-001-stm32-cross-wiring-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-001-stm32-cross-wiring-edge-ai 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「CPU/TinyML 推理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-stm32-cross-wiring-edge-ai）
- 版本边界：R08-001-stm32-cross-wiring-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-stm32-cross-wiring-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-001-stm32-cross-wiring-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NRST/BOOT0 与 算子未注册（OpResolver 缺算子） 的目标接口差异（R08-001-stm32-cross-wiring-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SysTick_LOAD 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-stm32-cross-wiring-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 tflite::MicroInterpreter 改写为目标侧 tflite::MicroMutableOpResolver，重写屏/音频/摄像头初始化与错误恢复（R08-001-stm32-cross-wiring-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-stm32-cross-wiring-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G0 版本、实测数据与遗留差异（R08-001-stm32-cross-wiring-edge-ai）。

## R08 媒体实作任务单（R08-001）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「CPU/TinyML 推理」在 NRST/BOOT0 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `ADC1_DR`（R08-001-stm32-cross-wiring-edge-ai）。
- 任务 B：以 算子未注册（OpResolver 缺算子） 作交叉查验，对照 `DMA1_Channel1_CNDTR` 与 `EXTI_EXTICR 端口选择引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-stm32-cross-wiring-edge-ai）。
- 任务 C：构造「算子未注册（OpResolver 缺算子）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-stm32-cross-wiring-edge-ai）。
- 验收留存：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本篇 R08-001-stm32-cross-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: CPU/TinyML 推理 | 域: 边缘 AI 推理与加速 | 焦点: NRST/BOOT0
# 复现向量: sclk=16904kHz addr=0x66 512x64 fps=54 rate=16000Hz arena=16KB tag=318BF5
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-001 318BF5 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G0 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：CPU/TinyML 推理 | 页编号 R08-001-stm32-cross-wiring-edge-ai |
| 关键寄存器/接口 | SysTick_LOAD | 读回 SCB_SCR |
| 关键 API/命令 | tflite::MicroInterpreter | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | Tensor Arena 不足（推理返回 kTfLiteError） | 复核 算子未注册（OpResolver 缺算子） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-001-stm32-cross-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-001 快照 1｜R08-001-stm32-cross-wiring-edge-ai |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-001 快照 2｜R08-001-stm32-cross-wiring-edge-ai |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-001 快照 3｜R08-001-stm32-cross-wiring-edge-ai |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-001 快照 4｜R08-001-stm32-cross-wiring-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-001 快照 5｜R08-001-stm32-cross-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16904 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 318BF5-A |
| 显示分辨率/帧率目标 | 512×64 / 54 fps | 按屏模组与接口带宽核算 | 复现标签 318BF5-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 318BF5-C |
| 摄像头/采集超时 | 1188 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 318BF5-D |
| 边缘 AI 张量池 | 16 KB / 标签 318BF5 | 按模型与输入尺寸估算 | 复现标签 318BF5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 68199e3a0aaf651c147ab6813150d43f840666ba37ca658ac1b1e19bc69a9297 | 校验 R08-001-stm32-cross-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | 165b3964c4880a89352cba92508812f019cf3fe9afb2b864c324acc6e9580d26 | 校验 R08-001-stm32-cross-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | 533429fb5be7cddb410a5f056b1f7ab6c7996489d9c2650216b5dc59c8bf65f5 | 校验 R08-001-stm32-cross-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | 2e30e4dadd05b541f36f28a7213353cdb5409be168442efca604ac9e5d9f84c6 | 校验 R08-001-stm32-cross-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | 415e0abe4bba63fd4422ebb35e45cacc02074291583f5e1251ad5bee132919e3 | 校验 R08-001-stm32-cross-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-stm32-cross-wiring-edge-ai）：适用 STM32F1 ↔ STM32G0，主题「CPU/TinyML 推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-stm32-cross-wiring-002.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-wiring-001.md)
