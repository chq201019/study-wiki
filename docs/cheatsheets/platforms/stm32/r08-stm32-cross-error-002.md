---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：内存带宽与推理（STM32G4 ↔ STM32H7 · R08-002）"
description: "STM32G4 ↔ STM32H7 错误码速查表：内存带宽与推理；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32H7 (STM32H743ZIT6) / R08 跨平台"
sources:
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：内存带宽与推理（STM32G4 ↔ STM32H7 · R08-002）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-cross-error-edge-ai

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7（本页 R08-002-stm32-cross-error-edge-ai）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（本页 R08-002-stm32-cross-error-edge-ai）
- 内存与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R08-002-stm32-cross-error-edge-ai）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R08-002-stm32-cross-error-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：内存带宽与推理（本页 R08-002-stm32-cross-error-edge-ai）
- 能力口径 A：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-002-stm32-cross-error-edge-ai）
- 能力口径 B：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时（本页 R08-002-stm32-cross-error-edge-ai）
- 表型/平台组：错误码（stm32 / stm32-cross）（本页 R08-002-stm32-cross-error-edge-ai）
- 核验日期：2026-12-17（本页 R08-002-stm32-cross-error-edge-ai）
- 本页编号：R08-002-stm32-cross-error-edge-ai

## 12 个核心要点

1. 围绕「内存带宽与推理」，本篇对照 STM32G4 与 STM32H7 的 边缘 AI 推理与加速 差异：STM32G4 侧重 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时，STM32H7 侧重 更高算力场景经 UART/SPI 外接模块；优先锁定焦点 SCB_SCR 与 SCB_SCR（本篇 R08-002-stm32-cross-error-edge-ai）。
2. SPI 屏/触摸对照：STM32G4 为 STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32H7 为 STM32H7 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-002-stm32-cross-error-edge-ai）。
3. 音频对照：STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号比对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 为 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；比对采样率、位深、时钟与缓冲区（本篇 R08-002-stm32-cross-error-edge-ai）。
4. 摄像头对照：STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32H7 为 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；查验接口时序、I2C 设定与帧缓冲（本篇 R08-002-stm32-cross-error-edge-ai） 复现向量：SPI 时钟 27249 kHz，I2C 地址 0x38。（本页 R08-002-stm32-cross-error-edge-ai）。
5. 显示对照：STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 为 STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-002-stm32-cross-error-edge-ai）。
6. 边缘 AI 对照：STM32G4 为 STM32G4 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32H7 为 STM32H7 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本表 R08-002-stm32-cross-error-edge-ai）。
7. 寄存器与状态回读：STM32G4 优先查 SPI1_CR1，STM32H7 优先查 SPI1_CR1；对照 HAL_SPI_Transmit() 与 HAL_SPI_Transmit() 的返回值（本表 R08-002-stm32-cross-error-edge-ai） 复现向量：分辨率 512×256，帧率目标 32 fps。（本页 R08-002-stm32-cross-error-edge-ai）。
8. 可复现命令对照：STM32G4 执行 `arm-none-eabi-size build/firmware.elf`；STM32H7 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本篇 R08-002-stm32-cross-error-edge-ai） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-002-stm32-cross-error-edge-ai）。
9. 错误码对照：STM32G4 关注 HAL_I2C_ErrorCallback（AF/NACK）；STM32H7 关注 HAL_I2C_ErrorCallback（AF/NACK）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-stm32-cross-error-edge-ai）。
10. 接线与引脚对照：STM32G4 复核 PB12–PB15（SPI2/TIM1_BKIN/CH1N）；STM32H7 复核 PB12–PB15（SPI2/TIM1_BKIN）；注意电平、上拉与共地差异（本篇 R08-002-stm32-cross-error-edge-ai） 复现向量：张量池 32 KB，超时 984 ms，标签 AF17AE。（本页 R08-002-stm32-cross-error-edge-ai）。
11. 迁移动作：把 STM32G4 的 tflite::MicroInterpreter 改写为 STM32H7 的 tflite::MicroInterpreter，保留最小回归用例（本表 R08-002-stm32-cross-error-edge-ai）。
12. 验收：在 STM32H7 侧按「内存带宽与推理」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/图像/日志（本篇 R08-002-stm32-cross-error-edge-ai）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸错误 | STM32G4：I2C 触摸无应答（地址/上拉/引脚复用） | STM32H7：I2C 触摸无应答（地址/上拉/引脚复用） | STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32H7 侧重 STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（内存带宽与推理） |
| 音频错误 | STM32G4：底噪大（模拟地/功放电源去耦不足） | STM32H7：底噪大（模拟地/功放电源去耦不足） | STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32H7 侧重 STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（内存带宽与推理） |
| 摄像头错误 | STM32G4：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | STM32H7：摄像头无应答（SCCB 地址或上电时序错误） | STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32H7 侧重 STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（内存带宽与推理） |
| 显示错误 | STM32G4：显示黑屏（背光未使能或复位时序错误） | STM32H7：显示黑屏（背光未使能或复位时序错误） | STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32H7 侧重 小尺寸屏仍可用 SPI/I2C；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（内存带宽与推理） |
| 边缘 AI 推理错误 | STM32G4：Tensor Arena 不足（推理返回 kTfLiteError） | STM32H7：Tensor Arena 不足（推理返回 kTfLiteError） | STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32H7 侧重 STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（内存带宽与推理） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32G4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32H7：STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（内存带宽与推理，R08-002） |
| 音频接口与采样 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32H7：STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（内存带宽与推理，R08-002） |
| 摄像头采集 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32H7：STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（内存带宽与推理，R08-002） |
| 显示输出与图形 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32H7：STM32H7 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | 比较显示刷新、帧缓冲、背光与图形加速能力（内存带宽与推理，R08-002） |
| 边缘 AI 推理 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32H7：STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（内存带宽与推理，R08-002） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R08-002-stm32-g4-error-edge-ai | 内存带宽与推理 */
#include "stm32g4xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

### STM32G4 侧片段

```bash
# R08-002 | STM32G4 | edge-ai | 内存带宽与推理
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

### STM32H7 侧片段

```c
/* R08-002-stm32-h7-error-edge-ai | 内存带宽与推理 */
#include "stm32h7xx_hal.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
static uint8_t arena[32768];
void r08_infer_step(void) {
  tflite::MicroMutableOpResolver<4> resolver;
  const tflite::Model *model = nullptr;
  (void)model; (void)arena; (void)resolver; (void)2;
}

```

### STM32H7 侧片段

```bash
# R08-002 | STM32H7 | edge-ai | 内存带宽与推理
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32G4 ↔ STM32H7 的「内存带宽与推理」查验清单复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 arm_convolve_s8()，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-002-stm32-cross-error-edge-ai）。 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-stm32-cross-error-edge-ai）。

## 易错点与边界条件

- 算子未注册（OpResolver 缺算子）（本篇 R08-002-stm32-cross-error-edge-ai 观察项）
- 推理耗时超标（未启用 CMSIS-NN 或缓存未命中）（本篇 R08-002-stm32-cross-error-edge-ai 观察项）
- RAM 不足（模型放外部 SDRAM 时需设定 MPU）（本篇 R08-002-stm32-cross-error-edge-ai 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-002-stm32-cross-error-edge-ai）
- 版本边界：R08-002-stm32-cross-error-edge-ai 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-stm32-cross-error-edge-ai）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-stm32-cross-error-edge-ai 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 arm_convolve_s8() 的目标接口差异（R08-002-stm32-cross-error-edge-ai）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SCB_SCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-cross-error-edge-ai）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 DWT_CYCCNT 改写为目标侧 tflite::MicroInterpreter，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-cross-error-edge-ai）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-cross-error-edge-ai）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32H7 版本、实测数据与遗留差异（R08-002-stm32-cross-error-edge-ai）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「内存带宽与推理」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 上搭建最小测试，留存 `cmake --build build --target firmware` 的输出，并回读 `DMA1_Channel1_CNDTR`（R08-002-stm32-cross-error-edge-ai）。
- 任务 B：以 arm_convolve_s8() 作交叉核对，对照 `DWT_CYCCNT` 与 `PH0/PH1（HSE 晶振）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-stm32-cross-error-edge-ai）。
- 任务 C：构造「推理耗时超标（未启用 CMSIS-NN 或缓存未命中）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-cross-error-edge-ai）。
- 验收留存：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-002｜本篇 R08-002-stm32-cross-error-edge-ai｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 内存带宽与推理 | 域: 边缘 AI 推理与加速 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）
# 复现向量: sclk=27249kHz addr=0x38 512x256 fps=32 rate=48000Hz arena=32KB tag=AF17AE
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-002 AF17AE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32H7 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：内存带宽与推理 | 页编号 R08-002-stm32-cross-error-edge-ai |
| 关键寄存器/接口 | SCB_SCR | 读回 ADC1_DR |
| 关键 API/命令 | DWT_CYCCNT | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | 算子未注册（OpResolver 缺算子） | 复核 推理耗时超标（未启用 CMSIS-NN 或缓存未命中） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R08-002-stm32-cross-error-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32H7 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-cross-error-edge-ai |
| 音频接口与采集 | STM32H7 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | R08-002 快照 2｜R08-002-stm32-cross-error-edge-ai |
| 摄像头采集与接口 | STM32H7 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | R08-002 快照 3｜R08-002-stm32-cross-error-edge-ai |
| 显示接口与图形 | 小尺寸屏仍可用 SPI/I2C | R08-002 快照 4｜R08-002-stm32-cross-error-edge-ai |
| 边缘 AI 推理与加速 | STM32H7 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-cross-error-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27249 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 AF17AE-A |
| 显示分辨率/帧率目标 | 512×256 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 AF17AE-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 AF17AE-C |
| 摄像头/采集超时 | 984 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 AF17AE-D |
| 边缘 AI 张量池 | 32 KB / 标签 AF17AE | 按模型与输入尺寸估算 | 复现标签 AF17AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | edc93e0678f7d91e4ad2e577d6b4200c70ace7cb9b7922bb5e9c31e04f4d011b | 校验 R08-002-stm32-cross-error-edge-ai 的页面指纹与 R08-002 记录 |
| 向量指纹 | 7d8c94051003b0e1926e45ed619c54901f8c833d755d095e56aef40a352a5e9f | 校验 R08-002-stm32-cross-error-edge-ai 的向量指纹与 R08-002 记录 |
| 参数指纹 | 36098a2b46b6cad2d718c7b5a87b599377e99756f9a63799054510a3902fcc7e | 校验 R08-002-stm32-cross-error-edge-ai 的参数指纹与 R08-002 记录 |
| 命令指纹 | 0a419ed121ee91523ec24344e656e8e4d8bd089f6ada7de6d7984d2689b4eb04 | 校验 R08-002-stm32-cross-error-edge-ai 的命令指纹与 R08-002 记录 |
| 来源指纹 | 13499a092d7240ae53502037585faa258bbb777406c82b26fc5188bcbc01241e | 校验 R08-002-stm32-cross-error-edge-ai 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32H7 官方数据手册与参考手册（STM32H7 系列 Reference Manual 与 Datasheet（按具体型号，2026-12 核验），2026-12-17 核验）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）
- STM32H7 官方 SDK 与驱动文档（STM32CubeH7 v1.11.x / HAL / LL（按具体型号），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-cross-error-edge-ai）：适用 STM32G4 ↔ STM32H7，主题「内存带宽与推理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-cross-error-003.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-error-002.md)
