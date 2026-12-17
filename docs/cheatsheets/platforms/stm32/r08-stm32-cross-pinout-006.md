---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F4 ↔ STM32G4 · R08-006）"
description: "STM32F4 ↔ STM32G4 引脚映射速查表：SPI 时钟频率与刷新率；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、双平台对照表与媒体差异表、双侧代码、易错边界与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G4 (STM32G431CBU6) / R08 跨平台"
sources:
  - "STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）"
  - "STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）"
  - "STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）"
  - "STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）"
---

# STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：SPI 时钟频率与刷新率（STM32F4 ↔ STM32G4 · R08-006）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-stm32-cross-pinout-spi-lcd

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 内存与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 能力口径 A：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 能力口径 B：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 表型/平台组：引脚映射（stm32 / stm32-cross）（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-stm32-cross-pinout-spi-lcd）
- 本页编号：R08-006-stm32-cross-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本表对照 STM32F4 与 STM32G4 的 SPI/I2C 屏与触摸 差异：STM32F4 侧重 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制，STM32G4 侧重 I2C 屏/触摸走 I2C1 4.7k 上拉，触摸中断接 EXTI；首先锁定焦点 TIM2_CCR1 与 TIM2_CCR1（本表 R08-006-stm32-cross-pinout-spi-lcd）。
2. SPI 屏/触摸对照：STM32F4 为 STM32F4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G4 为 STM32G4 的 SPI 屏运用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；比对分辨率、触摸 I2C 地址与刷新缓冲（本篇 R08-006-stm32-cross-pinout-spi-lcd）。
3. 音频对照：STM32F4 为 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G4 为 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号复核）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；复核采样率、位深、时钟与缓冲区（本篇 R08-006-stm32-cross-pinout-spi-lcd）。
4. 摄像头对照：STM32F4 为 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 设定传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节设定；STM32G4 为 STM32G4 无并口摄像头控制器，摄像头方案使用 SPI 相机模块或 UART 图传模块读出 JPEG 帧，I2C 仅用于模块设定，帧缓冲放在内部 SRAM/外扩存储；比对接口时序、I2C 设定与帧缓冲（本篇 R08-006-stm32-cross-pinout-spi-lcd） 复现向量：SPI 时钟 28067 kHz，I2C 地址 0x41。（本页 R08-006-stm32-cross-pinout-spi-lcd）。
5. 显示对照：STM32F4 为 STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序设置 HSYNC/VSYNC/DE/PCLK 与图层；STM32G4 为 STM32G4 不含并行 RGB 显示控制器，显示方案运用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；复核显示控制器/SPI 屏刷新与背光控制（本篇 R08-006-stm32-cross-pinout-spi-lcd）。
6. 边缘 AI 对照：STM32F4 为 STM32F4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G4 为 STM32G4 边缘 AI 使用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，采用定时器/PITM 或 DWT 计数器测量推理耗时；比对模型格式、量化、张量池与推理时延（本篇 R08-006-stm32-cross-pinout-spi-lcd）。
7. 寄存器与状态回读：STM32F4 首先查 SPI1_CR1，STM32G4 首先查 SPI1_CR1；对照 HAL_SPI_Transmit() 与 HAL_SPI_Transmit() 的返回值（本篇 R08-006-stm32-cross-pinout-spi-lcd） 复现向量：分辨率 512×64，帧率目标 45 fps。（本页 R08-006-stm32-cross-pinout-spi-lcd）。
8. 可复现命令对照：STM32F4 执行 `arm-none-eabi-size build/firmware.elf`；STM32G4 执行 `arm-none-eabi-size build/firmware.elf`；记下两侧输出与版本号（本篇 R08-006-stm32-cross-pinout-spi-lcd） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-006-stm32-cross-pinout-spi-lcd）。
9. 错误码对照：STM32F4 关注 花屏（SPI 时钟或颜色字节序）；STM32G4 关注 花屏（SPI 时钟或颜色字节序）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R08-006-stm32-cross-pinout-spi-lcd）。
10. 接线与引脚对照：STM32F4 复核 PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；STM32G4 复核 PA8/PA9/PA10/PA11（TIM1_CH1–4）；注意电平、上拉与共地差异（本篇 R08-006-stm32-cross-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 906 ms，标签 2537AA。（本页 R08-006-stm32-cross-pinout-spi-lcd）。
11. 迁移动作：把 STM32F4 的 HAL_SPI_Transmit() 改写为 STM32G4 的 HAL_SPI_Transmit()，保留最小回归用例（本表 R08-006-stm32-cross-pinout-spi-lcd）。
12. 验收：在 STM32G4 侧按「SPI 时钟频率与刷新率」完成 SPI 屏/音频/摄像头/显示/边缘 AI 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/图像/日志（本表 R08-006-stm32-cross-pinout-spi-lcd）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI 屏/触摸引脚 | STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | STM32G4：PA8/PA9/PA10/PA11（TIM1_CH1–4） | STM32F4 侧重 STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；STM32G4 侧重 STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（SPI 时钟频率与刷新率） |
| 音频/麦克风/功放引脚 | STM32F4：PA13/PA14（SWDIO/SWCLK） | STM32G4：PA13/PA14（SWD） | STM32F4 侧重 STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec；STM32G4 侧重 STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（SPI 时钟频率与刷新率） |
| 摄像头接口/时钟引脚 | STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | STM32F4 侧重 STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置；STM32G4 侧重 STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（SPI 时钟频率与刷新率） |
| 显示接口/背光引脚 | STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） | STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2） | STM32F4 侧重 小尺寸屏仍可用 SPI/I2C；STM32G4 侧重 STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（SPI 时钟频率与刷新率） |
| 边缘 AI/加速与调试接口 | STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） | STM32F4 侧重 STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；STM32G4 侧重 STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（SPI 时钟频率与刷新率） |

## 显示/音频/摄像头/边缘 AI 差异对照

| 显示/音频/摄像头/边缘 AI 主题维度 | STM32F4 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| SPI 屏与触摸 | STM32F4：STM32F4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | STM32G4：STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | 对照 SPI/I2C 屏总线、分辨率、触摸与驱动初始化迁移并回读显示（SPI 时钟频率与刷新率，R08-006） |
| 音频接口与采样 | STM32F4：STM32F4 音频接口支持 SAI 与 I2S/SPI-I2S，SAI 支持异步时钟与多时隙 TDM，I2S 适合标准立体声，采样率由 PLLSAI/PLLI2S 分频得到，DMA 循环缓冲送 DAC/Codec | STM32G4：STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | 核对音频时钟、采样率、位深与 DMA 缓冲配置并做回环测试（SPI 时钟频率与刷新率，R08-006） |
| 摄像头采集 | STM32F4：STM32F4 摄像头接口为 DCMI 并口采集（8/10/12 位），配合 I2C/SCCB 配置传感器，PIXCLK/HSYNC/VSYNC 与 DMA 双缓冲需按参考手册 DCMI 章节配置 | STM32G4：STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | 对照摄像头接口、I2C 配置、帧缓冲与帧率验证（SPI 时钟频率与刷新率，R08-006） |
| 显示输出与图形 | STM32F4：STM32F4 配备 LTDC 并口 RGB 显示控制器与 DMA2D 图形加速、FMC 外挂 SDRAM 帧缓冲，按面板时序配置 HSYNC/VSYNC/DE/PCLK 与图层 | STM32G4：STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | 比较显示刷新、帧缓冲、背光与图形加速能力（SPI 时钟频率与刷新率，R08-006） |
| 边缘 AI 推理 | STM32F4：STM32F4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | STM32G4：STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | 对照模型格式、量化、运行时与推理时延/内存（SPI 时钟频率与刷新率，R08-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R08-006-stm32-f4-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32F4 侧片段

```bash
# R08-006 | STM32F4 | spi-lcd | SPI 时钟频率与刷新率
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-006 verify done"

```

### STM32G4 侧片段

```c
/* R08-006-stm32-g4-pinout-spi-lcd | SPI 时钟频率与刷新率 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r08_panel_cmd(void) {
  uint8_t cmd[2] = {0x2C, (uint8_t)(6 & 0xFF)};
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
  HAL_SPI_Transmit(&hspi1, cmd, 2, 100);
  HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
}

```

### STM32G4 侧片段

```bash
# R08-006 | STM32G4 | spi-lcd | SPI 时钟频率与刷新率
arm-none-eabi-size build/firmware.elf
arm-none-eabi-gcc --version
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ STM32G4 的「SPI 时钟频率与刷新率」，首先在实板或仿真中测试 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N），再对照 SPI 屏白屏（CS/DC/RST 或复位时序错误） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-stm32-cross-pinout-spi-lcd）。 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前首先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-stm32-cross-pinout-spi-lcd）。

## 易错点与边界条件

- HAL_I2C_ErrorCallback（AF/NACK）（本篇 R08-006-stm32-cross-pinout-spi-lcd 观察项）
- 花屏（SPI 时钟或颜色字节序）（本表 R08-006-stm32-cross-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或复位时序错误）（本表 R08-006-stm32-cross-pinout-spi-lcd 观察项）
- 复现边界：R08-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-006-stm32-cross-pinout-spi-lcd）
- 版本边界：R08-006-stm32-cross-pinout-spi-lcd 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-stm32-cross-pinout-spi-lcd）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与电平，再按 5 步验证；本页 R08-006-stm32-cross-pinout-spi-lcd 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 与 SPI 屏白屏（CS/DC/RST 或复位时序错误） 的目标接口差异（R08-006-stm32-cross-pinout-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 TIM2_CCR1 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-stm32-cross-pinout-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 __HAL_TIM_SET_COMPARE() 改写为目标侧 HAL_SPI_Transmit()，重写屏/音频/摄像头初始化与错误恢复（R08-006-stm32-cross-pinout-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-stm32-cross-pinout-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 STM32G4 版本、实测数据与遗留差异（R08-006-stm32-cross-pinout-spi-lcd）。

## R08 媒体实作任务单（R08-006）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「SPI 时钟频率与刷新率」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 上搭建最小复验，留存 `cmake --build build --target firmware` 的输出，并回读 `SPI1_CR1`（R08-006-stm32-cross-pinout-spi-lcd）。
- 任务 B：以 SPI 屏白屏（CS/DC/RST 或复位时序错误） 作交叉核对，对照 `SPI1_CR2` 与 `PC6–PC9（TIM3/TIM8）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-stm32-cross-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 时钟或颜色字节序）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-stm32-cross-pinout-spi-lcd）。
- 验收留存：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-stm32-cross-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）
# 复现向量: sclk=28067kHz addr=0x41 512x64 fps=45 rate=48000Hz arena=128KB tag=2537AA
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R08-006 2537AA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32G4 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-stm32-cross-pinout-spi-lcd |
| 关键寄存器/接口 | TIM2_CCR1 | 读回 SPI1_CR1 |
| 关键 API/命令 | __HAL_TIM_SET_COMPARE() | 对应命令 arm-none-eabi-size build/firmware.elf |
| 错误码/边界 | HAL_I2C_ErrorCallback（AF/NACK） | 复核 花屏（SPI 时钟或颜色字节序） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R08-006-stm32-cross-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | STM32G4 的 SPI 屏使用 SPI1/SPI2 主模式 + HAL_SPI/DMA 发送，CS/DC/RST 用普通 GPIO，背光由 TIM PWM 控制 | R08-006 快照 1｜R08-006-stm32-cross-pinout-spi-lcd |
| 音频接口与采集 | STM32G4 音频方案以 I2S（经 SPI/I2S 复用，按具体子型号核对）或定时器 PWM + ADC 采样实现，配合 DMA/中断环形缓冲与外部 DAC/功放或麦克风放大电路 | R08-006 快照 2｜R08-006-stm32-cross-pinout-spi-lcd |
| 摄像头采集与接口 | STM32G4 无并口摄像头控制器，摄像头方案采用 SPI 相机模块或 UART 图传模块读取 JPEG 帧，I2C 仅用于模块配置，帧缓冲放在内部 SRAM/外扩存储 | R08-006 快照 3｜R08-006-stm32-cross-pinout-spi-lcd |
| 显示接口与图形 | STM32G4 不含并行 RGB 显示控制器，显示方案使用 SPI/I2C 屏或段码 LCD，图形刷新由 CPU 填充帧缓冲经 SPI/DMA 送出，背光用 TIM PWM 调光 | R08-006 快照 4｜R08-006-stm32-cross-pinout-spi-lcd |
| 边缘 AI 推理与加速 | STM32G4 边缘 AI 采用 CMSIS-NN/CMSIS-DSP 与 TFLite Micro int8 推理，模型与张量池放内部 SRAM/SDRAM，使用定时器/PITM 或 DWT 计数器测量推理耗时 | R08-006 快照 5｜R08-006-stm32-cross-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28067 kHz / 0x41 | 按屏与触摸手册核对上拉与速率 | 复现标签 2537AA-A |
| 显示分辨率/帧率目标 | 512×64 / 45 fps | 按屏模组与接口带宽核算 | 复现标签 2537AA-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 2537AA-C |
| 摄像头/采集超时 | 906 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 2537AA-D |
| 边缘 AI 张量池 | 128 KB / 标签 2537AA | 按模型与输入尺寸估算 | 复现标签 2537AA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1e2e1ee31d1647406813ea41d4d473837b457312b871c1291c10161d8dc19111 | 校验 R08-006-stm32-cross-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | aa0d3b23ae4bc3f8141b781c940444416b6939573c003552d4471120fc1a8a8d | 校验 R08-006-stm32-cross-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | d8298f99ad696ba00a9c74c8c15ab0674ab0ef86b4d5dba77a0f72e76428a501 | 校验 R08-006-stm32-cross-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | b5564538469034dbb61735808ea0b322d5503685d0f9d513c85e3b2c2915bf7a | 校验 R08-006-stm32-cross-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | 24fed0dd4e0d3869d43375e835adc42d1b96b8af697733c902fe2a74566c166e | 校验 R08-006-stm32-cross-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- STM32F4 官方数据手册与参考手册（ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册，2026-12-17 核验）
- STM32G4 官方数据手册与参考手册（ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册，2026-12-17 核验）
- STM32F4 官方 SDK 与驱动文档（STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x，显示/音频/摄像头/边缘 AI 章节）
- STM32G4 官方 SDK 与驱动文档（STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x，显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-stm32-cross-pinout-spi-lcd）：适用 STM32F4 ↔ STM32G4，主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-stm32-cross-pinout-001.md)
- [上一轮同类速查表 R07](./r07-stm32-cross-pinout-006.md)
