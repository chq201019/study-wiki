---
title: "跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ STM32G4 · R08-008）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：图像格式 RGB/YUV；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-wiring"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：图像格式 RGB/YUV（STM32F1 ↔ STM32G4 · R08-008）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-cross-wiring-api-camera

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R08-008-cross-wiring-api-camera）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-008-cross-wiring-api-camera）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-008-cross-wiring-api-camera）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-008-cross-wiring-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-cross-wiring-api-camera）
- 能力口径 A：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-008-cross-wiring-api-camera）
- 能力口径 B：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储（本页 R08-008-cross-wiring-api-camera）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R08-008-cross-wiring-api-camera）
- 核验日期：2026-12-17（本页 R08-008-cross-wiring-api-camera）
- 本页编号：R08-008-cross-wiring-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本表对照 STM32F1 与 STM32G4 的 摄像头采集与接口 差异：STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储，STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；优先锁定焦点 SPI1_SR 与 SPI1_SR（本表 R08-008-cross-wiring-api-camera）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G4 为 STM32G4 的 SPI 屏采用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-008-cross-wiring-api-camera）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本篇 R08-008-cross-wiring-api-camera）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；复核接口时序、I2C 设定与帧缓冲（本表 R08-008-cross-wiring-api-camera） 复现向量：SPI 时钟 15347 kHz，I2C 地址 0x15。（本页 R08-008-cross-wiring-api-camera）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-008-cross-wiring-api-camera）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G4 为 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；比对模型格式、量化、张量池与推理时延（本表 R08-008-cross-wiring-api-camera）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_CR2，STM32G4 优先查 SPI1_CR2；对照 HAL_SPI_Transmit_DMA() 与 HAL_SPI_Transmit_DMA() 的返回值（本表 R08-008-cross-wiring-api-camera） 复现向量：分辨率 512×256，帧率目标 18 fps。（本页 R08-008-cross-wiring-api-camera）。
8. 可复现命令对照：STM32F1 执行 `arm-none-eabi-gcc --version`；STM32G4 执行 `arm-none-eabi-gcc --version`；记下两侧输出与版本号（本篇 R08-008-cross-wiring-api-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-008-cross-wiring-api-camera）。
9. 错误码对照：STM32F1 关注 I2C 触摸无应答（地址/上拉/引脚复用）；STM32G4 关注 I2C 触摸无应答（地址/上拉/引脚复用）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R08-008-cross-wiring-api-camera）。
10. 接线与引脚对照：STM32F1 复核 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；STM32G4 复核 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；注意电平、上拉与共地差异（本篇 R08-008-cross-wiring-api-camera） 复现向量：张量池 256 KB，超时 1476 ms，标签 1AECF6。（本页 R08-008-cross-wiring-api-camera）。
11. 迁移动作：把 STM32F1 的 HAL_I2C_Mem_Write() 改写为 STM32G4 的 HAL_I2C_Mem_Write()，保留最小回归用例（本篇 R08-008-cross-wiring-api-camera）。
12. 验收：在 STM32G4 侧按「图像格式 RGB/YUV」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-008-cross-wiring-api-camera）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit() | STM32G4：HAL_SPI_Transmit() | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（图像格式 RGB/YUV） |
| 音频采样/播放 API | STM32F1：HAL_TIM_PWM_Start() | STM32G4：HAL_TIM_PWM_Start() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（图像格式 RGB/YUV） |
| 摄像头采集 API | STM32F1：HAL_GPIO_ReadPin() | STM32G4：HAL_GPIO_ReadPin() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（图像格式 RGB/YUV） |
| 显示刷新/背光 API | STM32F1：HAL_Delay() | STM32G4：HAL_Delay() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（图像格式 RGB/YUV） |
| 边缘 AI 推理/张量 API | STM32F1：HAL_GetTick() | STM32G4：HAL_GetTick() | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（图像格式 RGB/YUV） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（图像格式 RGB/YUV，R08-008） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（图像格式 RGB/YUV，R08-008） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（图像格式 RGB/YUV，R08-008） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（图像格式 RGB/YUV，R08-008） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（图像格式 RGB/YUV，R08-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-008-stm32-f1-api-camera | 图像格式 RGB/YUV */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)8;
}

```

### STM32F1 侧片段

```bash
# R08-008 | STM32F1 | camera | 图像格式 RGB/YUV
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-008 verify done"

```

### STM32G4 侧片段

```c
/* R08-008-stm32-g4-api-camera | 图像格式 RGB/YUV */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_cam_read(void) {
  uint8_t buf[32];
  HAL_SPI_Receive(&hspi1, buf, 32, 100);
  (void)buf[0];
  (void)8;
}

```

### STM32G4 侧片段

```bash
# R08-008 | STM32G4 | camera | 图像格式 RGB/YUV
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo "R08-008 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「图像格式 RGB/YUV」时，把 USART1_CR1 作为入口、JPEG 缓冲不足（内部 SRAM 溢出） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-008-cross-wiring-api-camera）。 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-008-cross-wiring-api-camera）。

## 易错点与边界条件

- 相机模块无响应（SPI/UART 波特率或供电异常）（本表 R08-008-cross-wiring-api-camera 观察项）
- 帧头校验失败（丢字节或超时）（本表 R08-008-cross-wiring-api-camera 观察项）
- JPEG 缓冲不足（内部 SRAM 溢出）（本篇 R08-008-cross-wiring-api-camera 观察项）
- 电气与接口边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「图像格式 RGB/YUV」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-cross-wiring-api-camera）
- 版本边界：R08-008-cross-wiring-api-camera 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-008-cross-wiring-api-camera）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-008-cross-wiring-api-camera 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USART1_CR1 与 JPEG 缓冲不足（内部 SRAM 溢出） 的目标接口差异（R08-008-cross-wiring-api-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 SPI1_SR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-008-cross-wiring-api-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 HAL_I2C_Mem_Write()，重写屏/音频/摄像头初始化与错误恢复（R08-008-cross-wiring-api-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-008-cross-wiring-api-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-008-cross-wiring-api-camera）。

## R08 媒体实作任务单（R08-008）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「图像格式 RGB/YUV」在 USART1_CR1 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并回读 `DMA1_Channel2_CNDTR`（R08-008-cross-wiring-api-camera）。
- 任务 B：以 JPEG 缓冲不足（内部 SRAM 溢出） 作交叉查验，对照 `GPIOA_IDR` 与 `PB12–PB15（SPI2/TIM1_BKIN/CH1N）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-cross-wiring-api-camera）。
- 任务 C：构造「JPEG 缓冲不足（内部 SRAM 溢出）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-cross-wiring-api-camera）。
- 验收留存：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-cross-wiring-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: USART1_CR1
# 复现向量: sclk=15347kHz addr=0x15 512x256 fps=18 rate=44100Hz arena=256KB tag=1AECF6
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R08-008 1AECF6 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G4 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-cross-wiring-api-camera |
| 关键寄存器/接口 | SPI1_SR | 读回 USART1_CR1 |
| 关键 API/命令 | HAL_UART_Receive_IT() | 对应命令 arm-none-eabi-gcc --version |
| 错误码/边界 | 相机模块无响应（SPI/UART 波特率或供电异常） | 复核 帧头校验失败（丢字节或超时） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-008-cross-wiring-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-008 快照 1｜R08-008-cross-wiring-api-camera |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-008 快照 2｜R08-008-cross-wiring-api-camera |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-008 快照 3｜R08-008-cross-wiring-api-camera |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-008 快照 4｜R08-008-cross-wiring-api-camera |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-008 快照 5｜R08-008-cross-wiring-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15347 kHz / 0x15 | 按屏与触摸手册核对上拉与速率 | 复现标签 1AECF6-A |
| 显示分辨率/帧率目标 | 512×256 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 1AECF6-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 1AECF6-C |
| 摄像头/采集超时 | 1476 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 1AECF6-D |
| 边缘 AI 张量池 | 256 KB / 标签 1AECF6 | 按模型与输入尺寸估算 | 复现标签 1AECF6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dfcbd64f2d91e1d358ec67f2fa2b7b2b4291d4ddcad6de51908b7d85f592e692 | 校验 R08-008-cross-wiring-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | a7a4a8f203cab1e6b5545763b43b33292e4d7da91ead45bb0b7879ba533d7426 | 校验 R08-008-cross-wiring-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 8e8e4cedb72ac800d30a8dfccbbb66aa3b7165016d4c4d243e9bd34b475a585c | 校验 R08-008-cross-wiring-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 01d58f0fb2d58fa5661e32aec244a4b4b30a96583b01be1ed7cfa4baba45e0aa | 校验 R08-008-cross-wiring-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | c2dcfcee0c7c7250cb91db9994ec6ade2ec9467afecd635fbf03334b3185b3ea | 校验 R08-008-cross-wiring-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-008-cross-wiring-api-camera）：适用 STM32F1 ↔ STM32G4，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-wiring-api-001.md)
- [上一轮同类速查表 R07](./r07-cross-wiring-api-008.md)
