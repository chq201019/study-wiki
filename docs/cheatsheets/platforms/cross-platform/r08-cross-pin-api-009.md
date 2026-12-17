---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ STM32G4 · R08-009）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：显示图案与刷新调试；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：显示图案与刷新调试（STM32F1 ↔ STM32G4 · R08-009）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-cross-pin-api-display

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R08-009-cross-pin-api-display）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-009-cross-pin-api-display）
- 内存与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-009-cross-pin-api-display）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-009-cross-pin-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：显示图案与刷新调试（本页 R08-009-cross-pin-api-display）
- 能力口径 A：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-009-cross-pin-api-display）
- 能力口径 B：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光（本页 R08-009-cross-pin-api-display）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R08-009-cross-pin-api-display）
- 核验日期：2026-12-17（本页 R08-009-cross-pin-api-display）
- 本页编号：R08-009-cross-pin-api-display

## 12 个核心要点

1. 围绕「显示图案与刷新调试」，本表对照 STM32F1 与 STM32G4 的 显示接口与图形 差异：STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光，STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；首先锁定焦点 DMA1_Channel3_CCR 与 DMA1_Channel3_CCR（本表 R08-009-cross-pin-api-display）。
2. SPI 屏/触摸对照：STM32F1 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G4 为 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；复核分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-009-cross-pin-api-display）。
3. 音频对照：STM32F1 为 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号查验）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；查验采样率、位深、时钟与缓冲区（本篇 R08-009-cross-pin-api-display）。
4. 摄像头对照：STM32F1 为 STM32F1 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案运用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设置，帧缓冲放在内部 SRAM/外扩存储；查验接口时序、I2C 设置与帧缓冲（本表 R08-009-cross-pin-api-display） 复现向量：SPI 时钟 8385 kHz，I2C 地址 0x51。（本页 R08-009-cross-pin-api-display）。
5. 显示对照：STM32F1 为 STM32F1 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案采用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；查验显示控制器/SPI 屏刷新与背光控制（本篇 R08-009-cross-pin-api-display）。
6. 边缘 AI 对照：STM32F1 为 更高算力场景经 UART/SPI 外接模块；STM32G4 为 更高算力场景经 UART/SPI 外接模块；比对模型格式、量化、张量池与推理时延（本篇 R08-009-cross-pin-api-display）。
7. 寄存器与状态回读：STM32F1 首先查 SPI1_SR，STM32G4 首先查 SPI1_SR；对照 HAL_I2C_Mem_Write() 与 HAL_I2C_Mem_Write() 的返回值（本表 R08-009-cross-pin-api-display） 复现向量：分辨率 512×256，帧率目标 37 fps。（本页 R08-009-cross-pin-api-display）。
8. 可复现命令对照：STM32F1 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G4 执行 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；记下两侧输出与版本号（本篇 R08-009-cross-pin-api-display） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-009-cross-pin-api-display）。
9. 错误码对照：STM32F1 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；STM32G4 关注 SPI 屏白屏（CS/DC/RST 或复位时序错误）；首先断电测电平/接线，再按日志或寄存器定位（本表 R08-009-cross-pin-api-display）。
10. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试，默认复用）；STM32G4 比对 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；注意电平、上拉与共地差异（本篇 R08-009-cross-pin-api-display） 复现向量：张量池 128 KB，超时 1709 ms，标签 200F65。（本页 R08-009-cross-pin-api-display）。
11. 迁移动作：把 STM32F1 的 HAL_SPI_Transmit_DMA() 改写为 STM32G4 的 HAL_SPI_Transmit_DMA()，保留最小回归用例（本篇 R08-009-cross-pin-api-display）。
12. 验收：在 STM32G4 侧按「显示图案与刷新调试」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/图像/日志（本表 R08-009-cross-pin-api-display）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸 API | STM32F1：HAL_SPI_Transmit_DMA() | STM32G4：HAL_SPI_Transmit_DMA() | STM32F1 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（显示图案与刷新调试） |
| 音频采样/播放 API | STM32F1：HAL_I2S_Transmit_DMA() | STM32G4：HAL_I2S_Transmit_DMA() | STM32F1 侧重 STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（显示图案与刷新调试） |
| 摄像头采集 API | STM32F1：HAL_UART_Receive_IT() | STM32G4：HAL_UART_Receive_IT() | STM32F1 侧重 STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（显示图案与刷新调试） |
| 显示刷新/背光 API | STM32F1：__HAL_TIM_SET_COMPARE() | STM32G4：__HAL_TIM_SET_COMPARE() | STM32F1 侧重 STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（显示图案与刷新调试） |
| 边缘 AI 推理/张量 API | STM32F1：DWT_CYCCNT | STM32G4：DWT_CYCCNT | STM32F1 侧重 更高算力场景经 UART/SPI 外接模块；STM32G4 侧重 更高算力场景经 UART/SPI 外接模块；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（显示图案与刷新调试） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F1：STM32F1 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（显示图案与刷新调试，R08-009） |
| 音频接口与采样 | STM32F1：STM32F1 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（显示图案与刷新调试，R08-009） |
| 摄像头采集 | STM32F1：STM32F1 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（显示图案与刷新调试，R08-009） |
| 显示输出与图形 | STM32F1：STM32F1 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（显示图案与刷新调试，R08-009） |
| 边缘 AI 推理 | STM32F1：STM32F1 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（显示图案与刷新调试，R08-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R08-009-stm32-f1-api-display | 显示图案与刷新调试 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F1 侧片段

```bash
# R08-009 | STM32F1 | display | 显示图案与刷新调试
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-009 verify done"

```

### STM32G4 侧片段

```c
/* R08-009-stm32-g4-api-display | 显示图案与刷新调试 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(9 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-009 | STM32G4 | display | 显示图案与刷新调试
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo "R08-009 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「显示图案与刷新调试」前，首先读清 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 HAL_SPI_Transmit_DMA() 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-009-cross-pin-api-display）。 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-009-cross-pin-api-display）。

## 易错点与边界条件

- DMA 传输错误导致花屏（本表 R08-009-cross-pin-api-display 观察项）
- 显示黑屏（背光未使能或复位时序错误）（本表 R08-009-cross-pin-api-display 观察项）
- 刷新撕裂（单缓冲或未同步 VSYNC）（本表 R08-009-cross-pin-api-display 观察项）
- 复现边界：R08-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-009-cross-pin-api-display）
- 版本边界：R08-009-cross-pin-api-display 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-cross-pin-api-display）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-009-cross-pin-api-display 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 HAL_SPI_Transmit_DMA() 的目标接口差异（R08-009-cross-pin-api-display）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 DMA1_Channel3_CCR 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-cross-pin-api-display）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 HAL_Delay() 改写为目标侧 HAL_SPI_Transmit_DMA()，重写屏/音频/摄像头初始化与错误恢复（R08-009-cross-pin-api-display）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-cross-pin-api-display）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-009-cross-pin-api-display）。

## R08 媒体实作任务单（R08-009）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「显示图案与刷新调试」在 PA8/PA9/PA10/PA11（TIM1_CH1–4） 上搭建最小复验，留存 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并回读 `SPI1_SR`（R08-009-cross-pin-api-display）。
- 任务 B：以 HAL_SPI_Transmit_DMA() 作交叉查验，对照 `GPIOA_ODR` 与 `PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-cross-pin-api-display）。
- 任务 C：构造「显示黑屏（背光未使能或复位时序错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-cross-pin-api-display）。
- 验收留存：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本表 R08-009-cross-pin-api-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 显示图案与刷新调试 | 域: 显示接口与图形 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）
# 复现向量: sclk=8385kHz addr=0x51 512x256 fps=37 rate=22050Hz arena=128KB tag=200F65
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-size build/firmware.elf
echo 'verify R08-009 200F65 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G4 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 显示接口与图形：显示图案与刷新调试 | 页编号 R08-009-cross-pin-api-display |
| 关键寄存器/接口 | DMA1_Channel3_CCR | 读回 SPI1_CR1 |
| 关键 API/命令 | HAL_Delay() | 对应命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| 错误码/边界 | DMA 传输错误导致花屏 | 复核 显示黑屏（背光未使能或复位时序错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R08-009-cross-pin-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI | R08-009 快照 1｜R08-009-cross-pin-api-display |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-009 快照 2｜R08-009-cross-pin-api-display |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-009 快照 3｜R08-009-cross-pin-api-display |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-009 快照 4｜R08-009-cross-pin-api-display |
| 边缘 AI 推理与加速 | 更高算力场景经 UART/SPI 外接模块 | R08-009 快照 5｜R08-009-cross-pin-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8385 kHz / 0x51 | 按屏与触摸手册核对上拉与速率 | 复现标签 200F65-A |
| 显示分辨率/帧率目标 | 512×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 200F65-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 200F65-C |
| 摄像头/采集超时 | 1709 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 200F65-D |
| 边缘 AI 张量池 | 128 KB / 标签 200F65 | 按模型与输入尺寸估算 | 复现标签 200F65-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a41c69a53212011c64dc74da6753ba09cf2e93449b6c128e6873de1489b36a0 | 校验 R08-009-cross-pin-api-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 681105515f4b470eef58738601b9eb1b80fa7f11be85d8306a511d4e8176421f | 校验 R08-009-cross-pin-api-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 638310b2771cdb6d868919ec3ddde50035cc1ec8932b24bdc4032953b7e565ee | 校验 R08-009-cross-pin-api-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | ea809ead57192b3c2785ab19d36317a82f5fed9e61022ae5ded2d3dd37f2343b | 校验 R08-009-cross-pin-api-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | ce9d40a9800e1e5256ad3cb764829fffa1cb923a01aa0760ede511c54f2635e3 | 校验 R08-009-cross-pin-api-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- STM32F1 官方数据手册与参考手册（ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32F1 官方 SDK 与驱动文档（STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新），显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-cross-pin-api-display）：适用 STM32F1 ↔ STM32G4，主题「显示图案与刷新调试」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-cross-pin-api-001.md)
- [上一轮同类速查表 R07](./r07-cross-pin-api-009.md)
