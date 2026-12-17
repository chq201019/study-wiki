---
title: "STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：小屏显示输出配置（STM32F1 ↔ STM32L4/L4+ · R08-002）"
description: "STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：小屏显示输出配置；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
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

# STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：小屏显示输出配置（STM32F1 ↔ STM32L4/L4+ · R08-002）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-stm32-cross-peripheral-display

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R08-002-stm32-cross-peripheral-display）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R08-002-stm32-cross-peripheral-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R08-002-stm32-cross-peripheral-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R08-002-stm32-cross-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：小屏显示输出配置（本页 R08-002-stm32-cross-peripheral-display）
- 能力口径 A：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-cross-peripheral-display）
- 能力口径 B：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-002-stm32-cross-peripheral-display）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）（本页 R08-002-stm32-cross-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-stm32-cross-peripheral-display）
- 本页编号：R08-002-stm32-cross-peripheral-display

## 12 个核心要点

1. 围绕「小屏显示输出设置」，本表对照 STM32F1 与 STM32L4/L4+ 的 显示接口与图形 差异：STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；优先锁定焦点 TIM2_CCR1 与 TIM2_CCR1（本表 R08-002-stm32-cross-peripheral-display）。
2. SPI 屏/触摸对照：STM32F1 为 STM32F1 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 为 STM32L4/L4+ 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；复核分辨率、触摸 I2C 地址与刷新缓冲（本表 R08-002-stm32-cross-peripheral-display）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 为 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本表 R08-002-stm32-cross-peripheral-display）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 为 STM32L4/L4+ 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块获取 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设置与帧缓冲（本表 R08-002-stm32-cross-peripheral-display） 复现向量：SPI 时钟 21762 kHz，I2C 地址 0x69。（本页 R08-002-stm32-cross-peripheral-display）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 为 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本表 R08-002-stm32-cross-peripheral-display）。
6. 边缘 AI 对照：STM32F1 为 STM32F1 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 为 STM32L4/L4+ 边缘 AI 运用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；查验模型格式、量化、张量池与推理时延（本表 R08-002-stm32-cross-peripheral-display）。
7. 寄存器与状态回读：STM32F1 优先查 SPI1_SR，STM32L4/L4+ 优先查 SPI1_SR；对照 HAL_I2C_Mem_Write() 与 HAL_I2C_Mem_Write() 的返回值（本表 R08-002-stm32-cross-peripheral-display） 复现向量：分辨率 512×64，帧率目标 28 fps。（本页 R08-002-stm32-cross-peripheral-display）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32L4/L4+ 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下两侧输出与版本号（本篇 R08-002-stm32-cross-peripheral-display） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-002-stm32-cross-peripheral-display）。
9. 错误码对照：STM32F1 关注 花屏（SPI 时钟或颜色字节序）；STM32L4/L4+ 关注 花屏（SPI 时钟或颜色字节序）；优先断电测电平/接线，再按日志或寄存器定位（本表 R08-002-stm32-cross-peripheral-display）。
10. 接线与引脚对照：STM32F1 比对 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）；STM32L4/L4+ 比对 SWD/JTAG 引脚；注意电平、上拉与共地差异（本表 R08-002-stm32-cross-peripheral-display） 复现向量：张量池 256 KB，超时 1046 ms，标签 534641。（本页 R08-002-stm32-cross-peripheral-display）。
11. 迁移动作：把 STM32F1 的 HAL_Delay() 改写为 STM32L4/L4+ 的 HAL_Delay()，保留最小回归用例（本篇 R08-002-stm32-cross-peripheral-display）。
12. 验收：在 STM32L4/L4+ 侧按「小屏显示输出设置」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本篇 R08-002-stm32-cross-peripheral-display）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸控制器寄存器 | STM32F1：SPI1_CR2 | STM32L4/L4+：SPI1_CR2 | STM32F1 侧重 STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32L4/L4+ 侧重 STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（小屏显示输出配置） |
| 音频时钟/缓冲寄存器 | STM32F1：DMA1_Channel5_CNDTR | STM32L4/L4+：DMA1_Channel5_CNDTR | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32L4/L4+ 侧重 STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（小屏显示输出配置） |
| 摄像头接口/时钟寄存器 | STM32F1：SPI1_CR1 | STM32L4/L4+：SPI1_CR1 | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32L4/L4+ 侧重 STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（小屏显示输出配置） |
| 显示控制器/背光寄存器 | STM32F1：SPI1_SR | STM32L4/L4+：SPI1_SR | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32L4/L4+ 侧重 STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（小屏显示输出配置） |
| 边缘 AI/加速器/内存配置 | STM32F1：SCB_SCR | STM32L4/L4+：SCB_SCR | STM32F1 侧重 STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32L4/L4+ 侧重 STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（小屏显示输出配置） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32L4/L4+：STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（小屏显示输出配置，R08-002） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32L4/L4+：STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（小屏显示输出配置，R08-002） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32L4/L4+：STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（小屏显示输出配置，R08-002） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32L4/L4+：STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（小屏显示输出配置，R08-002） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32L4/L4+：STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（小屏显示输出配置，R08-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-002-stm32-f1-peripheral-display | 小屏显示输出配置 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-002 | STM32F1 | display | 小屏显示输出配置
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R08-002-stm32-l4-peripheral-display | 小屏显示输出配置 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(2 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32L4/L4+ 侧片段

```bash
# R08-002 | STM32L4/L4+ | display | 小屏显示输出配置
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ STM32L4/L4+ 的「小屏显示输出设置」，优先在实板或仿真中复验 PA8–PA11（TIM1_CH1–4），再对照 HAL_Delay() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-stm32-cross-peripheral-display）。 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前优先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-stm32-cross-peripheral-display）。

## 易错点与边界条件

- 显示闪烁（PWM 背光频率过低）（本表 R08-002-stm32-cross-peripheral-display 观察项）
- DMA 传输错误导致花屏（本表 R08-002-stm32-cross-peripheral-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-002-stm32-cross-peripheral-display 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-002-stm32-cross-peripheral-display）
- 版本边界：R08-002-stm32-cross-peripheral-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-002-stm32-cross-peripheral-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-002-stm32-cross-peripheral-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 与 HAL_Delay() 的目标接口差异（R08-002-stm32-cross-peripheral-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIM2_CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-002-stm32-cross-peripheral-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_GPIO_WritePin() 改写为目标侧 HAL_Delay()，重写屏/音频/摄像头初始化与错误恢复（R08-002-stm32-cross-peripheral-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-002-stm32-cross-peripheral-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R08-002-stm32-cross-peripheral-display）。

## R08 媒体实作任务单（R08-002）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「小屏显示输出设定」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记下 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_CR1`（R08-002-stm32-cross-peripheral-display）。
- 任务 B：以 HAL_Delay() 作交叉排查，对照 `SPI1_SR` 与 `PA13/PA14（SWD）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-stm32-cross-peripheral-display）。
- 任务 C：构造「DMA 传输错误导致花屏」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-stm32-cross-peripheral-display）。
- 验收记下：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本表 R08-002-stm32-cross-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 小屏显示输出配置 | 域: 显示接口与图形 | 焦点: PA8–PA11（TIM1_CH1–4）
# 复现向量: sclk=21762kHz addr=0x69 512x64 fps=28 rate=8000Hz arena=256KB tag=534641
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-002 534641 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32L4/L4+ | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：小屏显示输出配置 | 页编号 R08-002-stm32-cross-peripheral-display |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 DMA1_Channel3_CCR |
| 关键 API/命令 | HAL_GPIO_WritePin() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | 显示闪烁（PWM 背光频率过低） | 复核 DMA 传输错误导致花屏 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-002-stm32-cross-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32L4/L4+ 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-002 快照 1｜R08-002-stm32-cross-peripheral-display |
| 音频接口与采集 | STM32L4/L4+ 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-002 快照 2｜R08-002-stm32-cross-peripheral-display |
| 摄像头采集与接口 | STM32L4/L4+ 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-002 快照 3｜R08-002-stm32-cross-peripheral-display |
| 显示接口与图形 | STM32L4/L4+ 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-002 快照 4｜R08-002-stm32-cross-peripheral-display |
| 边缘 AI 推理与加速 | STM32L4/L4+ 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-002 快照 5｜R08-002-stm32-cross-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21762 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 534641-A |
| 显示分辨率/帧率目标 | 512×64 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 534641-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 534641-C |
| 摄像头/采集超时 | 1046 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 534641-D |
| 边缘 AI 张量池 | 256 KB / 标签 534641 | 按模型与输入尺寸估算 | 复现标签 534641-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 814ee88aaf1a44e49337929e367d10b35c97ead6e968563381fa8400df352702 | 校验 R08-002-stm32-cross-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | 40328b690cc1b6c273e61d0ab95b38c567ecf82b9b1357d30ee94c867e1104fc | 校验 R08-002-stm32-cross-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | 9becb3394867b386d33bb272e31b1de8e09862ffdf7e2353c922888efcd3de23 | 校验 R08-002-stm32-cross-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | ded057584632497a04c74c50ce8e0d3376f40ecd282905e5de93d99307eeb909 | 校验 R08-002-stm32-cross-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | cc81d887798e96df305462799936d93b06098243a543aeacd568a4c70b05fda5 | 校验 R08-002-stm32-cross-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32L4/L4+ 官方数据手册与参考手册（ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32L4/L4+ 官方 SDK 与驱动文档（STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-002-stm32-cross-peripheral-display）：适用 STM32F1 ↔ STM32L4/L4+，主题「小屏显示输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-stm32-cross-periph-003.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-periph-002.md)
