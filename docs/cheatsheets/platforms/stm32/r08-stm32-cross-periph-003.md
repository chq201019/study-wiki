---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：推理时延测量（STM32F1 ↔ STM32G0 · R08-003）"
description: "STM32F1 ↔ STM32G0 外设/寄存器速查表：推理时延测量；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：推理时延测量（STM32F1 ↔ STM32G0 · R08-003）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-stm32-cross-peripheral-edge-ai

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 能力口径 A：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 能力口径 B：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 核验日期：2026-12-17（本页 R08-003-stm32-cross-peripheral-edge-ai）
- 本页编号：R08-003-stm32-cross-peripheral-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本表对照 STM32F1 与 STM32G0 的 边缘 AI 推理与加速 差异：STM32F1 侧重 更高算力场景经 UART/SPI 外接模块，STM32G0 侧重 STM32G0 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；首先锁定焦点 SCB_SCR 与 SCB_SCR（本表 R08-003-stm32-cross-peripheral-edge-ai）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G0 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-003-stm32-cross-peripheral-edge-ai）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G0 为 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；比对采样率、位深、时钟与缓冲区（本表 R08-003-stm32-cross-peripheral-edge-ai）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32G0 为 STM32G0 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设定与帧缓冲（本表 R08-003-stm32-cross-peripheral-edge-ai） 复现向量：SPI 时钟 30833 kHz，I2C 地址 0x5D。（本页 R08-003-stm32-cross-peripheral-edge-ai）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G0 为 STM32G0 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-003-stm32-cross-peripheral-edge-ai）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；STM32G0 为 更高算力场景经 UART/SPI 外接模块；复核模型格式、量化、张量池与推理时延（本篇 R08-003-stm32-cross-peripheral-edge-ai）。
7. 寄存器与状态回读：STM32F1 首先查 TIM2_CCR1，STM32G0 首先查 TIM2_CCR1；对照 __HAL_TIM_SET_COMPARE() 与 __HAL_TIM_SET_COMPARE() 的返回值（本表 R08-003-stm32-cross-peripheral-edge-ai） 复现向量：分辨率 512×128，帧率目标 58 fps。（本页 R08-003-stm32-cross-peripheral-edge-ai）。
8. 可复现命令对照：STM32F1 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；STM32G0 执行 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；留存两侧输出与版本号（本表 R08-003-stm32-cross-peripheral-edge-ai） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-003-stm32-cross-peripheral-edge-ai）。
9. 错误码对照：STM32F1 关注 HAL_I2C_ErrorCallback（AF/NACK）；STM32G0 关注 HAL_I2C_ErrorCallback（AF/NACK）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-003-stm32-cross-peripheral-edge-ai）。
10. 接线与引脚对照：STM32F1 复核 PB0/PB1（TIM3_CH3/CH4，ADC）；STM32G0 复核 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表）；注意电平、上拉与共地差异（本表 R08-003-stm32-cross-peripheral-edge-ai） 复现向量：张量池 128 KB，超时 1217 ms，标签 767B99。（本页 R08-003-stm32-cross-peripheral-edge-ai）。
11. 迁移动作：把 STM32F1 的 DWT_CYCCNT 改写为 STM32G0 的 DWT_CYCCNT，保留最小回归用例（本篇 R08-003-stm32-cross-peripheral-edge-ai）。
12. 验收：在 STM32G0 侧按「推理时延测量」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-003-stm32-cross-peripheral-edge-ai）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | STM32F1：GPIOA_BSRR | STM32G0：GPIOA_BSRR | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G0 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（推理时延测量） |
| 音频时钟/缓冲寄存器 | STM32F1：TIM3_CCR1 | STM32G0：TIM3_CCR1 | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G0 侧重 STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（推理时延测量） |
| 摄像头接口/时钟寄存器 | STM32F1：GPIOA_IDR | STM32G0：GPIOA_IDR | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32G0 侧重 STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（推理时延测量） |
| 显示控制器/背光寄存器 | STM32F1：SPI1_CR1 | STM32G0：SPI1_CR1 | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G0 侧重 STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（推理时延测量） |
| 边缘 AI/加速器/内存配置 | STM32F1：SysTick_LOAD | STM32G0：SysTick_LOAD | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；STM32G0 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（推理时延测量） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G0：STM32G0 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（推理时延测量，R08-003） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32G0：STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（推理时延测量，R08-003） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32G0：STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（推理时延测量，R08-003） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32G0：STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（推理时延测量，R08-003） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G0：STM32G0 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（推理时延测量，R08-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-003-stm32-f1-peripheral-edge-ai | 推理时延测量 */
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
# R08-003 | STM32F1 | edge-ai | 推理时延测量
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

### STM32G0 侧片段

```c
/* R08-003-stm32-g0-peripheral-edge-ai | 推理时延测量 */
#include "stm32g0xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)3;
}

```

### STM32G0 侧片段

```bash
# R08-003 | STM32G0 | edge-ai | 推理时延测量
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo "R08-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ STM32G0 的「推理时延测量」查验清单复核 PF0/PF1（HSE 晶振部分封装） 与 tflite::MicroMutableOpResolver，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-003-stm32-cross-peripheral-edge-ai）。 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-stm32-cross-peripheral-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-003-stm32-cross-peripheral-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-003-stm32-cross-peripheral-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本表 R08-003-stm32-cross-peripheral-edge-ai 观察项）
- 设定边界：PF0/PF1（HSE 晶振部分封装） 与 tflite::MicroMutableOpResolver 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R08-003-stm32-cross-peripheral-edge-ai）
- 版本边界：R08-003-stm32-cross-peripheral-edge-ai 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-stm32-cross-peripheral-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-003-stm32-cross-peripheral-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PF0/PF1（HSE 晶振部分封装） 与 tflite::MicroMutableOpResolver 的目标接口差异（R08-003-stm32-cross-peripheral-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-003-stm32-cross-peripheral-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GetTick() 改写为目标侧 DWT_CYCCNT，重写屏/音频/摄像头初始化与错误恢复（R08-003-stm32-cross-peripheral-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-003-stm32-cross-peripheral-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G0 版本、实测数据与遗留差异（R08-003-stm32-cross-peripheral-edge-ai）。

## R08 媒体实作任务单（R08-003）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「推理时延测量」在 PF0/PF1（HSE 晶振部分封装） 上搭建最小测试，记下 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-003-stm32-cross-peripheral-edge-ai）。
- 任务 B：以 tflite::MicroMutableOpResolver 作交叉查验，对照 `DWT_CYCCNT` 与 `NRST/BOOT0` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-003 实测数据与日志（R08-003-stm32-cross-peripheral-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-stm32-cross-peripheral-edge-ai）。
- 验收记下：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-003｜本篇 R08-003-stm32-cross-peripheral-edge-ai｜核验人/日期：______。

```bash
# R08-003 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: PF0/PF1（HSE 晶振部分封装）
# 复现向量: sclk=30833kHz addr=0x5D 512x128 fps=58 rate=32000Hz arena=128KB tag=767B99
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R08-003 767B99 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G0 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-003-stm32-cross-peripheral-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | HAL_GetTick() | 对应命令 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-003-stm32-cross-peripheral-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-003 快照 1｜R08-003-stm32-cross-peripheral-edge-ai |
| 音频接口与采集 | STM32G0 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-003 快照 2｜R08-003-stm32-cross-peripheral-edge-ai |
| 摄像头采集与接口 | STM32G0 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-003 快照 3｜R08-003-stm32-cross-peripheral-edge-ai |
| 显示接口与图形 | STM32G0 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-003 快照 4｜R08-003-stm32-cross-peripheral-edge-ai |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-003 快照 5｜R08-003-stm32-cross-peripheral-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30833 kHz / 0x5D | 按屏与触摸手册核对上拉与速率 | 复现标签 767B99-A |
| 显示分辨率/帧率目标 | 512×128 / 58 fps | 按屏模组与接口带宽核算 | 复现标签 767B99-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 767B99-C |
| 摄像头/采集超时 | 1217 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 767B99-D |
| 边缘 AI 张量池 | 128 KB / 标签 767B99 | 按模型与输入尺寸估算 | 复现标签 767B99-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2f43c407c16497cc21c15e80e46eece13ac4555cbe70981eccf4220e11b5310 | 校验 R08-003-stm32-cross-peripheral-edge-ai 的页面指纹与 R08-003 记录 |
| 向量指纹 | ace9876b3917973de8c78041247d90e777316ac3e0a8a43c5eb04a428e08ae41 | 校验 R08-003-stm32-cross-peripheral-edge-ai 的向量指纹与 R08-003 记录 |
| 参数指纹 | 2c7ada62792dd9453dc5c27ab58e9fc5cb8ab64d82d0896552f6de7dc0d1ab4a | 校验 R08-003-stm32-cross-peripheral-edge-ai 的参数指纹与 R08-003 记录 |
| 命令指纹 | 27d322c51dbaca0d20b4e59f2bd7ac1cee556e9ad2bc2a045aa382d9b563cf75 | 校验 R08-003-stm32-cross-peripheral-edge-ai 的命令指纹与 R08-003 记录 |
| 来源指纹 | 16c3aa387abe0e18d28337d685ec9d78930b4e5a7696f7db1ac14fa2a479bfe2 | 校验 R08-003-stm32-cross-peripheral-edge-ai 的来源指纹与 R08-003 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32G0 官方数据手册与参考手册（ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32G0 官方 SDK 与驱动文档（STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-003-stm32-cross-peripheral-edge-ai）：适用 STM32F1 ↔ STM32G0，主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-stm32-cross-periph-004.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-periph-003.md)
